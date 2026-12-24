"""Write app usage numbers to Firestore stats/summary for the in-app admin
dashboard (only the owner's account can read it, see firestore.rules).

Usage: python scripts/update_stats.py [--dry-run]

Counts only, no personal data:
- signUps        : Google sign-ins ever (Firebase Auth accounts)
- newToday/new7d : accounts created today (IST) / in the last 7 days
- active7d       : accounts that signed in during the last 7 days
- backups        : users with a cloud backup document
- backups7d      : backups updated in the last 7 days
- contentVersion, questions, lastCaDate : from content.json on main
- totalQuestions : every question in the app (manifest.json)
- prev7d         : accounts created in the 7 days before the last 7
- daily          : accounts created on each of the last 14 days (IST)
- activeToday    : backups updated today (IST), so people who used the app
- oldUsers, cameBack : accounts older than 2 days, and how many of them used
  the app a day or more after joining
- quizzes        : quizzes finished by everyone together
- versions       : app version -> people who used it in the last 7 days
- rating, ratingCount, installs, playVersion : public Play Store page
- telegram       : subscribers on the public channel page
- history        : one row a day (last 60) of the numbers that keep no dates
If a public page cannot be read, the last known numbers stay.

Credentials: keyless Workload Identity Federation in GitHub Actions
(google-github-actions/auth sets GOOGLE_APPLICATION_CREDENTIALS).
"""

import datetime as dt
import json
import re
import sys

PROJECT = "vetri-tnpsc"
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
PLAY = "https://play.google.com/store/apps/details?id=com.vetritnpsc.app&hl=en&gl=IN"
TELEGRAM = "https://t.me/VetriTNPSCApp"
PUBLIC = ("rating", "ratingCount", "installs", "playVersion", "telegram")
FS = f"https://firestore.googleapis.com/v1/projects/{PROJECT}/databases/(default)/documents"


def session():
    import google.auth
    from google.auth.transport.requests import AuthorizedSession

    creds, _ = google.auth.default(
        scopes=["https://www.googleapis.com/auth/cloud-platform"]
    )
    return AuthorizedSession(creds)


def auth_users(s):
    """All Firebase Auth users (createdAt / lastLoginAt in ms)."""
    users, token = [], None
    url = f"https://identitytoolkit.googleapis.com/v1/projects/{PROJECT}/accounts:batchGet"
    while True:
        params = {"maxResults": 1000}
        if token:
            params["nextPageToken"] = token
        r = s.get(url, params=params, timeout=30)
        r.raise_for_status()
        d = r.json()
        users += d.get("users", [])
        token = d.get("nextPageToken")
        if not token:
            return users


def backup_docs(s):
    """uid, time, app version and quiz count of every users/{uid} backup."""
    docs, token = [], None
    while True:
        params = {
            "pageSize": 300,
            "mask.fieldPaths": ["updatedAt", "appVersion", "quizzesDone"],
        }
        if token:
            params["pageToken"] = token
        r = s.get(f"{FS}/users", params=params, timeout=30)
        r.raise_for_status()
        d = r.json()
        for doc in d.get("documents", []):
            f = doc.get("fields", {})
            docs.append(
                {
                    "uid": doc["name"].rsplit("/", 1)[-1],
                    "at": f.get("updatedAt", {}).get("timestampValue"),
                    "version": f.get("appVersion", {}).get("stringValue", ""),
                    "quizzes": int(f.get("quizzesDone", {}).get("integerValue", 0)),
                }
            )
        token = d.get("nextPageToken")
        if not token:
            return docs


def ms_to_dt(v):
    return dt.datetime.fromtimestamp(int(v) / 1000, dt.timezone.utc)


def parse_ts(t):
    """Firestore timestamps can carry 9 fraction digits; Python reads 6."""
    t = re.sub(r"(\.\d{6})\d+", r"\1", t.replace("Z", "+00:00"))
    return dt.datetime.fromisoformat(t)


def summarize(users, backups, content, now, manifest=None):
    today_ist = now.astimezone(IST).date()
    week_ago = now - dt.timedelta(days=7)
    created = [ms_to_dt(u["createdAt"]) for u in users if u.get("createdAt")]
    logins = [ms_to_dt(u["lastLoginAt"]) for u in users if u.get("lastLoginAt")]
    two_weeks_ago = now - dt.timedelta(days=14)
    used = [dict(b, at=parse_ts(b["at"])) for b in backups if b["at"]]
    bk = [b["at"] for b in used]
    days = [today_ist - dt.timedelta(days=n) for n in range(13, -1, -1)]
    joined = [c.astimezone(IST).date() for c in created]
    last_use = {b["uid"]: b["at"] for b in used}
    old = [
        (ms_to_dt(u["createdAt"]), last_use.get(u.get("localId")))
        for u in users
        if u.get("createdAt") and ms_to_dt(u["createdAt"]) <= now - dt.timedelta(days=2)
    ]
    versions = {}
    for b in used:
        if b["at"] >= week_ago and b["version"]:
            versions[b["version"]] = versions.get(b["version"], 0) + 1
    ca_dates = sorted(q.get("d", "") for q in content["questions"] if q.get("s") == "ca")
    return {
        "signUps": len(users),
        "newToday": sum(1 for c in created if c.astimezone(IST).date() == today_ist),
        "new7d": sum(1 for c in created if c >= week_ago),
        "active7d": sum(1 for x in logins if x >= week_ago),
        "backups": len(backups),
        "backups7d": sum(1 for b in bk if b >= week_ago),
        "contentVersion": int(content.get("version", 0)),
        "questions": len(content["questions"]),
        "lastCaDate": ca_dates[-1] if ca_dates else "",
        "totalQuestions": int((manifest or {}).get("total_questions", 0)),
        "prev7d": sum(1 for c in created if two_weeks_ago <= c < week_ago),
        "daily": [{"d": d.isoformat(), "n": joined.count(d)} for d in days],
        "activeToday": sum(1 for b in bk if b.astimezone(IST).date() == today_ist),
        "oldUsers": len(old),
        "cameBack": sum(1 for c, at in old if at and at - c >= dt.timedelta(days=1)),
        "quizzes": sum(b["quizzes"] for b in backups),
        "versions": versions,
    }


