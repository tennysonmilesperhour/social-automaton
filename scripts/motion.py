"""One daily Geck Inspect reel. Run from the private social-automaton checkout on macOS or Linux.
Build and review are separate. Never publishes, never retries a claimed or scheduled slot.
"""
import argparse, datetime as dt, hashlib, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
from zoneinfo import ZoneInfo
from motion_score import score

ROOT = Path(__file__).resolve().parents[1]
TZ=ZoneInfo('America/Denver')
def require(b, msg):
    if not b:
        raise SystemExit(msg)
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write_json(path, data):
    tmp=path.with_suffix(path.suffix+'.part')
    tmp.write_text(json.dumps(data, indent=2,ensure_ascii=False)+'\n')
    tmp.replace(path)
def run(*args):
    subprocess.run(list(map(str,args)),cwd=ROOT,check=True)
def config(day):
    catalog=json.loads((ROOT/'plan/motion.json').read_text())
    entries=catalog['posts']
    photos=[]
    for row in entries:
        seq=row.get('scene_photos', [row['photo']])
        require(isinstance(seq,list) and len(seq)==(4 if row.get('format')=='showcase' else 1), 'Wrong number of photos')
        require(seq[0]==row['photo'] and all(isinstance(n,int) and str(n) in catalog['hashes'] for n in seq), 'Unknown or mismatched photo')
        photos.extend(seq)
    require(len({r['id'] for r in entries})==len(entries)==len({r['day'] for r in entries}) and len(set(photos))==len(photos), 'Duplicate day, ID or photo')
    matches=[r for r in entries if r['day']==day]
    require(len(matches)==1,'No approved brief for '+day+'. Add one unique entry to plan/motion.json first.')
    item=matches[0]
    import re
    require(re.fullmatch(r'gi-[a-z0-9-]+',item['id']),'Invalid ID')
    require(len(item['scenes'])==4 and all(len(row)==6 and all(isinstance(s,str) and s.strip() for s in row) for row in item['scenes']),'Need four six-field scenes')
    require(len(item['focus'])==2 and all(0<=x<=1 for x in item['focus']),'Focal point must be inside photo')
    require(all(s not in json.dumps(item).lower() for s in ['snake','python','boa constrictor','for sale','dm to buy','placeholder']),'Ineligible content')
    require(item['caption'] and item['facts'],'Add facts and caption')
    return item,catalog['hashes'][str(item['photo'])]
def guard(day, root=ROOT):
    for row in json.loads((root/'plan/seller-demos.json').read_text()):
        require(row['date']!=day or row['status'] not in ('scheduled','published','posted'),'Reserved by a seller demo')
    for path in [root/'data/reel-days'/f'{day}.json',root/'_daily'/day/'claim.json']:
        require(not path.exists(),'Day already claimed or reserved. Inspect receipts.')
    tab=root/'data/posts.jsonl'
    if tab.exists():
        for line in tab.read_text().splitlines():
            if line.strip():
                row=json.loads(line)
                if row.get('account')=='geck-inspect' and row.get('date')==day:
                    require(row.get('status')=='built','Posting already attempted or held')
