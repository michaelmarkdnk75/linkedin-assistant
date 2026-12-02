"""RBGuard regression (R48, section 80). Needs tools/welcome_guard.py (PR 12). Run: python3 -I tests/test_rb_guard.py"""
import os, sys, json, subprocess, tempfile, unittest
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "rb_guard.py")
TD = tempfile.mkdtemp()
def run(*a): return subprocess.run([sys.executable, "-I", G, *a], capture_output=True, text=True)
def tmp(n, c):
    p = os.path.join(TD, n); open(p, "w", encoding="utf-8").write(c if isinstance(c, str) else json.dumps(c)); return p
WELCOME = "Hej Sarah\nTak for invitationen, godt at være forbundet 🙂 Jeg kan se, du er COO hos Conscia Danmark, spændende område. Hvad fik dig til at connecte? Jeg er selv i gang med at finde min næste rolle som IT-chef, så hvis du støder på noget relevant, hører jeg gerne fra dig.\nMange hilsner\nMichael"
NEW = "Hej Sarah\nVi har været forbundet i mange år, siden 2015. Jeg kan se, du er COO hos Conscia Danmark, og at du sidder tæt på både drift og leverancer. Hvordan går det hos jer? Jeg er selv i gang med at finde min næste rolle som IT-chef, så hvis du støder på noget relevant, hører jeg gerne fra dig.\nMange hilsner\nMichael"
HEADOF = "Hej Sarah\nVi har været forbundet siden 2015. Jeg leder lige nu efter en ny rolle som head of eller direktør i IT, hvor IT er til for forretningen, med erfaring fra 75+ medarbejdere globalt. Hvis du ser roller eller kender en, jeg bør tale med, hører jeg meget gerne fra dig.\nMange hilsner\nMichael"
OLD = "Hej Sarah. Vi har været forbundet siden 2015. Hvor mærker I NIS2 mest? Jeg arbejder selv med IT-drift og -ledelse og vil gerne holde kontakten.\nMange hilsner\nMichael"
def j(t, **kw):
    it = dict(id="X1", text=t, status="proposed", concrete="COO hos Conscia Danmark", connected_year=2015); it.update(kw); return tmp("rb.json", {"items": [it]})
class RBGuard(unittest.TestCase):
    def test_reconnect_passes(self): self.assertEqual(run("check", j(NEW)).returncode, 0)
    def test_welcome_rejected_for_old_connection(self): self.assertEqual(run("check", j(WELCOME)).returncode, 1)
    def test_headof_and_old_closing_rejected(self):
        for bad in (HEADOF, OLD): self.assertEqual(run("send-check", j(bad), "X1").returncode, 1)
    def test_loose_question_cv_meeting_rejected(self):
        for bad in ("Hvad fylder mest?", "Skal vi tage en kaffe?", "Send mig dit CV.", "Jeg er fritstillet."):
            self.assertEqual(run("check", j(NEW.replace("Hvordan går", bad + " Hvordan går"))).returncode, 1, bad)
    def test_ret_exempt(self): self.assertEqual(run("check", j("Hej X, egen tekst", source="ret")).returncode, 0)
    def test_mail_boxes(self):
        bad = tmp("a.html", '<p style="border-left:3px solid #999">Hej X<br>Jeg arbejder selv med IT-drift og -ledelse og vil gerne holde kontakten.</p>')
        self.assertEqual(run("mail", bad).returncode, 1)
if __name__ == "__main__": unittest.main()
