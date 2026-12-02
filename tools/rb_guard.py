#!/usr/bin/env python3
"""Template RB guard (message_templates.md section RB, outreach_rules.md section 80, Michael 02/12-2026, R48).
RB = open job-search message to 1st-degree C-level/IT contacts without a dated company signal. (Michael calls it "skabelon R";
section R in message_templates.md stays the INVITATION note, so the message template is named RB in files.)
Every RB draft must be open about the job search, must not hide the errand behind a topic question, and must not use the retired
closing "Jeg arbejder selv med IT-drift og -ledelse og vil gerne holde kontakten".
Usage:
  rb_guard.py check <rb.json> [id ...]    items status proposed/approved (or named ids) must pass; exit 1 on violation
  rb_guard.py send-check <rb.json> <id>   run immediately before send_linkedin_message; exit 1 = DO NOT SEND
  rb_guard.py mail <html> [id ...]        approval mail: every proposal box that looks like a 1st-degree message ("forbundet siden") must pass,
                                          the retired closing is rejected in ANY proposal box, and RB ids found in drafts/rb_*.json must be in the mail verbatim
  rb_guard.py text <file>                 check a bare text file
Item fields: id, name, text, status, source ("ret" = Michael's own corrected text, exempt from wording rules, section 75)."""
import sys, re, json, glob, os, html

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
# Retired wording: closing + loose topic questions (the 28/11 PK29-6..13 texts).
OLD = [
    r"holde kontakten", r"arbejder selv med it-drift", r"det er et emne, jeg selv arbejder med", r"emne, jeg selv arbejder med",
    r"nis2", r"trusselsbillede", r"cyberresiliens", r"sikkerhed og drift til at trække sammen", r"hvad fylder mest",
]
REQ = [
    (r"^hej \S", "must start with 'Hej <fornavn>'"),
    (r"forbundet siden (19|20)\d\d", "must say 'Vi har været forbundet siden <år>'"),
    (r"jeg leder lige nu efter en ny rolle som head of eller direktør i it", "must openly say 'Jeg leder lige nu efter en ny rolle som head of eller direktør i IT'"),
    (r"hvor it er til for forretningen", "missing 'hvor IT er til for forretningen'"),
    (r"med erfaring fra 75\+ medarbejdere globalt", "missing 'med erfaring fra 75+ medarbejdere globalt'"),
    (r"hvis du ser roller eller kender en, jeg bør tale med, hører jeg meget gerne fra dig\.", "missing the closing ask 'Hvis du ser roller eller kender en, jeg bør tale med, hører jeg meget gerne fra dig.'"),
    (r"mange hilsner\s*\n\s*michael\s*$", "must end 'Mange hilsner / Michael'"),
]
BAN = [
    (r"\?", "no question marks: no loose topic question, the errand is stated openly"),
    (r"fritstillet", "never lead with or mention 'fritstillet'"),
    (r"\bcv\b", "no CV request or attachment"),
    (r"møde|kaffe|sparring|kalender|\bopkald\b|\bkl\.\s*\d|\d{1,2}[:.]\d{2}", "no fixed meeting or time"),
    (r"kære", "not 'Kære'"), (r"med venlig hilsen", "not 'Med venlig hilsen'"),
    (r"[\U0001F300-\U0001FAFF☀-➿]", "no emojis"),
]

def norm(t): return html.unescape(t).replace("\r", "").strip().lower()

def check_text(text):
    err = []; t = norm(text)
    for p in OLD:
        if re.search(p, t): err.append(f"RETIRED wording /{p}/ (section 80): the errand must be stated openly, not hidden behind a topic")
    for p, m in REQ:
        if not re.search(p, t, re.M): err.append(m)
    for p, m in BAN:
        if re.search(p, t): err.append(m)
    # observation must come BEFORE the job sentence, and the job sentence must not be the first sentence after the greeting
    i = t.find("forbundet siden"); j = t.find("jeg leder lige nu")
    if i >= 0 and j >= 0 and j < i: err.append("job sentence must come after the factual observation, never lead with it")
    if len(text) > 700: err.append(f"{len(text)} chars > 700")
    return err

def check_item(it):
    if it.get("source") == "ret": return []
    return check_text(it.get("text", ""))

def items(path): return json.load(open(path, encoding="utf-8")).get("items", [])

def run(its, only=None):
    bad = 0
    for it in its:
        if only is not None:
            if it["id"] not in only: continue
        elif it.get("status") not in ("proposed", "approved"): continue
        for e in check_item(it): print(f"RB GUARD {it['id']}: {e}"); bad = 1
    return bad

def boxes(raw):
    return [html.unescape(re.sub(r"<br\s*/?>", "\n", m)).strip() for m in re.findall(r'<p style="border-left[^>]*>(.*?)</p>', raw, re.S)]

def main(a):
    if not a: print(__doc__); return 2
    c = a[0]
    if c == "check": return run(items(a[1]), set(a[2:]) or None)
    if c == "send-check":
        its = [i for i in items(a[1]) if i["id"] == a[2]]
        if not its: print("RB GUARD: id not in", a[1]); return 1
        return run(its, {a[2]})
    if c == "text":
        e = check_text(open(a[1], encoding="utf-8").read())
        for x in e: print("RB GUARD:", x)
        return 1 if e else 0
    if c == "mail":
        raw = open(a[1], encoding="utf-8").read(); bad = 0
        for n, b in enumerate(boxes(raw), 1):
            l = norm(b)
            if re.search(r"holde kontakten|arbejder selv med it-drift", l): print(f"RB GUARD box {n}: retired closing (section 80)"); bad = 1
            if "forbundet siden" in l:
                for e in check_text(b):
                    print(f"RB GUARD box {n}: {e}"); bad = 1
        h = norm(re.sub(r"<br\s*/?>", "\n", raw))
        allrb = {i["id"]: i for f in sorted(glob.glob(os.path.join(ROOT, "drafts", "rb_*.json"))) for i in items(f)}
        ids = set(a[2:]) or set(re.findall(r"\b[A-Z]{1,4}\d{1,2}-\d+r?\b", html.unescape(raw)))
        for i in sorted(ids):
            if i not in allrb: continue
            it = allrb[i]
            for e in check_item(it): print(f"RB GUARD {i}: {e}"); bad = 1
            if norm(it["text"]).split("\n", 1)[-1][:80] not in h: print(f"RB GUARD {i}: mail text differs from drafts/rb json"); bad = 1
        return bad
    print(__doc__); return 2

if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
