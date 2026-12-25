#!/usr/bin/env python3
"""Build the finished reel from a reel folder.

  python compose.py --reel path/to/reel --out path/to/day-folder [--keep]

Needs build/voice.json (run voice.py first) and a plan that passes plan_check.py.
Writes into --out:
  <id>.mp4            1080x1920, 30 fps, H.264 + AAC, voice at -16 LUFS
  <id>-cover.png      the designed cover; frame 0 of the video is this picture
  <id>-sheet-N.jpg    contact sheets: every spoken line beside its frames
  <id>-strip.jpg      two frames a second, for spotting glitches
  <id>.report.json    timings, loudness, md5, voice id, checks
  upload/<id>.mp4     a copy under 9 MB
A placeholder voice stamps DRAFT on every frame and the report says not to post it.
"""
import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageStat

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import FPS, W, H, SCRIPTS, duration, ffmpeg, node_script, read_json, run, write_json, die  # noqa: E402
from cover import build_cover, check as check_cover  # noqa: E402
from reel import Reel  # noqa: E402

LEAD = 0.08          # cut this long before the line's first word
SEAM_Y = 864         # where footage starts in the split layout
CAPTION_Y = 1270     # top of the 300 px caption band in the full layout
ENC = ["-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", "-r", str(FPS)]


def resolve_cues(cues, words, shot_start):
    """Cues are seconds after the shot starts, or words to wait for in the voice."""
    out, k = [], 0
    for c in cues or []:
        if isinstance(c, (int, float)):
            out.append(float(c))
            continue
        want = re.sub(r"[^a-z0-9$%]", "", str(c).lower())
        hit = None
        for j in range(k, len(words)):
            if re.sub(r"[^a-z0-9$%]", "", words[j]["w"].lower()) == want:
                hit, k = words[j]["start"] - shot_start, j + 1
                break
        if hit is None:
            die(f"cue word {c!r} is not spoken in this shot's lines (after the previous cue)")
        out.append(max(0.0, round(hit - 0.06, 3)))
    return out


