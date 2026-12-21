"""Optional, read-only API inspection using secrets injected by the owner.
Never marks a slot open: native scheduled posts may be invisible to Buffer.
No tokens, raw provider responses, user info or post text are printed.
"""
import argparse
import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

import publisher_gate as gate

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise RuntimeError("Unexpected provider redirect; hold")

def request(url, data=None, token=None, content_type="application/json"):
    headers={"Accept":"application/json","Content-Type":content_type}
    if token:
        headers["Authorization"]="Bearer "+token
    req=urllib.request.Request(url,data=data,headers=headers)
    try:
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=20) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError("Provider HTTP "+str(e.code)) from None
    except (OSError, ValueError):
        raise RuntimeError("Provider unavailable or invalid response") from None

def env(name):
    if not os.environ.get(name):
        raise RuntimeError("Missing "+name)
    return os.environ[name]

def literal(s):
    if not isinstance(s,str):
        raise RuntimeError("Invalid query value")
    return json.dumps(s)

def graphql(query,token):
    if not query.lstrip().startswith("query "):
        raise RuntimeError("Only read-only provider queries allowed")
    r=request("https://api.buffer.com",json.dumps({"query":query}).encode(),token)
    if r.get("errors") or not r.get("data"):
        raise RuntimeError("Buffer rejected read-only query")
    return r["data"]

def buffer_inspect(cfg):
    token=env("BUFFER_API_TOKEN")
    orgs=graphql("query { account { organizations { id name } } }",token)["account"]["organizations"]
    org=cfg["buffer_organization_id"]
    if not org:
        # Never auto-select an organization or traverse unrelated channels.
        return {"status":"choose_and_verify_brand_organization",
                "organization_count":len(orgs)}
    if not any(o["id"]==org for o in orgs):
        raise RuntimeError("Configured organization unavailable")
    channels=graphql("query { channels(input:{organizationId:"+literal(org)+"}) { id service serviceId name displayName descriptor isDisconnected isLocked isQueuePaused allowedActions } }",token)["channels"]
    expected={k:v for k,v in cfg["channels"].items() if v["provider"]=="buffer"}
    results=[]
    for k,v in expected.items():
        rows=[r for r in channels if r["service"]==k and any(
            gate.canonical_handle(r.get(n) or "")==gate.canonical_handle(v["handle"]) for n in ("name","displayName"))]
        if len(rows)!=1:
            results.append({"platform":k,"status":"missing_or_ambiguous"})
            continue
        r=rows[0]
        exact=bool(v["channel_id"] and v["service_id"] and r["id"]==v["channel_id"] and r["serviceId"]==v["service_id"])
        if not exact:
            results.append({"platform":k,"status":"stable_ids_not_verified"})
            continue
        connected=not any(r[n] for n in ("isDisconnected","isLocked","isQueuePaused"))
        row={"platform":k,"status":"connected" if connected else "not_ready","connected":connected,
             "native_schedule_verified":False,"automatic_verified":False}
        if connected:
            # Inspect recent and upcoming entries without filtering status;
            # undated drafts and entries outside this sample aren't ruled out.
            # Only the bounded count is returned, never text or URLs.
            data=graphql("query { posts(first:100,input:{organizationId:"+literal(org)+",filter:{channelIds:["+literal(r["id"])+"]}}) { edges { node { id status dueAt sentAt } } pageInfo { hasNextPage } } }",token)["posts"]
            row["provider_posts_sample_count"]=len(data["edges"])
            row["more_provider_posts"]=data["pageInfo"]["hasNextPage"]
        results.append(row)
    return {"status":"read_only_inspection","channels":results}

def youtube_inspect(cfg):
    refresh={"client_id":env("YOUTUBE_CLIENT_ID"),"client_secret":env("YOUTUBE_CLIENT_SECRET"),
             "refresh_token":env("YOUTUBE_REFRESH_TOKEN"),"grant_type":"refresh_token"}
    response=request("https://oauth2.googleapis.com/token",urllib.parse.urlencode(refresh).encode(),
                     content_type="application/x-www-form-urlencoded")
    access=response.get("access_token")
    if not access:
        raise RuntimeError("YouTube access token unavailable")
    data=request("https://youtube.googleapis.com/youtube/v3/channels?part=id%2Csnippet&mine=true",token=access)
    expect=cfg["channels"]["youtube"]
    rows=data["items"]
    if len(rows)!=1:
        return {"status":"missing_or_ambiguous"}
    r=rows[0]
    actual=r["snippet"].get("customUrl") or ""
    exact=bool(expect["service_id"] and expect["service_id"]==r["id"]
               and gate.canonical_handle(actual)==gate.canonical_handle(expect["handle"]))
    return {"status":"identity_verified" if exact else "stable_identity_not_verified",
            "native_schedule_verified":False,"automatic_verified":False}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("provider",choices=["buffer","youtube","all"])
    a=p.parse_args()
    out={"checked_at":dt.datetime.now(dt.timezone.utc).isoformat(),"publishing_enabled":False}
    cfg=gate.config()
    incomplete=False
    for name,fn in (("buffer",buffer_inspect),("youtube",youtube_inspect)):
        if a.provider not in (name,"all"):
            continue
        try:
            out[name]=fn(cfg)
        except (RuntimeError,ValueError,KeyError,TypeError) as e:
            # Only explicit sanitized RuntimeErrors are logged.
            out[name]={"status":"hold","reason":str(e) if isinstance(e,RuntimeError) else "Unexpected provider response"}
            incomplete=True
    print(json.dumps(out,indent=2))
    # A read-only inspection is never authorization to post.
    return 2 if incomplete else 0

if __name__=="__main__":
    sys.exit(main())
