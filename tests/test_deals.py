import contextlib, io, os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "sales_kit", "skill", "scripts"))
import deals


class DealsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        deals.DIR = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def run_cmd(self, *a):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            deals.main(list(a))
        return out.getvalue()

    def add(self, name, country="India", *extra):
        self.run_cmd("add", name, "--country", country, "--source", "x", *extra)

    def test_consent_country_blocked(self):
        self.add("A", "Spain")
        self.assertIn("BLOCKED", self.run_cmd("check", "A"))

    def test_stop_blocks_same_contact(self):
        self.add("A", "India", "--contact", "a@x.com")
        self.run_cmd("stop", "A")
        self.add("B", "India", "--contact", "A@x.com")
        self.assertIn("BLOCKED", self.run_cmd("check", "B"))
        with self.assertRaises(SystemExit):
            self.run_cmd("log", "B", "hi", "--sent")

    def test_daily_cap(self):
        deals.save("project.json", {"daily_new_contacts": 1})
        self.add("A"); self.add("B")
        self.run_cmd("log", "A", "hi", "--sent")
        self.assertIn("daily limit", self.run_cmd("check", "B"))

    def test_contact_added_and_stop_honoured(self):
        self.add("A"); self.add("B")
        self.run_cmd("stop", "A")
        self.run_cmd("contact", "A", "--contact", "a@x.com", "--source", "u")
        self.run_cmd("contact", "B", "--contact", "a@x.com", "--source", "u")
        self.assertIn("BLOCKED", self.run_cmd("check", "B"))

    def test_forecast(self):
        self.add("A", "India", "--value", "100")
        self.run_cmd("log", "A", "quoted", "--stage", "proposal")
        self.assertIn("likely: 60", self.run_cmd("forecast"))


if __name__ == "__main__":
    unittest.main()
