#!/usr/bin/env python3
"""Template RB guard (UPDATED 02/12 23:36Z: items connected a year or more, field connected_year <= 2025 or kind "reconnect", use the RECONNECT form: 'Vi har været forbundet i mange år, siden <år>' + concrete detail + one soft question + 'Jeg er selv i gang med at finde min næste rolle som IT-chef ...'; welcome wording (Tak for invitationen, godt at være forbundet, Hvad fik dig til at connecte) is rejected for them. Recent inviters still use welcome_guard.)
Template RB guard (message_templates.md section RB, outreach_rules.md section 80, Michael 02/12-2026, R48).
RB = messages to 1st-degree contacts (C-level, IT leaders, headhunters, HR, PK rows) without a dated company signal.
Michael 02/12 13:51Z: EVERYONE gets the soft section Q text (thanks + one concrete detail + "Hvad fik dig til at connecte?" + "min næste rolle som IT-chef");
the head-of text is retired. An RB text must therefore pass tools/welcome_guard.py check_text (group "standard") AND must not contain the retired closing
"Jeg arbejder selv med IT-drift og -ledelse og vil gerne holde kontakten", loose topic questions, the head-of wording, CV/meeting asks.
(Michael's "skabelon R" for messages = RB; section R in message_templates.md stays the invitation note.)
Usage:
  rb_guard.py check <rb.json> [id ...]    items status proposed/approved (or named ids) must pass; exit 1 on violation
  rb_guard.py send-check <rb.json> <id>   run immediately before send_linkedin_message; exit 1 = DO NOT SEND
  rb_guard.py mail <html> [id ...]        approval mail: the retired closing is rejected in ANY proposal box; RB ids found in drafts/rb_*.json must pass and be in the mail verbatim
  rb_guard.py text <file>                 check a bare text file
Item fields: id, name, text, concrete (clause from verified headline, must occur in text) or concrete_unverified, status, source ("ret" = Michael's own corrected text, exempt, section 75)."""
import sys, re, json, glob, os, html, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
OLD = [
    r"holde kontakten", r"arbejder selv med it-drift", r"emne, jeg selv arbejder med",
    r"nis2", r"trusselsbillede", r"cyberresiliens", r"sikkerhed og drift til at trække sammen", r"hvad fylder mest",
    r"head of eller direktør", r"75\+", r"hvis du ser roller", r"kender en, jeg bør tale med", r"jeg leder lige nu", r"hvor it er til for forretningen",
]
BAN = [
    (r"fritstillet", "never mention 'fritstillet'"),
    (r"\bcv\b", "no CV request or attachment"),
    (r"møde|kaffe|sparring|kalender|\bopkald\b|\bkl\.\s*\d|\d{1,2}[:.]\d{2}", "no fixed meeting or time"),
    (r"kære", "not 'Kære'"), (r"med venlig hilsen", "not 'Med venlig hilsen'"),
]

def norm(t): return html.unescape(t).replace("\r", "").strip().lower()

def _wg():
    sp = importlib.util.spec_from_file_location("welcome_guard", os.path.join(HERE, "welcome_guard.py"))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

WELCOME = [r"tak for invitationen", r"godt at være forbundet", r"hvad fik dig til at connecte", r"tak for forbindelsen", r"velkommen"]
RECON = [
    (r"^hej \S", "must start with 'Hej <fornavn>'"),
    (r"forbundet i mange år, siden (19|20)\d\d", "must acknowledge the years: 'Vi har været forbundet i mange år, siden <år>'"),
    (r"jeg kan se, ", "needs one concrete live-checked detail ('Jeg kan se, ...')"),
    (r"jeg er selv i gang med at finde min næste rolle som it-chef, så hvis du støder på noget relevant, hører jeg gerne fra dig\.", "must be open about the job search: 'Jeg er selv i gang med at finde min næste rolle som IT-chef, så hvis du støder på noget relevant, hører jeg gerne fra dig.'"),
    (r"mange hilsner\s*\n\s*michael\s*$", "must end 'Mange hilsner / Michael'"),
]

def is_reconnect(it):
    if it.get("kind") == "reconnect": return True
    if it.get("kind") == "welcome": return False
    try: return int(it.get("connected_year", 9999)) <= 2025   # connected a year or more: never welcome wording
    except Exception: return False

def check_reconnect(text, concrete="", unverified=False):
    err = []; t = norm(text)
    for p in WELCOME:
        if re.search(p, t): err.append(f"WELCOME wording /{p}/ is wrong for a years-old connection (Michael 02/12 23:36Z): acknowledge the years instead")
    for p, m in RECON:
        if not re.search(p, t, re.M): err.append(m)
    if not (concrete or "").strip():
        if not unverified: err.append("concrete detail missing and concrete_unverified not set")
    elif concrete.strip().lower() not in t: err.append("concrete detail is not in the text")
    return err

def check_text(text, concrete="", unverified=False, reconnect=False):
    err = []; t = norm(text)
    if reconnect: err += check_reconnect(text, concrete, unverified)
    else:
        try: err += _wg().check_text("da", "standard", text, concrete, unverified)
        except Exception as e: err.append(f"welcome_guard.py unavailable ({e}): DO NOT SEND")
    for p in OLD:
        if re.search(p, t): err.append(f"RETIRED wording /{p}/ (section 80, Michael 02/12 13:51Z): use the soft section Q text")
    if "?" in t and t.count("?") != 1: err.append("exactly one soft question allowed")
    for p, m in BAN:
        if re.search(p, t): err.append(m)
    return err

def check_item(it):
    if it.get("source") == "ret": return []
    return check_text(it.get("text", ""), it.get("concrete", ""), bool(it.get("concrete_unverified")), is_reconnect(it))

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
        e = check_text(open(a[1], encoding="utf-8").read(), unverified=True)
        for x in e: print("RB GUARD:", x)
        return 1 if e else 0
    if c == "mail":
        raw = open(a[1], encoding="utf-8").read(); bad = 0
        for n, b in enumerate(boxes(raw), 1):
            if re.search(r"holde kontakten|arbejder selv med it-drift", norm(b)): print(f"RB GUARD box {n}: retired closing (section 80)"); bad = 1
        h = norm(re.sub(r"<br\s*/?>", "\n", raw))
        allrb = {i["id"]: i for f in sorted(glob.glob(os.path.join(ROOT, "drafts", "rb_*.json"))) for i in items(f)}
        ids = set(a[2:]) or set(re.findall(r"\b[A-Z]{1,4}\d{1,2}-\d+[a-z]?\b", html.unescape(raw)))
        for i in sorted(ids):
            if i not in allrb or allrb[i].get("status") not in ("proposed", "approved"): continue
            it = allrb[i]
            for e in check_item(it): print(f"RB GUARD {i}: {e}"); bad = 1
            if norm(it["text"]).split("\n", 1)[-1][:80] not in h: print(f"RB GUARD {i}: mail text differs from drafts/rb json"); bad = 1
        return bad
    print(__doc__); return 2

if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
