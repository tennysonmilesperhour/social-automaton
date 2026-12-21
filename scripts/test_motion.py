import json
import tempfile
import unittest
from pathlib import Path
import motion

class MotionTest(unittest.TestCase):
    def test_reserved_seller_days(self):
        for day in ('2026-12-20','2026-12-23'):
            with self.assertRaisesRegex(SystemExit,'Reserved'):
                motion.guard(day)

    def test_claimed_slot(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/'plan').mkdir()
            (root/'plan/seller-demos.json').write_text('[]')
            day='2026-12-21'
            motion.guard(day,root)
            for marker in (root/'data/reel-days'/f'{day}.json',root/'_daily'/day/'claim.json'):
                marker.parent.mkdir(parents=True)
                marker.write_text('{}')
                with self.assertRaisesRegex(SystemExit,'claimed'):
                    motion.guard(day,root)
                marker.unlink()

    def test_briefs(self):
        a,h1=motion.config('2026-12-21')
        b,h2=motion.config('2026-12-22')
        self.assertNotEqual(h1,h2)
        self.assertNotEqual(a['id'],b['id'])

    def test_portable_renderer(self):
        import sys
        if not sys.platform.startswith('linux'):
            self.skipTest('Linux fallback')
        from PIL import Image
        from motion_portable import paint
        item, _ = motion.config('2026-12-24')
        photo = Image.new('RGB', (420, 600), '#56789a')
        for i in (0, 45, 89, 90, 135, 180, 225, 270, 315, 359):
            im = paint(item, photo, i)
            self.assertEqual(im.size, (1080, 1920))
            self.assertEqual(im.mode, 'RGB')
            self.assertGreater(len(im.getcolors(1080*1920)), 10)

    def test_tamper_detection(self):
        with tempfile.TemporaryDirectory() as tmp:
            d=Path(tmp)
            (d/'upload').mkdir()
            name='gi-test'
            work=d/'reels'/name
            work.mkdir(parents=True)
            r={'id':name,'day':'2026-12-21','voice':'none','audio':'original instrumental'}
            item={'id':name,'caption':'Geck Inspect'}
            m=d/(name+'.mp4')
            upload=d/'upload'/m.name
            upload.write_bytes(b'valid')
            cover=d/(name+'-cover.png')
            shots=work/'shots.json'
            for f,k,v in [(m,'sha256','valid'),(cover,'cover_sha256','cover'),(shots,'brief_sha256',json.dumps(item))]:
                f.write_text(v)
                r[k]=motion.sha(f)
            (work/'caption.txt').write_text(item['caption'])
            motion.write_json(d/(name+'.report.json'),r)
            motion.verify(r['day'],item,d)
            for f in (m,cover,shots,upload,work/'caption.txt'):
                original=f.read_bytes()
                f.write_bytes(b'altered')
                with self.assertRaises(SystemExit):
                    motion.verify(r['day'],item,d)
                f.write_bytes(original)
if __name__=='__main__':
    unittest.main()
