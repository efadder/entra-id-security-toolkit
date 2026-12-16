import json
import unittest
from pathlib import Path
from review import review


class Directory(unittest.TestCase):
    def setUp(self):
        self.input = json.loads(Path("sample.json").read_text())

    def test_separate_eligibility(self):
        report = review(self.input)
        self.assertEqual([r["origin"] for r in report["assignments"]], ["Assigned", "Activated", "Eligible"])
        self.assertFalse(report["policies"][0]["enabled"])
        self.assertIn("recovery", report["policies"][0]["users"]["excludeGroups"])

    def test_unmatched_principal(self):
        self.input["registration"] = []
        self.assertIn("isMfaRegistered unknown", review(self.input)["assignments"][0]["review"])

    def test_missing_collection(self):
        del self.input["eligible"]
        with self.assertRaises(ValueError):
            review(self.input)
