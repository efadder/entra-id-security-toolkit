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

    def test_conflict_requires_activation(self):
        d = example()
        d["eligible"].append({"principalId": "jules", "roleDefinitionId": "approve"})
        row = evaluate(d)[2]
        self.assertEqual(row["status"], "review")
        self.assertEqual(row["metrics"]["activation_conflicts"], [["approve", "prepare"]])
        self.assertFalse(row["metrics"]["conflict"])
        d["active"].append(d["eligible"].pop())
        self.assertEqual(evaluate(d)[2]["status"], "hold")

    def test_eligibility_without_conflict(self):
        d = example()
        d["eligible"].append({"principalId": "jules", "roleDefinitionId": "view"})
        self.assertEqual(evaluate(d)[2]["status"], "clear")

    def test_conflict_is_a_pair_of_distinct_roles(self):
        for pair in (["prepare"], ["prepare", "prepare"], "approve"):
            d = example()
            d["conflicts"] = [pair]
            with self.assertRaises(ValueError):
                evaluate(d)

    def test_invalid_membership_is_not_expanded_into_characters(self):
        d = example()
        d["groups"]["finance"] = "casey"
        with self.assertRaises(ValueError):
            evaluate(d)

    def test_scope_mixing_needs_separate_reviews(self):
        d = example()
        d["active"][1]["directoryScopeId"] = "/division-b"
        with self.assertRaises(ValueError):
            evaluate(d)
