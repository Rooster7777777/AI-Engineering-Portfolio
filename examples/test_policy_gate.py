import unittest
from policy_gate import Claim, Decision, Outcome, Review, evaluate


class PolicyGateTests(unittest.TestCase):
    def setUp(self):
        self.evidence = {"e1": "verified"}
        self.claims = (Claim("e1", "verified"),)

    def test_verified_claim_is_only_review_eligible(self):
        self.assertEqual(evaluate(Review(self.claims), self.evidence).outcome,
                         Outcome.ALLOW_REVIEW)

    def test_unknown_evidence(self):
        self.assertEqual(evaluate(Review((Claim("e2", "verified"),)), self.evidence).outcome,
                         Outcome.ABSTAIN)

    def test_contradiction(self):
        self.assertEqual(evaluate(Review((Claim("e1", "wrong"),)), self.evidence).outcome,
                         Outcome.REJECT)

    def test_missing_claims(self):
        self.assertEqual(evaluate(Review(()), self.evidence).outcome, Outcome.ABSTAIN)

    def test_conflicted_analysis_abstains(self):
        self.assertEqual(evaluate(Review(self.claims, conflicted=True), self.evidence).outcome,
                         Outcome.ABSTAIN)

    def test_blocking_objection(self):
        self.assertEqual(evaluate(Review(self.claims, blocking_objection=True), self.evidence).outcome,
                         Outcome.REJECT)

    def test_expiry(self):
        self.assertEqual(evaluate(Review(self.claims), self.evidence, expired=True).outcome,
                         Outcome.REJECT)
