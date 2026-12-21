import datetime as dt
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from seller_queue import reserve, ROOT, HANDLE, ZONE


class QueueTests(unittest.TestCase):
    def setUp(self):
        self.folder = TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.root = Path(self.folder.name)
        self.rows = json.loads((ROOT / "plan/seller-demos.json").read_text())
        for row in self.rows:
            # Simulate pending rows only in this private in-memory fixture.
            row["status"] = "ready"
            rel = Path("assets/geck-inspect") / ("gi-" + row["id"] + "-v4.jpg")
            (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.root / rel).write_bytes((ROOT / rel).read_bytes())
        self.now = dt.datetime.fromisoformat(self.rows[0]["date"]).replace(hour=18, tzinfo=ZONE)

    def test_dates_and_duplicates(self):
        for row in self.rows:
            when = dt.datetime.fromisoformat(row["date"]).replace(hour=18, tzinfo=ZONE)
            args = (self.rows, self.root, HANDLE, when.astimezone(dt.timezone.utc))
            self.assertFalse(reserve(*args)["reserved"])
            self.assertTrue(reserve(*args, live=True)["reserved"])
            self.assertRaises(ValueError, reserve, *args, live=True)

    def test_completed_pilot_cannot_publish(self):
        rows = json.loads((ROOT / "plan/seller-demos.json").read_text())
        for row in rows:
            when = dt.datetime.fromisoformat(row["date"]).replace(hour=18, tzinfo=ZONE)
            self.assertRaises(ValueError, reserve, rows, self.root, HANDLE, when, True)

    def test_holds(self):
        for who, when in [("different", self.now), (HANDLE, self.now.replace(hour=16, minute=59)),
                          (HANDLE, self.now.replace(hour=23)), (HANDLE, self.now + dt.timedelta(days=20))]:
            self.assertRaises(ValueError, reserve, self.rows, self.root, who, when)
        for key in ("caption", "sha256", "handle", "status"):
            rows = json.loads(json.dumps(self.rows))
            rows[0][key] = "changed"
            self.assertRaises(ValueError, reserve, rows, self.root, HANDLE, self.now)
        self.assertRaises(ValueError, reserve, self.rows * 2, self.root, HANDLE, self.now)


if __name__ == "__main__":
    unittest.main()
