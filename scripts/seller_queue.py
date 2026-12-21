"""Run the two Instagram software demos in a signed-in local browser.
A reservation is permanent even if the browser fails. Reconcile manually.
The queue checker itself never accesses a social account.
"""
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
ZONE = ZoneInfo("America/Denver")
HANDLE = "the.gecko.garden"


def reserve(rows, root, actor, now, live=False):
    if actor != HANDLE:
        raise ValueError("Wrong Instagram handle")
    today = now.astimezone(ZONE)
    if today.hour != 18 or today.minute >= 30:
        raise ValueError("Outside 6:00 to 6:29 PM Mountain")
    due = [r for r in rows if r["date"] == today.date().isoformat()]
    if len(due) != 1 or due[0]["status"] != "ready":
        raise ValueError("No single released post today")
    row = due[0]
    key = row["id"]
    if key not in ("reply", "expo") or row["handle"] != actor:
        raise ValueError("Unexpected campaign or account")
    path = root / "assets" / "geck-inspect" / ("gi-" + key + "-v4.jpg")
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if (not data.startswith(b"\xff\xd8\xff") or digest != row["sha256"]
            or sum(r["sha256"] == digest for r in rows) != 1):
        raise ValueError("Unverified or repeated artwork")
    caption = row["caption"]
    if ("geckinspect.com/" + key not in caption
            or hashlib.sha256(caption.encode()).hexdigest() != row["caption_sha256"]):
        raise ValueError("Caption or destination has changed")
    receipt = root / "_receipts" / HANDLE / (digest + ".json")
    if receipt.exists():
        raise ValueError("Reserved or published. Check Instagram before any action.")
    if live:
        receipt.parent.mkdir(parents=True, exist_ok=True)
        with receipt.open("x", encoding="utf8") as f:
            json.dump(dict(state="reserved", id=key, when=today.isoformat(), sha256=digest), f)
    return dict(reserved=live, file=str(path), caption=caption, receipt=str(receipt))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--account", required=True)
    parser.add_argument("--reserve", action="store_true")
    args = parser.parse_args()
    try:
        batch = json.loads((ROOT / "plan" / "seller-demos.json").read_text())
        print(json.dumps(reserve(batch, ROOT, args.account, dt.datetime.now(ZONE), args.reserve),
                         ensure_ascii=False, indent=2))
    except (ValueError, KeyError, OSError) as error:
        raise SystemExit("Hold. " + str(error))
