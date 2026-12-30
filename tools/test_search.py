import gzip, json, os, subprocess, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(__file__)); import search
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class T(unittest.TestCase):
    def test_index_shape(self):
        n = 0
        for r in search.load_skills():
            self.assertEqual(set(r), {"id", "name", "source", "installs"}); self.assertGreaterEqual(r["installs"], 50); n += 1
        self.assertGreater(n, 60000)
    def test_no_duplicate_names(self):
        names = [r["name"].lower() for r in search.load_skills()]; self.assertEqual(len(names), len(set(names)))
    def test_size_limit(self):
        self.assertLess(os.path.getsize(os.path.join(ROOT, "index", "candidates.jsonl.gz")), 10_000_000)
    def test_search_ranks_name_match(self):
        rows = [{"id": "a/b/code-review", "name": "code-review", "source": "a/b", "installs": 100}, {"id": "a/b/xyz", "name": "xyz", "source": "a/b", "installs": 5000}]
        r = search.search("code review helper", skills=rows); self.assertEqual(r[0][1]["name"], "code-review")
    def test_prompts_have_no_body(self):
        for r in search.load_prompts():
            self.assertLessEqual(len(r.get("description", "")), 200); self.assertIn("ref", r)
    def test_cli(self):
        o = subprocess.run([sys.executable, "-B", os.path.join(ROOT, "tools", "search.py"), "frontend design", "--top", "3"], capture_output=True, text=True, check=True).stdout
        self.assertEqual(len([l for l in o.strip().splitlines() if not l.startswith("[")]), 3)
    def test_reviews_shape(self):
        R = search.load_reviews(); keys = [(r["tur"], r["ad"].lower()) for r in R]; self.assertEqual(len(keys), len(set(keys)))
        for r in R:
            self.assertEqual(set(r), {"tur", "ad", "kaynak", "yol", "commit", "lisans", "durum", "neden", "etiket", "tarih"})
            self.assertIn(r["durum"], {"KULLANILABILIR", "ARSIV", "ELENDI"}); self.assertTrue(r["neden"]); self.assertLessEqual(len(r["neden"]), 200)
            if r["kaynak"]: self.assertRegex(r["commit"], r"^[0-9a-f]{40}$")
            if r["durum"] == "KULLANILABILIR": self.assertNotIn(r["lisans"], ("", "YOK"))
    def test_hidden_keeps_partly_used_sources(self):
        def r(k, y, d): return {"kaynak": k, "yol": y, "durum": d}
        src, pairs = search.hidden([r("A/x", "", "ELENDI"), r("b/y", "", "ELENDI"), r("b/y", "skills/iyi", "ARSIV"), r("b/y", "skills/kotu", "ELENDI")])
        self.assertEqual(src, {"a/x"}); self.assertEqual(pairs, {("b/y", "kotu")})
    def test_reviewed_first_and_eliminated_hidden(self):
        def run(*a): return subprocess.run([sys.executable, "-B", os.path.join(ROOT, "tools", "search.py"), *a], capture_output=True, text=True, check=True, encoding="utf-8", env={**os.environ, "PYTHONIOENCODING": "utf-8"}).stdout
        self.assertTrue(run("sunucu zaman aşımı", "--top", "3").startswith("[KULLANILABILIR] release-it"))
        self.assertNotIn("twilio/ai", run("twilio sms", "--top", "10")); self.assertIn("twilio/ai", run("twilio sms", "--top", "10", "--hepsi"))
if __name__ == "__main__": unittest.main()
