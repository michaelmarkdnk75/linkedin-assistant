"""RBGuard regression (R48, section 80). Needs tools/welcome_guard.py (PR 12). Run: python3 -I tests/test_rb_guard.py"""
import os, sys, json, subprocess, tempfile, unittest
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "rb_guard.py")
TD = tempfile.mkdtemp()
def run(*a): return subprocess.run([sys.executable, "-I", G, *a], capture_output=True, text=True)
def tmp(n, c):
    p = os.path.join(TD, n); open(p, "w", encoding="utf-8").write(c if isinstance(c, str) else json.dumps(c)); return p
WELCOME = "Hej Sarah\nTak for invitationen, godt at være forbundet 🙂 Jeg kan se, du er COO hos Conscia Danmark, spændende område. Hvad fik dig til at connecte? Jeg er selv i gang med at finde min næste rolle som IT-chef, så hvis du støder på noget relevant, hører jeg gerne fra dig.\nMange hilsner\nMichael"
EV = "Hos Dagrofa gik vi fra 600+ åbne sager til ca. 40, servicemål nået 12 mdr. af 12."
NEW = "Hej Sarah\nVi har været forbundet siden 2015, og som COO hos Conscia Danmark sidder du tæt på både drift og leverancer. Jeg leder efter en ny rolle som IT-chef, Head of IT eller IT-direktør. " + EV + " Kender du en virksomhed eller en person, der kunne have brug for en IT-chef, må du gerne svare med et navn.\nMange hilsner\nMichael"
SMALLTALK = NEW.replace("Kender du en virksomhed eller en person, der kunne have brug for en IT-chef, må du gerne svare med et navn.", "Hvordan går det hos jer?")
WELCOME = "Hej Sarah\nTak for invitationen, godt at være forbundet 🙂 Jeg kan se, du er COO hos Conscia Danmark, spændende område. Hvad fik dig til at connecte? Jeg er selv i gang med at finde min næste rolle som IT-chef, så hvis du støder på noget relevant, hører jeg gerne fra dig.\nMange hilsner\nMichael"
HEADOF = "Hej Sarah\nVi har været forbundet siden 2015. Jeg leder lige nu efter en ny rolle som head of eller direktør i IT, hvor IT er til for forretningen, med erfaring fra 75+ medarbejdere globalt.\nMange hilsner\nMichael"
OLD = "Hej Sarah. Vi har været forbundet siden 2015. Hvor mærker I NIS2 mest? Jeg arbejder selv med IT-drift og -ledelse og vil gerne holde kontakten.\nMange hilsner\nMichael"
def j(t, **kw):
    it = dict(id="X1", text=t, status="proposed", connected_year=2015); it.update(kw); return tmp("rb.json", {"items": [it]})
class RBGuard(unittest.TestCase):
    def test_clevel_passes(self): self.assertEqual(run("check", j(NEW)).returncode, 0)
    def test_bad_forms_rejected(self):
        for bad in (SMALLTALK, WELCOME, HEADOF, OLD): self.assertEqual(run("send-check", j(bad), "X1").returncode, 1, bad[:50])
    def test_invented_evidence_rejected(self): self.assertEqual(run("check", j(NEW.replace(EV, "Jeg har sparet 5 mio. kr."))).returncode, 1)
    def test_ret_exempt(self): self.assertEqual(run("check", j("Hej X, egen tekst", source="ret")).returncode, 0)
    def test_mail_box_retired_closing(self):
        bad = tmp("a.html", '<p style="border-left:3px solid #999">Hej X<br>Jeg arbejder selv med IT-drift og -ledelse og vil gerne holde kontakten.</p>')
        self.assertEqual(run("mail", bad).returncode, 1)
if __name__ == "__main__": unittest.main()
