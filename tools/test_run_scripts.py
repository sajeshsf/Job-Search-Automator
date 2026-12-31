import json,py_compile,re,sys,tempfile,unittest
from pathlib import Path
T=Path(__file__).resolve().parent; S=T/'run-scripts'
sys.path[:0]=[str(T),str(S/'recruiters')]
import check_private,rate

class Private(unittest.TestCase):
    def kinds(self,t): return {k for _,k,_ in check_private.find(t)}
    def test_finds(self):   # built from parts, so that this file passes the check itself
        for text,kind in ((f'write to jo.doe{"@"}mail.com','email address'),('call 312-867'+'-5309','phone number'),
            ('docs.google.com/spreadsheets/d/'+'a1B2'*11,'Google file link or id'),('linkedin.com/in/'+'jo-doe-1','LinkedIn profile'),
            ('chan_'+'01AbCdEfGhIjKl','project link or id'),('Google_Drive_'+'0a1b2c3d','connector id')): self.assertIn(kind,self.kinds(text),text)
    def test_lets_placeholders_pass(self):
        self.assertEqual(self.kinds('you@example.com linkedin.com/in/handle /d/<id>/edit 2026-12-30 312-555-0100 noreply@anthropic.com'),set())

class Scripts(unittest.TestCase):
    def test_compile(self):
        with tempfile.TemporaryDirectory() as d:
            for f in S.rglob('*.py'): py_compile.compile(str(f),cfile=f'{d}/x.pyc',doraise=True)
    def test_profile_example(self):
        p=json.loads((S/'profile.example.json').read_text())
        for v in p['patterns'].values(): re.compile(v,re.I)
        for r in p['title_rules']:
            for k in ('any','all','none'): self.assertLessEqual(set(r.get(k,[])),set(p['patterns']))
    def test_every_profile_key_has_an_example(self):
        p=json.loads((S/'profile.example.json').read_text())
        used={k for f in S.rglob('*.py') for k in re.findall(r"\bPR(?:OF)?(?:\.get\(|\[)'(\w+)'",f.read_text())}
        self.assertLessEqual(used,set(p))
    def test_resume_example(self):
        r=json.loads((S/'resume/resume.example.json').read_text())
        for a in r['archetypes'].values():
            for j in r['jobs']: self.assertLessEqual(set(a.get(j['key'],'').split()),set(r['bullets']))
            self.assertLessEqual(set(a['S'].split()),set(r['skills']))
    def test_rating(self):
        d=json.loads((S/'recruiters/recruiters.example.json').read_text()); rows=rate.table(d)
        self.assertEqual([r[0] for r in rows],[90,41]); self.assertEqual(rows[0][1],(35,25,20,2,5,3))
        d['people'][0]['opener']='x'*300
        with self.assertRaises(ValueError): rate.table(d)

if __name__=='__main__': unittest.main()
