import unittest
from checkpoint_gate import decide


class CheckpointGateTests(unittest.TestCase):
    def setUp(self):
        self.s = dict(schema=1, plan=["CP0", "CP1", "CP2"], current="CP0",
                      mode="owner_review", status="active", kit_revision="pinned")

    def review(self):
        self.s.update(status="awaiting_owner_review", review_revision="rev1",
                      review_packet="evidence/CP0/index.md")

    def approve(self):
        self.review()
        self.s.update(status="accepted", approval=dict(checkpoint="CP0",
            revision="rev1", next="CP1", owner_decision="Owner approved exact CP0 packet and CP1"))

    def test_active(self):
        self.assertTrue(decide(self.s, "CP0")["allowed"])
        self.assertFalse(decide(self.s, "CP1")["allowed"])

    def test_blocked(self):
        self.s["status"] = "blocked"
        self.assertFalse(decide(self.s, "CP2")["allowed"])
        self.assertTrue(decide(self.s, "CP0")["allowed"])

    def test_awaiting(self):
        self.review()
        self.assertFalse(decide(self.s, "CP1")["allowed"])

    def test_accept_exact(self):
        self.approve()
        self.assertTrue(decide(self.s, "CP1")["allowed"])

    def test_skip(self):
        self.approve()
        self.assertFalse(decide(self.s, "CP2")["allowed"])

    def test_stale_revision(self):
        self.approve()
        self.s["review_revision"] = "rev2"
        self.assertFalse(decide(self.s, "CP1")["allowed"])

    def test_wrong_next(self):
        self.approve()
        self.s["approval"]["next"] = "CP2"
        self.assertFalse(decide(self.s, "CP1")["allowed"])

    def test_wrong_cp(self):
        self.approve()
        self.s["approval"]["checkpoint"] = "CP2"
        self.assertFalse(decide(self.s, "CP1")["allowed"])

    def test_empty_decision(self):
        self.approve()
        self.s["approval"]["owner_decision"] = ""
        self.assertFalse(decide(self.s, "CP1")["allowed"])

    def test_continuous(self):
        self.review()
        self.s.update(mode="continuous", authorized_end="CP2", scope_authorization="Owner approved CP0-CP2")
        self.assertTrue(decide(self.s, "CP1")["allowed"])
        self.assertFalse(decide(self.s, "CP2")["allowed"])

    def test_continuous_end(self):
        self.review()
        self.s.update(mode="continuous", authorized_end="CP0", scope_authorization="CP0 only")
        self.assertFalse(decide(self.s, "CP1")["allowed"])

    def test_continuous_missing_permission(self):
        self.review()
        self.s.update(mode="continuous", authorized_end="CP2")
        with self.assertRaises(ValueError):
            decide(self.s, "CP1")

    def test_unreviewed(self):
        self.s["status"] = "accepted"
        with self.assertRaises(ValueError):
            decide(self.s, "CP1")

    def test_duplicate_plan(self):
        self.s["plan"] = ["CP0", "CP0", "CP2"]
        with self.assertRaises(ValueError):
            decide(self.s, "CP1")

    def test_complete(self):
        self.s["status"] = "complete"
        self.assertFalse(decide(self.s, "CP1")["allowed"])


if __name__ == "__main__":
    unittest.main()
