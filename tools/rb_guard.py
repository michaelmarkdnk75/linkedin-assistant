#!/usr/bin/env python3
"""C-LEVEL FORM (Michael 02/12 23:39Z, supersedes the 23:36Z reconnect form and the Q welcome for 1st-degree PK messages): items with kind "clevel" (default when connected_year <= 2025) must be peer-direct: "Vi har været forbundet siden <år>" + observation + "Jeg leder efter en ny rolle som IT-chef, Head of IT eller IT-direktør." + exactly ONE verbatim line from plans/evidence_bank.md + the concrete ask "Kender du en i dit netværk som jeg måske bør tale med, eller ser du måske en mulighed hos jer?" No small talk, no welcome wording; the evidence line must be a RESULT (c/e/f); exactly one question, the closing ask. Recent inviters (kind "welcome") still use welcome_guard.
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
    (r"møde|kaffe|sparring|kalender|\bopkald\b|\bkl\.\s*\d|\b\d{1,2}[:.]\d{2}\b", "no fixed meeting or time"),
    (r"kære", "not 'Kære'"), (r"med venlig hilsen", "not 'Med venlig hilsen'"),
]

def norm(t): return html.unescape(t).replace("\r", "").strip().lower()

def _wg():
    sp = importlib.util.spec_from_file_location("welcome_guard", os.path.join(HERE, "welcome_guard.py"))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

WELCOME = [r"tak for invitationen", r"godt at være forbundet", r"hvad fik dig til at connecte", r"tak for forbindelsen", r"velkommen"]
CLEVEL = [
    (r"^hej \S", "must start with 'Hej <fornavn>'"),
    (r"forbundet siden (19|20)\d\d", "must say 'Vi har været forbundet siden <år>'"),
    (r"jeg leder efter en ny rolle som it-chef, head of it eller it-direktør\.", "must say plainly: 'Jeg leder efter en ny rolle som IT-chef, Head of IT eller IT-direktør.'"),
    (r"kender du en i dit netværk som jeg måske bør tale med, eller ser du måske en mulighed hos jer\?", "must end with the concrete easy ask 'Kender du en i dit netværk som jeg måske bør tale med, eller ser du måske en mulighed hos jer?'"),
    (r"mange hilsner\s*\n\s*michael\s*$", "must end 'Mange hilsner / Michael'"),
]

RESULT_ONLY = "cef"   # Michael 02/12 23:46Z: the one line about him must be a RESULT (c, e; f = genuine NIS2 signal), not a scope line
def evidence_lines(allowed="acdef"):
    out = []
    try:
        for l in open(os.path.join(ROOT, "plans", "evidence_bank.md"), encoding="utf-8"):
            parts = [x.strip() for x in l.split("|")]
            if len(parts) >= 4 and re.fullmatch(r"[a-z]", parts[0]) and parts[0] in allowed: out.append(parts[2])
    except Exception: pass
    return out

def is_reconnect(it):
    k = it.get("kind")
    if k == "welcome": return False
    if k in ("clevel", "reconnect"): return True
    try: return int(it.get("connected_year", 9999)) <= 2025   # connected a year or more: never welcome wording
    except Exception: return False

def check_reconnect(text, concrete="", unverified=False):
    """C-level form (Michael 02/12 23:39Z): peer tone, plain about the job search and target roles, exactly ONE evidence-bank line, a concrete easy ask. No small talk."""
    err = []; t = norm(text)
    for p in WELCOME:
        if re.search(p, t): err.append(f"WELCOME wording /{p}/ is wrong for a years-old connection (Michael 02/12 23:36Z)")
    for p, m in CLEVEL:
        if not re.search(p, t, re.M): err.append(m)
    if re.search(r"hvordan går det|hvordan har du det|hvordan er det", t): err.append("no small talk ('Hvordan går det ...'): a COO will not answer it (Michael 02/12 23:39Z)")
    if t.count("?") != 1: err.append("exactly one question allowed: the closing ask")
    ev = [e for e in evidence_lines(RESULT_ONLY) if e.lower() in t]
    if len(ev) != 1: err.append("exactly ONE line from plans/evidence_bank.md (a, c, d, e, f) must be in the text, verbatim (found %d)" % len(ev))
    if len(text) > 600: err.append(f"{len(text)} chars > 600")
    return err

def check_text(text, concrete="", unverified=False, reconnect=False):
    err = []; t = norm(text)
    if reconnect: err += check_reconnect(text, concrete, unverified)
    else:
        try: err += _wg().check_text("da", "standard", text, concrete, unverified)
        except Exception as e: err.append(f"welcome_guard.py unavailable ({e}): DO NOT SEND")
    for p in OLD:
        if re.search(p, t): err.append(f"RETIRED wording /{p}/ (section 80, Michael 02/12 13:51Z): use the soft section Q text")
    if "?" in t and not reconnect and t.count("?") != 1: err.append("exactly one soft question allowed")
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
