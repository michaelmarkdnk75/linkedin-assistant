"""RBGuard regression (R48, section 80). Run: python3 -I tests/test_rb_guard.py"""
import os, sys, json, subprocess, tempfile, unittest
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "rb_guard.py")
TD = tempfile.mkdtemp()
def run(*a): return subprocess.run([sys.executable, "-I", G, *a], capture_output=True, text=True)
def tmp(n, c):
    p = os.path.join(TD, n); open(p, "w", encoding="utf-8").write(c if isinstance(c, str) else json.dumps(c)); return p
NEW = "Hej Sarah\nVi har været forbundet siden 2015, og som COO hos Conscia Danmark sidder du tæt på både drift og leverancer. Jeg leder lige nu efter en ny rolle som head of eller direktør i IT, hvor IT er til for forretningen, med erfaring fra 75+ medarbejdere globalt. Hvis du ser roller eller kender en, jeg bør tale med, hører jeg meget gerne fra dig.\nMange hilsner\nMichael"
OLD = "Hej Sarah. Vi har været forbundet siden 2015. Som COO hos Conscia Danmark sidder du tæt på både drift og leverancer. Hvor mærker I NIS2 mest hos jeres kunder? Jeg arbejder selv med IT-drift og -ledelse og vil gerne holde kontakten.\nMange hilsner\nMichael"
def j(t, **kw):
    it = dict(id="X1", text=t, status="proposed"); it.update(kw); return tmp("rb.json", {"items": [it]})
class RBGuard(unittest.TestCase):
    def test_new_passes(self): self.assertEqual(run("check", j(NEW)).returncode, 0)
    def test_old_rejected(self):
        r = run("send-check", j(OLD), "X1"); self.assertEqual(r.returncode, 1); self.assertIn("RETIRED", r.stdout)
    def test_missing_job_sentence_rejected(self):
        self.assertEqual(run("check", j(NEW.replace("Jeg leder lige nu efter en ny rolle som head of eller direktør i IT, hvor IT er til for forretningen, med erfaring fra 75+ medarbejdere globalt. ", ""))).returncode, 1)
    def test_question_meeting_cv_fritstillet_rejected(self):
        for bad in ("Hvad fylder mest?", "Skal vi tage en kaffe?", "Send mig dit CV.", "Jeg er fritstillet."):
            self.assertEqual(run("check", j(NEW.replace("Hvis du ser", bad + " Hvis du ser"))).returncode, 1, bad)
    def test_ret_exempt(self): self.assertEqual(run("check", j("Hej X, egen tekst", source="ret")).returncode, 0)
    def test_mail_boxes(self):
        bad = tmp("a.html", '<p style="border-left:3px solid #999">Hej X<br>Jeg arbejder selv med IT-drift og -ledelse og vil gerne holde kontakten.</p>')
        ok = tmp("b.html", '<p style="border-left:3px solid #999">' + NEW.replace("\n", "<br>") + "</p>")
        self.assertEqual(run("mail", bad).returncode, 1); self.assertEqual(run("mail", ok).returncode, 0)
if __name__ == "__main__": unittest.main()
