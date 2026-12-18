import unittest
from triage import matrix, parse_input, ROOT, table, triage


class TriageTests(unittest.TestCase):
    def setUp(self):
        self.data = parse_input((ROOT / "examples/input.json").read_bytes())

    def test_matrix(self):
        self.assertEqual(list(matrix()), [
            ("absent", "CLEAR", "REVIEW", "REVIEW"),
            ("eligible", "REVIEW", "REVIEW", "REVIEW"),
            ("active", "HOLD", "HOLD", "HOLD")])
        self.assertIn(table(), (ROOT / "README.md").read_text(encoding="utf8"))

    def test_missing_observation_is_unknown(self):
        rows = {r["subject"]: r for r in triage(self.data, {})}
        self.assertEqual(rows["jules"]["outcome"], "review")
        self.assertEqual(rows["casey"]["outcome"], "hold")
        self.assertEqual(rows["devon"]["outcome"], "hold")

    def test_mismatched_subject_or_untrusted_verdict(self):
        for signal in ({"ghost": "routine"}, {"jules": "allow"}, {"jules": None}):
            with self.assertRaises(ValueError):
                triage(self.data, signal)
