import unittest
from test_contract import example
from engine import evaluate


class Decisions(unittest.TestCase):

    def test_nested_cycle(self):
        d = example()
        d["groups"]["team"].append("finance")
        self.assertEqual(len(evaluate(d)), 4)

    def test_exception_never_clears(self):
        d = example()
        d["proposed_exclusions"] = ["devon"]
        self.assertEqual(evaluate(d)[1]["status"], "review")

    def test_eligibility_does_not_activate(self):
        d = example()
        d["eligible"].append({"principalId":"jules","roleDefinitionId":"approve"})
        self.assertFalse(evaluate(d)[2]["metrics"]["conflict"])

    def test_unresolved(self):
        d = example()
        d["users"].pop()
        self.assertEqual(evaluate(d)[-1]["evidence"], "Unresolved identity")