def parse_play(html):
    """Rating, installs and version from the public Play Store page."""
    out = {}
    m = re.search(r'"ratingValue":"?([\d.]+)"?,"ratingCount":"?(\d+)', html)
    if m:
        out["rating"] = round(float(m[1]), 2)
        out["ratingCount"] = int(m[2])
    m = re.search(r">([\d,.]+[KM]?\+)</div><div[^>]*>Downloads", html)
    if m:
        out["installs"] = m[1]
    m = re.search(r'\[\[\["(\d+\.\d+\.\d+)"\]\]', html)
    if m:
        out["playVersion"] = m[1]
    return out


def parse_telegram(html):
    m = re.search(r"([\d ]+) (?:subscribers?|members?)", html)
    return {"telegram": int(m[1].replace(" ", ""))} if m else {}


def public_numbers():
    """Never fails: a page that cannot be read only gives no numbers."""
    import requests

    out = {}
    for url, parse in ((PLAY, parse_play), (TELEGRAM, parse_telegram)):
        try:
            r = requests.get(url, timeout=30)
            r.raise_for_status()
            found = parse(r.text)
        except requests.RequestException as e:
            found = {}
            print(f"::warning::could not read {url}: {type(e).__name__}")
        if not found:
            print(f"::warning::no numbers found on {url}")
        out.update(found)
    return out


def add_history(stats, old, now):
    """Keeps last known public numbers and adds today's row to the history."""
    for k in PUBLIC:
        if k not in stats and k in old:
            stats[k] = old[k]
    today = now.astimezone(IST).date().isoformat()
    row = {"d": today, "signUps": stats["signUps"]}
    row.update({k: stats[k] for k in ("rating", "ratingCount", "telegram") if k in stats})
    rows = [h for h in old.get("history", []) if h.get("d") != today]
    stats["history"] = (rows + [row])[-60:]
    return stats


def to_value(v):
    if isinstance(v, bool):
        return {"booleanValue": v}
    if isinstance(v, int):
        return {"integerValue": str(v)}
    if isinstance(v, float):
        return {"doubleValue": v}
    if isinstance(v, dict):
        return {"mapValue": {"fields": {k: to_value(x) for k, x in v.items()}}}
    if isinstance(v, list):
        return {"arrayValue": {"values": [to_value(x) for x in v]}}
    return {"stringValue": v}


def from_value(v):
    if "integerValue" in v:
        return int(v["integerValue"])
    if "mapValue" in v:
        return {k: from_value(x) for k, x in v["mapValue"].get("fields", {}).items()}
    if "arrayValue" in v:
        return [from_value(x) for x in v["arrayValue"].get("values", [])]
    return next(iter(v.values()))


def to_fields(d, now):
    f = {k: to_value(v) for k, v in d.items()}
    f["updatedAt"] = {"timestampValue": now.strftime("%Y-%m-%dT%H:%M:%SZ")}
    return f


def saved_stats(s):
    r = s.get(f"{FS}/stats/summary", timeout=30)
    if r.status_code == 404:
        return {}
    # Any other error stops the job: writing now would lose the history.
    r.raise_for_status()
    return {k: from_value(v) for k, v in r.json().get("fields", {}).items()}


def main(argv):
    content = json.load(open("content.json", encoding="utf-8-sig"))
    now = dt.datetime.now(dt.timezone.utc)
    s = session()
    manifest = json.load(open("manifest.json", encoding="utf-8-sig"))
    stats = summarize(auth_users(s), backup_docs(s), content, now, manifest)
    stats.update(public_numbers())
    add_history(stats, saved_stats(s), now)
    print(json.dumps(stats, indent=2))
    if "--dry-run" in argv:
        return 0
    r = s.patch(f"{FS}/stats/summary", json={"fields": to_fields(stats, now)}, timeout=30)
    if r.status_code != 200:
        print(f"Firestore error {r.status_code}: {r.text[:300]}")
        return 1
    print("stats/summary updated")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