def build(day,item,photo_hash):
    dest=ROOT/'_daily'/day
    name=item['id']
    require(not dest.exists(),'Keep existing day intact. Review the existing build.')
    photo=ROOT/'motion'/f"{item['photo']}.webp"
    require(photo.is_file() and sha(photo)==photo_hash,'Supply the authorized, hash-matched owner photo')
    if item.get('format')=='showcase':
        catalog=json.loads((ROOT/'plan/motion.json').read_text())
        for photo_id in item['scene_photos']:
            path=ROOT/'motion'/f'{photo_id}.webp'
            require(path.is_file() and sha(path)==catalog['hashes'][str(photo_id)], 'Supply all hash-matched owner photos')
    source=ROOT/'scripts/Motion.swift'
    binary=ROOT/'motion-render'
    if sys.platform == 'darwin' and item.get('format')!='showcase':
        if not binary.exists() or binary.stat().st_mtime < source.stat().st_mtime:
            run('swiftc','-swift-version','5','-O','-suppress-warnings','-module-cache-path',ROOT/'module-cache',source,'-o',binary)
        renderer=[str(binary)]
    elif sys.platform.startswith('linux') or (sys.platform=='darwin' and item.get('format')=='showcase'):
        try:
            import PIL
        except ImportError:
            raise SystemExit('Install Pillow and fonts-dejavu-core for portable rendering')
        renderer=[sys.executable,str(ROOT/'scripts/motion_portable.py')]
    else:
        raise SystemExit('Motion rendering requires macOS or Linux')
    dest.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        d=Path(tmp)/day
        work=d/'reels'/name
        work.mkdir(parents=True)
        (d/'upload').mkdir()
        write_json(work/'shots.json',item)
        photo_hashes=[sha(ROOT/'motion'/f'{n}.webp') for n in item.get('scene_photos',[item['photo']])]
        (work/'facts.md').write_text(item['facts']+'\nIllustrative owner photo SHA-256 '+', '.join(photo_hashes)+'\n')
        (work/'caption.txt').write_text(item['caption']+'\n')
        (d/'brief.md').write_text('\n'.join(' | '.join(row) for row in item['scenes'])+'\n')
        score(work/'score.wav',item['key'])
        master=d/(name+'.mp4')
        ffmpeg=shutil.which('ffmpeg') or str(ROOT/'motion/tools/node_modules/@ffmpeg-installer/darwin-arm64/ffmpeg')
        require(Path(ffmpeg).is_file(),'Install ffmpeg with libx264 and AAC as documented')
        with subprocess.Popen([*renderer,str(work/'shots.json'),str(photo),'--raw',str(master)],stdout=subprocess.PIPE,cwd=ROOT) as frames:
            try:
                subprocess.run([ffmpeg,'-hide_banner','-loglevel','error','-nostdin','-f','rawvideo','-pixel_format','bgra',
                    '-video_size','1080x1920','-framerate','30','-i','pipe:0','-i',str(work/'score.wav'),
                    '-c:v','libx264','-threads','4','-pix_fmt','yuv420p','-preset','veryfast','-crf','19','-maxrate','4500k',
                    '-bufsize','5200k','-g','30','-movflags','+faststart','-c:a','aac','-b:a','128k',str(master)],
                    stdin=frames.stdout,check=True)
            finally:
                frames.stdout.close()
            require(frames.wait()==0,'Motion renderer failed')
        inspection=subprocess.run([ffmpeg,'-nostdin','-hide_banner','-i',str(master),'-map','0:v:0','-map','0:a:0',
            '-af','volumedetect','-f','null','-'],capture_output=True,text=True,check=True)
        import re
        info=inspection.stderr
        require(all(k in info for k in ('Video: h264','Audio: aac','1080x1920','30 fps','Duration: 00:00:12.')) and re.search(r'frame= *360\b',info),'Incomplete media')
        peak=re.search(r'max_volume: ([-.0-9]+) dB',info)
        require(peak and -28<float(peak.group(1))<0,'Check audio for silence or clipping')
        (work/'media-check.txt').write_text(info)
        require(100000 < master.stat().st_size < 9000000,'Inspect output size')
        shutil.copyfile(master,d/'upload'/master.name)
        cover=d/(name+'-cover.png')
        md5=hashlib.md5(master.read_bytes()).hexdigest()
        report=dict(id=name,day=day,account='geck-inspect',seconds=12,md5=md5,sha256=sha(master),
                    cover_sha256=sha(cover),brief_sha256=sha(work/'shots.json'),voice='none',audio='original instrumental',
                    lane='Gecko showcase' if item.get('format')=='showcase' else 'Use the tool',ask='site',ok_to_post=False)
        write_json(d/(name+'.report.json'),report)
        link='https://geckinspect.com/'+item['route']+('&' if '?' in item['route'] else '?')+'utm_source=instagram&utm_medium=organic_social&utm_campaign='+name
        (d/'queue.md').write_text(f"## 09:07 {name}\n- file: {master.name}\n- md5: {md5}\n- status: built\n- held: awaiting review\n- cover: {cover.name}\n- caption: reels/{name}/caption.txt\n- link: {link}\n")
        guard(day)
        d.rename(dest)
    print('Built for review',dest)
def verify(day,item,d):
    name=item['id']
    rep=d/(name+'.report.json')
    r=json.loads(rep.read_text())
    master=d/(name+'.mp4')
    work=d/'reels'/name
    require(r['day']==day and r['id']==name and r['sha256']==sha(master)==sha(d/'upload'/master.name),'Mismatched file or date')
    require(r['cover_sha256']==sha(d/(name+'-cover.png')) and r['brief_sha256']==sha(work/'shots.json'),'Changed cover or plan')
    require(json.loads((work/'shots.json').read_text())==item and (work/'caption.txt').read_text().strip()==item['caption'].strip(),'Changed brief or caption')
    require(r['voice']=='none' and r['audio']=='original instrumental','Wrong soundtrack')
    return rep,r
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('action',choices=['build','review','check','claim'])
    ap.add_argument('day',type=dt.date.fromisoformat)
    ap.add_argument('--reviewed',action='store_true')
    a=ap.parse_args()
    day=a.day.isoformat()
    guard(day)
    item,photo_hash=config(day)
    if a.action=='build':
        return build(day,item,photo_hash)
    d=ROOT/'_daily'/day
    rep,r=verify(day,item,d)
    q=d/'queue.md'
    if a.action=='review':
        require(a.reviewed,'View the frames, check audio, caption and sources before --reviewed')
        data=q.read_text()
        require(data.count('- held:')==1 and '- held: awaiting review\n' in data,'Review cannot clear other holds')
        r['ok_to_post']=True
        write_json(rep,r)
        q.write_text(data.replace('- held: awaiting review\n',''))
        run(sys.executable,'scripts/posts.py','add','--report',rep,'--date',day,'--time','09:07','--subject',item['id'],'--hook',' '.join(item['scenes'][0][1:3]))
    require(('## 09:07 '+item['id']+'\n') in q.read_text() and ('- file: '+item['id']+'.mp4\n') in q.read_text(),'Unexpected queue item')
    require(r['ok_to_post'] is True and q.read_text().count('## ')==1 and '- held:' not in q.read_text() and '- status: built\n' in q.read_text(),'Queue is not cleared')
    run(sys.executable,'scripts/queue_check.py','--day',day,'--now','09:07')
    if a.action=='claim':
        now=dt.datetime.now(TZ)
        require(now.date()==a.day and dt.time(9,7)<=now.time()<dt.time(22),'Outside today’s posting window')
        with (d/'claim.json').open('x') as f:
            json.dump(dict(day=day,id=item['id'],attempted_at=now.isoformat(),sha256=r['sha256']),f)
        q.write_text(q.read_text().replace('- status: built','- status: claimed\n- held: publishing attempt reserved'))
        print('Local claim made. Confirm the GitHub reservation before any upload.')
if __name__=='__main__':
    main()
