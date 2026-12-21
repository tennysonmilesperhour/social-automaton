import copy
import datetime as dt
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import publisher_gate as gate

class PublisherTest(unittest.TestCase):
    def setUp(self):
        self.cfg=gate.config()
        self.cfg.update(mode="active",active_publisher="shared_api",cutover_verified_at="2026-12-21T12:00:00-07:00",buffer_organization_id="brand-org")
        self.now=dt.datetime(2026,12,21,12,0,tzinfo=gate.TZ)
        self.day="2026-12-24"
        self.manifest={"day":self.day,"id":"gi-four-looks","account":"geck-inspect","ok_to_post":True,"sha256":"a"*64,"md5":"b"*32}
        rows=[]
        for k,v in self.cfg["channels"].items():
            v["service_id"]=k+"-native"
            if k!="youtube": v["channel_id"]=k+"-buffer"
            rows.append(dict(platform=k, **v, connected=True,automatic=True))
        self.obs={"organization_id":"brand-org","channels":rows,"day":self.day,"checked_at":self.now.isoformat(),"native_verified":True,"slots":{k:"open" for k in rows_ids(rows)}}
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        (self.root/"plan").mkdir()
        (self.root/"plan/seller-demos.json").write_text('[{"date":"2026-12-23","status":"scheduled"}]')
        d=self.root/"_daily"/self.day
        d.mkdir(parents=True)
        (d/"queue.md").write_text("## 09:07 gi-four-looks\n- file: gi-four-looks.mp4\n- md5: bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb\n- status: built\n")
        self.p=patch.object(gate.motion,"verify",return_value=(None,self.manifest))
        self.p.start()
        self.addCleanup(self.p.stop)
    def run_claim(self):
        return gate.plan_claim(self.day,self.cfg,self.obs,self.manifest,self.now,self.root)
    def test_valid_future(self):
        c=self.run_claim()
        self.assertEqual(c["due_at"],"2026-12-24T09:07:00-07:00")
        self.assertEqual(len(c["platforms"]),4)
    def test_staging(self):
        self.cfg["mode"]="staging"
        with self.assertRaisesRegex(gate.Hold,"Staging"):self.run_claim()
    def test_wrong_identity(self):
        self.obs["channels"][0]["service_id"]="other-id"
        with self.assertRaisesRegex(gate.Hold,"Unverified"):self.run_claim()
    def test_wrong_workspace(self):
        self.obs["organization_id"]="other-brand"
        with self.assertRaisesRegex(gate.Hold,"Wrong Buffer"):self.run_claim()
    def test_disconnected(self):
        self.obs["channels"][0]["connected"]=False
        with self.assertRaisesRegex(gate.Hold,"not ready"):self.run_claim()
    def test_ambiguous_slot(self):
        self.obs["slots"]["instagram"]="pending"
        with self.assertRaisesRegex(gate.Hold,"uncertain"):self.run_claim()
    def test_stale(self):
        self.obs["checked_at"]=(self.now-dt.timedelta(minutes=11)).isoformat()
        with self.assertRaisesRegex(gate.Hold,"Fresh"):self.run_claim()
    def test_existing_claim(self):
        d=self.root/"data/reel-days"
        d.mkdir(parents=True)
        (d/(self.day+".json")).write_text("{}")
        with self.assertRaisesRegex(SystemExit,"claimed"):self.run_claim()
    def test_reserved_expo(self):
        self.day="2026-12-23"
        with self.assertRaisesRegex(SystemExit,"Reserved"):self.run_claim()
    def test_unreviewed(self):
        self.manifest["ok_to_post"]=False
        with self.assertRaisesRegex(gate.Hold,"Unreviewed"):self.run_claim()
    def test_retired(self):
        self.manifest["id"]="gi-half-a-name"
        with self.assertRaisesRegex(gate.Hold,"retired"):self.run_claim()

def rows_ids(rows):
    return [r["platform"] for r in rows]

if __name__=="__main__":
    unittest.main()
