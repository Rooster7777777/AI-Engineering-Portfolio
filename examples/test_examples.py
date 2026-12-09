import unittest
from approval_gate import ApprovalGate
from evidence_chain import append, verify


class ApprovalTests(unittest.TestCase):
    def test_requires_exact_approval(self):
        gate = ApprovalGate()
        self.assertFalse(gate.reserve("a", "v1", "web"))
        gate.approve("a", "v1")
        self.assertFalse(gate.reserve("a", "v2", "web"))
        self.assertTrue(gate.reserve("a", "v1", "web"))
        self.assertFalse(gate.reserve("a", "v1", "web"))

    def test_new_version_invalidates_old_approval(self):
        gate = ApprovalGate()
        gate.approve("a", "v1")
        gate.approve("a", "v2")
        self.assertFalse(gate.reserve("a", "v1", "web"))
        self.assertTrue(gate.reserve("a", "v2", "web"))


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.chain = []
        append(self.chain, {"event": "input"})
        self.seal = append(self.chain, {"event": "decision"})

    def test_valid(self):
        self.assertTrue(verify(self.chain, self.seal))

    def test_mutation(self):
        self.chain[0]["payload"]["event"] = "changed"
        self.assertFalse(verify(self.chain, self.seal))

    def test_truncation(self):
        self.assertFalse(verify(self.chain[:-1], self.seal))

    def test_reordering(self):
        self.assertFalse(verify(self.chain[::-1], self.seal))

    def test_payload_isolation(self):
        chain = []
        payload = {"value": 1}
        seal = append(chain, payload)
        payload["value"] = 2
        self.assertTrue(verify(chain, seal))


if __name__ == "__main__":
    unittest.main()