def loudness(path):
    p = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"], check=False)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", p.stderr)
    tp = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", p.stderr)
    return (float(m[-1]) if m else None, float(tp[-1]) if tp else None)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reel", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--keep", action="store_true", help="keep the per-shot segments in build/")
    a = ap.parse_args()

    r = Reel(a.reel)
    out = Path(a.out).resolve()
    (out / "upload").mkdir(parents=True, exist_ok=True)
    b = r.build
    if not (b / "voice.json").is_file():
        die("build/voice.json is missing: run voice.py first")
    v = read_json(b / "voice.json")
    if [l["text"] for l in v["lines"]] != r.script:
        die("script.txt changed after the voice was made: run voice.py again")
    if run([sys.executable, SCRIPTS / "plan_check.py", "--reel", r.dir], check=False, quiet=False).returncode != 0:
        die("the plan has errors; fix them before composing")

    draft = "DRAFT: placeholder voice, do not post" if v["placeholder"] else None
    lines = {l["i"]: l for l in v["lines"]}
    total = v["duration"] + float(r.cfg.get("tail", 0.8))
    n_total = int(round(total * FPS))

    # cover first
    cover_png = out / f"{r.id}-cover.png"
    cover_spec, cover_report = build_cover(r, cover_png)
    problems = check_cover(r, cover_png, cover_report)
    if problems:
        die("cover: " + "; ".join(problems))

    # timeline: each shot runs from just before its first line to just before the next shot's
    starts = [0.0] + [max(0.0, lines[s["lines"][0]]["start"] - LEAD) for s in r.shots[1:]]
    frames = [int(round(t * FPS)) for t in starts] + [n_total]
    segs, timeline, skip_caps, cap_moves = [], [], [], []

    for k, s in enumerate(r.shots):
        f0, f1 = frames[k], frames[k + 1]
        if f1 <= f0:
            die(f"shot {k + 1} has no time on screen")
        dur = (f1 - f0) / FPS
        seg = b / f"seg_{k + 1:02d}.mp4"
        words = [w for i in s["lines"] for w in lines[i]["words"]]
        t = s["type"]
        captions = s.get("captions", True) and t != "cover"
        if not captions:
            skip_caps += s["lines"]
        base = {"brand": r.brand, "duration": dur, "base": r.dir.as_uri() + "/", "captions": captions}
        if t == "cover":
            spec = {**cover_spec, **base, "motion": True}
            write_json(b / f"seg_{k + 1:02d}.json", spec)
            node_script("cards.js", ["--spec", b / f"seg_{k + 1:02d}.json", "--out", seg])
        elif t == "card":
            spec = {**base, "template": s["template"], "data": s.get("data", {}), "cues": resolve_cues(s.get("cues"), words, starts[k])}
            write_json(b / f"seg_{k + 1:02d}.json", spec)
            node_script("cards.js", ["--spec", b / f"seg_{k + 1:02d}.json", "--out", seg])
        elif t == "clip":
            src = r.dir / s["src"]
            st = float(s.get("start", 0))
            have = duration(src) - st
            if have < dur - 0.05:
                print(f"WARN  shot {k + 1}: clip is {dur - have:.1f}s short; its last frame is held")
            split = s.get("box") == "bottom"
            bw, bh = (W, H - SEAM_Y) if split else (W, H)
            crop = s.get("crop")  # [x, y, w, h] as fractions of the source frame, to drop burned-in text or empty space
            pre = f"crop=iw*{crop[2]}:ih*{crop[3]}:iw*{crop[0]}:ih*{crop[1]}," if crop else ""
            chain = f"[0:v]trim=start={st},setpts=PTS-STARTPTS,fps={FPS},{pre}scale={bw}:{bh}:force_original_aspect_ratio=increase,crop={bw}:{bh}:(iw-ow)/2:{'0' if split else '(ih-oh)/2'},tpad=stop_mode=clone:stop_duration=30[v0]"
            inputs = ["-i", src]
            if split:
                chain += f";color=c={r.brand.get('colors', {}).get('bg', '#090c11')}:s={W}x{H}:r={FPS}[bg];[bg][v0]overlay=0:{SEAM_Y}[v1]"
                last = "v1"
                cap_moves.append((starts[k], starts[k] + dur))
            else:
                last = "v0"
            for n, box in enumerate(s.get("blur") or []):  # [x, y, w, h] fractions of the shot frame: blur burned-in subtitles we can't crop away
                X, Y = int(bw * box[0]), int(bh * box[1])
                BW, BH = int(bw * box[2]) // 2 * 2, int(bh * box[3]) // 2 * 2
                chain += f";[{last}]split[b{n}a][b{n}b];[b{n}b]crop={BW}:{BH}:{X}:{Y},boxblur=28:3[b{n}c];[b{n}a][b{n}c]overlay={X}:{Y}[b{n}]"
                last = f"b{n}"
            if s.get("overlay"):
                ov = b / f"seg_{k + 1:02d}_over.mov"
                spec = {**base, "template": s["overlay"].get("template", "panel"), "data": s["overlay"].get("data", {}),
                        "cues": resolve_cues(s["overlay"].get("cues"), words, starts[k])}
                write_json(b / f"seg_{k + 1:02d}_over.json", spec)
                node_script("cards.js", ["--spec", b / f"seg_{k + 1:02d}_over.json", "--out", ov, "--alpha"])
                inputs += ["-i", ov]
                chain += f";[{last}][1:v]overlay=0:0[v2]"
                last = "v2"
            if s.get("credit"):  # someone else's footage: their handle on screen the whole time it plays
                from common import FONTS
                tf = b / f"seg_{k + 1:02d}_credit.txt"
                tf.write_text(s["credit"], encoding="utf-8")
                font = (FONTS / "Inter-Bold.otf").as_posix().replace(":", "\\:")
                chain += (f";[{last}]drawtext=fontfile='{font}':textfile='{tf.as_posix()}':fontsize=38:fontcolor=white:"
                          f"box=1:boxcolor=0x090c11@0.72:boxborderw=16:x=60:y={int(s.get('credit_y', 250))}[vc]")
                last = "vc"
            ffmpeg([*inputs, "-filter_complex", chain, "-map", f"[{last}]", "-an", "-frames:v", str(f1 - f0), *ENC, seg])
        segs.append(seg)
        timeline.append({"shot": k + 1, "lines": s["lines"], "type": t, "start": round(f0 / FPS, 3), "end": round(f1 / FPS, 3)})

    # join the shots
    (b / "concat.txt").write_text("".join(f"file '{p.as_posix()}'\n" for p in segs), encoding="utf-8")
    raw = b / "video_raw.mp4"
    ffmpeg(["-f", "concat", "-safe", "0", "-i", b / "concat.txt", "-c", "copy", raw])

    # one-word captions
    caps = b / "captions.mov"
    accent = r.brand.get("colors", {}).get("accent", "#a8d8ff")
    run([sys.executable, SCRIPTS / "captions.py", "--voice", b / "voice.json", "--out", caps, "--total", f"{total:.3f}",
         "--accent", accent, "--skip-lines", ",".join(map(str, skip_caps))], quiet=False)
    y = str(CAPTION_Y)
    for s0, s1 in cap_moves:  # captions sit on the seam while a split shot is up
        y = f"if(between(t,{s0:.3f},{s1:.3f}),{SEAM_Y - 150},{y})"
    vchain = f"[0:v][1:v]overlay=x=0:y='{y}':eval=frame[v]"
    if draft:
        from common import FONTS
        font = (FONTS / "Inter-ExtraBold.otf").as_posix().replace(":", "\\:")
        vchain = vchain.replace("[v]", "[c]") + f";[c]drawtext=fontfile='{font}':text='{draft.replace(':', chr(92) + ':')}':fontsize=34:fontcolor=black:box=1:boxcolor=0xffd84a:boxborderw=12:x=(w-tw)/2:y=200[v]"

    # sound: voice, optional music under it, then two-pass loudness to -16 LUFS
    voice = b / v["audio"]
    ains, achain = ["-i", voice], "[2:a]aresample=48000,apad[vo]"
    music = r.cfg.get("music")
    if music:
        ains += ["-stream_loop", "-1", "-i", r.dir / music]
        achain += f";[3:a]aresample=48000,volume={r.cfg.get('music_db', -22)}dB[mu];[vo][mu]amix=inputs=2:duration=first:normalize=0[mix]"
        amap = "mix"
    else:
        amap = "vo"
    mixed = b / "mix.wav"
    ffmpeg([*["-i", raw, "-i", caps], *ains, "-filter_complex", achain, "-map", f"[{amap}]", "-t", f"{total:.3f}", "-ac", "2", mixed])
    if v["placeholder"]:
        final_audio = mixed  # leave the tick track quiet
    else:
        p = run(["ffmpeg", "-hide_banner", "-nostats", "-i", mixed, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], check=False)
        m = json.loads(p.stderr[p.stderr.rindex("{"):p.stderr.rindex("}") + 1])
        final_audio = b / "mix_norm.wav"
        ffmpeg(["-i", mixed, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={input_i}:measured_TP={input_tp}:measured_LRA={input_lra}:"
                "measured_thresh={input_thresh}:offset={target_offset}:linear=true,aresample=48000".format(**m), "-ac", "2", final_audio])

    final = out / f"{r.id}.mp4"
    ffmpeg(["-i", raw, "-i", caps, "-i", final_audio, "-filter_complex", vchain, "-map", "[v]", "-map", "2:a",
            "-frames:v", str(n_total), "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS),
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", final])

    # frame 0 must be the cover
    f0png = b / "frame0.png"
    ffmpeg(["-i", final, "-frames:v", "1", f0png])
    diff = ImageStat.Stat(ImageChops.difference(Image.open(f0png).convert("RGB"), Image.open(cover_png).convert("RGB"))).mean
    frame0_ok = (sum(diff) / 3 < (14 if draft else 6)) and r.shots[0]["type"] == "cover"

    # upload copy under 9 MB
    up = out / "upload" / final.name
    size = final.stat().st_size
    if size <= 9 * 1024 * 1024:
        shutil.copyfile(final, up)
    else:
        kbps = int(9 * 1024 * 8 * 0.94 / total) - 128
        ffmpeg(["-i", final, "-c:v", "libx264", "-preset", "slow", "-b:v", f"{kbps}k", "-maxrate", f"{int(kbps * 1.3)}k", "-bufsize", f"{kbps * 2}k",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", up])

    lufs, peak = loudness(final)
    md5 = hashlib.md5(final.read_bytes()).hexdigest()
    words = sum(len(l["words"]) for l in v["lines"])
    report = {
        "id": r.id, "account": r.cfg.get("account"), "lane": r.cfg.get("lane"), "ask": r.cfg.get("ask"),
        "file": final.name, "md5": md5, "upload_md5": hashlib.md5(up.read_bytes()).hexdigest(), "cover": cover_png.name,
        "seconds": round(duration(final), 2), "size_mb": round(size / 1048576, 2), "upload_mb": round(up.stat().st_size / 1048576, 2),
        "voice": v["voice"], "placeholder_voice": v["placeholder"], "ok_to_post": not v["placeholder"] and frame0_ok,
        "loudness_lufs": lufs, "true_peak_db": peak, "words_per_second": round(words / v["duration"], 2),
        "frame0_is_cover": frame0_ok, "music": music, "timeline": timeline,
    }
    write_json(out / f"{r.id}.report.json", report)
    run([sys.executable, SCRIPTS / "contact_sheet.py", "--video", final, "--reel", r.dir, "--out", out / r.id], quiet=False)
    if not a.keep:
        for p in list(b.glob("seg_*.mp4")) + list(b.glob("seg_*.mov")) + [raw, caps]:
            p.unlink(missing_ok=True)

    print(f"\n{final.name}: {report['seconds']}s, {report['size_mb']} MB (upload copy {report['upload_mb']} MB), md5 {md5}")
    print(f"loudness {lufs} LUFS, peak {peak} dB, {report['words_per_second']} words/s, frame 0 is cover: {frame0_ok}")
    if not frame0_ok:
        print("ERROR frame 0 is not the cover. Make shot 1 {\"type\": \"cover\"}.")
    if draft:
        print("DRAFT ONLY: placeholder voice. Make the real voice with voice.py before this can post.")
    print("Now read every sheet, line against frame, before it goes in the queue.")
    sys.exit(0 if frame0_ok else 1)


if __name__ == "__main__":
    main()
