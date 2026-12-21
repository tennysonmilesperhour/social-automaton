"""Shared preflight and claim generation. No network calls or uploads.

A generated claim is only a proposal. The publisher must atomically commit it
to fresh main (non-forced expected-head update) and read the remote receipt
before invoking any external publishing tool. Never retry an ambiguous submit.
"""
import argparse
import datetime as dt
import hashlib
import json
import re
from pathlib import Path
from zoneinfo import ZoneInfo

import motion

ROOT = motion.ROOT
TZ = ZoneInfo("America/Denver")
PLATFORMS = {"instagram", "facebook", "tiktok", "youtube"}
EXPECTED = {
    "instagram": ("buffer", "the.gecko.garden"),
    "facebook": ("buffer", "Geck Inspect"),
    "tiktok": ("buffer", "geckinspect"),
    "youtube": ("youtube", "Geckinspect"),
}

class Hold(ValueError):
    pass

def require(ok, msg):
    if not ok:
        raise Hold(msg)

def read(path):
    return json.loads(path.read_text())

def canonical_handle(s):
    return str(s).strip().lstrip("@").casefold()

def valid_id(value):
    return isinstance(value,str) and re.fullmatch(r"[a-zA-Z0-9_.-]{1,128}",value)

def config(root=ROOT):
    return read(root/"plan/publisher.json")

def identities(cfg, observed):
    """Require exact previously verified native and provider IDs, no guessing."""
    require(set(cfg["channels"]) == PLATFORMS, "Unexpected platform configuration")
    org=cfg["buffer_organization_id"]
    require(valid_id(org), "Buffer organization is unverified")
    require(observed.get("organization_id") == org, "Wrong Buffer workspace")
    rows=observed.get("channels",[])
    require(len(rows)==4 and {r.get("platform") for r in rows}==PLATFORMS,
            "Need exactly the four verified brand destinations")
    for row in rows:
        name=row["platform"]
        desired=cfg["channels"][name]
        provider, handle=EXPECTED[name]
        require(desired["provider"]==provider and canonical_handle(desired["handle"])==canonical_handle(handle),
                f"Unexpected configured account: {name}")
        require(row.get("provider")==provider and canonical_handle(row.get("handle"))==canonical_handle(handle),
                f"Wrong connected account: {name}")
        for key in ["service_id","channel_id"] if provider=="buffer" else ["service_id"]:
            require(valid_id(desired.get(key)) and desired[key]==row.get(key),f"Unverified {name} {key}")
        require(row.get("connected") is True and row.get("automatic") is True,
                f"{name} not ready for automatic publishing")
    return True

def plan_claim(day, cfg, observed, manifest, now, root=ROOT):
    date=dt.date.fromisoformat(day)
    require(cfg.get("mode")=="active" and cfg.get("active_publisher")=="shared_api"
            and cfg.get("cutover_verified_at"), "Staging only. No API publication authorized yet")
    require(cfg.get("timezone")=="America/Denver", "Wrong timezone")
    require(now.tzinfo is not None, "Time must include offset")
    now=now.astimezone(TZ)
    due=dt.datetime.combine(date,dt.time(9,7),TZ)
    require(now.date() <= date <= now.date()+dt.timedelta(days=7), "Date outside next seven days")
    require(now<due, "No catch-up or immediate claims; queue only future slots")
    motion.guard(day, root)
    identities(cfg,observed)
    checked=dt.datetime.fromisoformat(observed["checked_at"])
    require(checked.tzinfo and dt.timedelta(0)<=now-checked<=dt.timedelta(minutes=10),
            "Fresh connection and schedule checks required")
    require(observed.get("day")==day and observed.get("native_verified") is True,
            "Native recent posts and scheduled content must be checked")
    verdict=observed.get("slots",{})
    require(set(verdict)==PLATFORMS and all(v=="open" for v in verdict.values()),
            "Existing, uncertain, or unverified destination slot")
    require(manifest.get("day")==day and manifest.get("account")=="geck-inspect"
            and manifest.get("ok_to_post") is True, "Unreviewed candidate")
    name=manifest.get("id","")
    require(re.fullmatch(r"gi-[a-z0-9-]+",name) and name!="gi-half-a-name", "Invalid or retired candidate")
    candidate, _ = motion.config(day)
    require(candidate["id"]==name,"Candidate differs from approved current brief")
    # Same exact reviewed bytes plus cover, caption, brief and queue as motion.py.
    _,reviewed=motion.verify(day,candidate,root/"_daily"/day)
    require(reviewed==manifest and re.fullmatch(r"[0-9a-f]{64}",manifest.get("sha256","")),
            "Reviewed master disagrees with manifest")
    queue=(root/"_daily"/day/"queue.md").read_text()
    require("- held:" not in queue and "- status: built\n" in queue and queue.count("## ")==1
            and f"## 09:07 {name}\n" in queue and f"- file: {name}.mp4\n" in queue
            and f"- md5: {manifest.get('md5')}\n" in queue
            and re.fullmatch(r"[0-9a-f]{32}",manifest.get("md5","")),
            "Queue held or occupied")
    return {
        "date":day,"id":name,"sha256":manifest["sha256"],"status":"claimed",
        "publisher":"shared_api","claimed_at":now.isoformat(),"due_at":due.isoformat(),
        "platforms":{k:{"status":"claimed","provider":v["provider"],"service_id":v["service_id"],
                        "submission_id":None,"permalink":None} for k,v in cfg["channels"].items()}
    }

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("action",choices=["status","claim-proposal"])
    cli.add_argument("--day")
    cli.add_argument("--observed",type=Path)
    cli.add_argument("--manifest",type=Path)
    args=cli.parse_args()
    cfg=config()
    if args.action=="status":
        print(json.dumps({"mode":cfg["mode"],"active_publisher":cfg["active_publisher"],
                          "configured":{k:bool(v["service_id"] and (v["channel_id"] or k=="youtube"))
                                        for k,v in cfg["channels"].items()}},indent=2))
        return
    if not all((args.day,args.observed,args.manifest)):
        cli.error("claim-proposal requires --day, --observed and --manifest")
    try:
        print(json.dumps(plan_claim(args.day,cfg,read(args.observed),read(args.manifest),dt.datetime.now(TZ)),indent=2))
    except (Hold,KeyError,ValueError,SystemExit,OSError) as e:
        raise SystemExit("HOLD: "+str(e))

if __name__=="__main__":
    main()
