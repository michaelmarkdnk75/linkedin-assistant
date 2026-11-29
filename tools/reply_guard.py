#!/usr/bin/env python3
"""Reply guard (outreach_rules.md §76, R43; Michael 29/11-2026: a reply from a recipient must never be overlooked or sent without approval).
Usage:
  reply_guard.py scan <threads.json>   threads.json = [{"sid","name","last_dir":"in|out","last_at":ISO,"closer":bool,"reason":""}] built LIVE from
        get_my_latest_linkedin_conversations (page_size 40) + get_my_latest_linkedin_messages per thread with unread_count>0 or activity since last run.
      Exit 0 = every inbound thread (last message from the other person, not a pure closer) is covered by a registry item
      (channel message, target = conversation sid): open/approved (proposal exists), or sent/rejected/cancelled-with-note AFTER last_at.
      Exit 1 = GAP (no proposal): draft + mail it now. Exit 2 = proposal open > --stale-h (default 3) hours: remind once.
  reply_guard.py send-check <id> [--name "<full name>" --text-file F]
      Exit 0 only if the registry id is 'approved' (Ja or Ret = Michael's own text) - OR the person is on the direct-reply list
      (Beata Kaminski) and the text carries no meeting/call/coffee/time wording. Exit 1 otherwise. Exit 4 = already sent."""
import sys, json, os, re, datetime
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "plans", "pending_proposals.json")
DIRECT = {"beata kaminski"}   # Michael 29/11: may be answered directly, short and friendly, NEVER a meeting
MEET = re.compile(r"møde|mødes|kaffe|\bcall\b|opkald|teams|\bkl\.?\s*\d|tid(spunkt)?\b|næste uge|i morgen|\bmeeting\b|coffee|calendar|kalender", re.I)
def reg(): return json.load(open(R))["items"] if os.path.exists(R) else []
def now(): return datetime.datetime.now(datetime.timezone.utc)
def ts(s): return datetime.datetime.fromisoformat(s.replace("Z", "+00:00")) if "+" in s or s.endswith("Z") else datetime.datetime.fromisoformat(s).replace(tzinfo=datetime.timezone.utc)
def scan(path, stale_h=3.0):
    th = json.load(open(path)); items = reg(); gaps, stale = [], []
    for t in th:
        if t.get("last_dir") != "in" or t.get("closer"): continue
        mine = [i for i in items if i["channel"] == "message" and i.get("target") == t["sid"]]
        la = ts(t["last_at"]); ok = False
        for i in mine:
            c = ts(i["created"]) if i.get("created") else None
            if i["status"] in ("open", "approved"):
                ok = True
                if i["status"] == "open" and c and (now() - c).total_seconds() / 3600 > stale_h: stale.append((t["name"], i["id"]))
            elif i["status"] in ("sent", "rejected", "cancelled"):
                a = ts(i["answered"]) if i.get("answered") and "T" in i["answered"] else None
                if a and a >= la: ok = True
        if not ok: gaps.append(t["name"] + " (" + t["sid"] + ", inbound " + t["last_at"] + ")")
    for g in gaps: print("REPLY GUARD GAP (no proposal, draft + mail now):", g)
    for n, i in stale: print("REPLY GUARD STALE (open > %sh, remind once):" % stale_h, n, i)
    print("REPLY GUARD", "GAP" if gaps else ("STALE" if stale else "OK")); return 1 if gaps else (2 if stale else 0)
def send_check(i, name="", text=""):
    it = [x for x in reg() if x["id"] == i]
    if it and it[-1]["status"] == "sent": print("BLOCKED: already sent"); return 4
    if it and it[-1]["status"] == "approved": print("OK approved", i); return 0
    if name.strip().lower() in DIRECT:
        if MEET.search(text or ""): print("BLOCKED: direct-reply person but text mentions a meeting/time (Beata: never a meeting)"); return 1
        print("OK direct reply (Beata Kaminski exception)"); return 0
    print("BLOCKED: no Ja/Ret on record for", i); return 1
if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0] == "scan": sys.exit(scan(a[1], float(a[a.index("--stale-h") + 1]) if "--stale-h" in a else 3.0))
    if a[0] == "send-check":
        nm = a[a.index("--name") + 1] if "--name" in a else ""; tx = open(a[a.index("--text-file") + 1]).read() if "--text-file" in a else ""
        sys.exit(send_check(a[1], nm, tx))
