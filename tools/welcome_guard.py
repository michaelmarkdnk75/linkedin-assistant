#!/usr/bin/env python3
"""Welcome (V) template guard (outreach_rules.md section 79, message_templates.md section Q, Michael 02/12-2026, CO-33).
The OLD standard welcome text is retired for everyone except headhunters/HR/TA/C-level/IT leaders (group "hh").
Usage:
  welcome_guard.py check <welcome.json> [id ...]   items status proposed/approved (or the named ids) must pass; exit 1 on any violation
  welcome_guard.py send-check <welcome.json> <id>  run immediately before send_linkedin_message; exit 1 = DO NOT SEND
  welcome_guard.py mail <html> [id ...]            approval mail: every V id found in drafts/welcome_*.json must pass AND its text must be in the mail
  welcome_guard.py text <da|en> <standard|hh> <file>  check a bare text file
Item fields: id, lang (da|en), group (standard|hh, default standard), text, concrete (clause from verified headline, must occur in text),
concrete_unverified (true = headline not verifiable, flagged in the mail), source "ret" (Michael's own corrected text, exempt, section 75)."""
import sys, re, json, glob, os, html

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
# Phrases of every retired standard V text (30/10, section I 13/11, section M 21/11, routine prompt 26/11, cvflow A-PART 5).
OLD = [
    r"head of eller direktør i it", r"head of it or it director", r"75\+", r"hvor it er til for forretningen",
    r"kender en, jeg bør tale med", r"hvis du ser roller", r"hjælpe forretningen", r"strategisk it-leder", r"strategic it leader",
    r"klar til at tage næste skridt", r"efter mange år som leder", r"leder lige nu efter", r"it-driftschef", r"head of it operations",
    r"itsm", r"if you ever come across something", r"know someone i should talk to", r"currently looking for my next job",
    r"if you see roles", r"i'm looking for a new role",
]
NEW = {
    "da": [r"^hej \S", r"tak for invitationen", r"hvad fik dig til at connecte\?", r"næste rolle som it-chef", r"mange hilsner\s*\n\s*michael\s*$"],
    "en": [r"^hi \S", r"thanks for the invitation", r"what made you want to connect\?", r"next role as head of it", r"best regards\s*\n\s*michael\s*$"],
}
HH = {"da": r"leder efter en ny rolle som head of eller direktør i it", "en": r"looking for a new role as head of it or it director"}

def norm(t): return html.unescape(t).replace("\r", "").strip().lower()

def check_text(lang, group, text, concrete="", unverified=False):
    err = []; t = norm(text)
    if lang not in NEW: return [f"lang must be da|en, got {lang!r}"]
    if group == "hh":
        if not re.search(HH[lang], t): err.append("hh welcome must state the new-role sentence (section 58)")
        return err
    if group != "standard": return [f"group must be standard|hh, got {group!r}"]
    for p in OLD:
        if re.search(p, t): err.append(f"OLD welcome template phrase /{p}/ is retired (CO-33): use message_templates.md section Q")
    for p in NEW[lang]:
        if not re.search(p, t, re.M): err.append(f"new welcome template part missing: /{p}/")
    if not (concrete or "").strip():
        if not unverified: err.append("concrete clause missing (role/company from verified headline) and concrete_unverified not set")
    elif concrete.strip().lower() not in t: err.append("concrete clause is not in the text")
    return err

def check_item(it):
    if it.get("source") == "ret": return []
    return check_text(it.get("lang", "da"), it.get("group", "standard"), it.get("text", ""), it.get("concrete", ""), bool(it.get("concrete_unverified")))

def items(path): return json.load(open(path, encoding="utf-8")).get("items", [])

def run(its, only=None):
    bad = 0
    for it in its:
        if only is not None:
            if it["id"] not in only: continue
        elif it.get("status") not in ("proposed", "approved"): continue
        for e in check_item(it): print(f"WELCOME GUARD {it['id']}: {e}"); bad = 1
    return bad

def main(a):
    if not a: print(__doc__); return 2
    c = a[0]
    if c == "check": return run(items(a[1]), set(a[2:]) or None)
    if c == "send-check":
        its = [i for i in items(a[1]) if i["id"] == a[2]]
        if not its: print("WELCOME GUARD: id not in", a[1]); return 1
        return run(its, {a[2]})
    if c == "text":
        e = check_text(a[1], a[2], open(a[3], encoding="utf-8").read(), unverified=True)
        for x in e: print("WELCOME GUARD:", x)
        return 1 if e else 0
    if c == "mail":
        h = html.unescape(re.sub(r"<br\s*/?>", "\n", open(a[1], encoding="utf-8").read()))
        ids = set(a[2:]) or set(re.findall(r"\bV\d{2}-\d+[a-z]?\b", h))
        allv = {i["id"]: i for f in sorted(glob.glob(os.path.join(ROOT, "drafts", "welcome_*.json"))) for i in items(f)}
        bad = 0
        for i in sorted(ids):
            if i not in allv: continue
            it = allv[i]
            for e in check_item(it): print(f"WELCOME GUARD {i}: {e}"); bad = 1
            body = norm(it.get("text", "")).split("\n", 1)[-1][:60].strip()
            if body and body not in norm(h): print(f"WELCOME GUARD {i}: mail text differs from drafts/welcome json text"); bad = 1
        # standard-group mail text may never contain the old standard wording, whatever the json says
        for m in re.finditer(r"tak for invitationen[^<]{0,400}", norm(h)):
            seg = m.group(0)
            if re.search(r"hvis du ser roller|kender en, jeg bør tale med|hjælpe forretningen|strategisk it-leder", seg):
                hh_ids = {i for i in ids if i in allv and allv[i].get("group") == "hh"}
                if not hh_ids: print("WELCOME GUARD: old welcome wording in mail"); bad = 1
        return bad
    print(__doc__); return 2

if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
