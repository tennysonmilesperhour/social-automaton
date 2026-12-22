import copy
import json
import tempfile
import unittest
from pathlib import Path
from datetime import date
import memory

def fixture(topic="first", **updates):
    row = dict(id=f"2026-12-21--codex--{topic}", date="2026-12-21", author="codex",
               kind="handoff", status="open", topic=topic, scope="sample", window="2026-12-21 Mountain",
               finding="Ask a question", limits="No conclusion", next="Review", sources=["plan/first-record.md"],
               metrics=[dict(label="first saves", count=0, denominator=0)])
    row.update(updates)
    return row

class MemoryTest(unittest.TestCase):
    def check(self, *entries):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for row in entries:
                (root / (row["id"] + ".json")).write_text(json.dumps(row))
            return memory.validate(root)

    def test_valid_and_null(self):
        a = fixture(metrics=[dict(label="unknown",count=None,denominator=None)])
        rows, errors = self.check(a)
        self.assertEqual(errors, [])
        self.assertIn("unknown: unavailable", memory.digest(rows))
    def test_bad_denominator(self):
        _, errors = self.check(fixture(metrics=[dict(label="saves",count=4,denominator=3)]))
        self.assertTrue(errors)
    def test_sensitive_and_unknown_fields(self):
        _, errors = self.check(fixture(finding="private@example.com"))
        self.assertTrue(errors)
        _, errors = self.check(fixture(customer_id="not-allowed"))
        self.assertTrue(errors)
    def test_pending_and_resolved(self):
        a=fixture(review_by="2026-12-21")
        b=fixture("reply",kind="decision",status="resolved",responds_to=[a["id"]])
        rows, errors = self.check(a)
        self.assertFalse(errors)
        self.assertIn("REVIEW DUE",memory.digest(rows,today=date(2026,12,21)))
        rows, errors = self.check(a,b)
        self.assertFalse(errors)
        self.assertNotIn("REVIEW DUE",memory.digest(rows,today=date(2026,12,21)))
    def test_correction_and_history(self):
        a=fixture("old",finding="retired creative",kind="decision",status="verified")
        b=fixture("new",finding="replacement creative",kind="decision",status="verified",supersedes=[a["id"]])
        rows, errors = self.check(a,b)
        self.assertFalse(errors)
        self.assertNotIn("retired creative",memory.digest(rows))
        self.assertIn("retired creative",memory.digest(rows,True))
    def test_missing_and_circular_reference(self):
        a=fixture(supersedes=["missing"])
        self.assertTrue(self.check(a)[1])
        a=fixture("a",supersedes=["2026-12-21--codex--b"])
        b=fixture("b",supersedes=[a["id"]])
        self.assertTrue(self.check(a,b)[1])

if __name__ == "__main__":
    unittest.main()
