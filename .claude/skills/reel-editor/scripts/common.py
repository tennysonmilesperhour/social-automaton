"""Shared helpers for the reel-editor scripts. Standard library only."""
import json
import os
import subprocess
import sys
from pathlib import Path

W, H, FPS = 1080, 1920, 30
# YouTube's home crop of a 1080x1920 frame. Covers and hook words stay inside it.
SAFE_TOP, SAFE_BOTTOM = 285, 1635

SCRIPTS = Path(__file__).resolve().parent
SKILL = SCRIPTS.parent
FONTS = SKILL / "fonts"
TEMPLATES = SKILL / "templates"

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")  # Windows consoles
    except Exception:
        pass


def load_env():
    """Put KEY=VALUE pairs from the nearest .env (script folder upward) into os.environ.
    Values already in the environment win. Returns the path used, or None."""
    for folder in [SCRIPTS, *SCRIPTS.parents][:7]:
        env = folder / ".env"
        if env.is_file():
            for raw in env.read_text(encoding="utf-8").splitlines():
                line = raw.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))
            return env
    return None


def run(cmd, quiet=True, check=True):
    """Run a command (list). On failure print the tail of stderr and exit."""
    cmd = [str(c) for c in cmd]
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if check and p.returncode != 0:
        sys.stderr.write("\nCOMMAND FAILED: " + " ".join(cmd[:6]) + " ...\n")
        sys.stderr.write((p.stderr or p.stdout)[-3000:] + "\n")
        sys.exit(1)
    if not quiet:
        sys.stdout.write(p.stdout)
    return p


def ffmpeg(args, **kw):
    return run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args], **kw)


def duration(path):
    p = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path])
    return float(p.stdout.strip())


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, obj):
    Path(path).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def read_lines(path):
    """Non-empty lines of a text file, stripped. Lines starting with # are comments."""
    out = []
    for raw in Path(path).read_text(encoding="utf-8-sig").splitlines():
        s = raw.strip()
        if s and not s.startswith("#"):
            out.append(s)
    return out


def node_script(name, args):
    """Run one of the Node/Playwright helpers that sit beside this file."""
    return run(["node", SCRIPTS / name, *args], quiet=False)


def die(msg):
    sys.stderr.write("ERROR: " + msg + "\n")
    sys.exit(1)
