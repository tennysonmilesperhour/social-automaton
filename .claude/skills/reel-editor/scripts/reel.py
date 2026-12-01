"""Loads a reel folder (script.txt, visual.txt, shots.json, facts.md) and its brand."""
import re
from pathlib import Path

from common import read_json, read_lines, die

TEXT_KEYS = {"words", "text", "label", "title", "sub", "value", "kicker", "foot", "note", "ask", "address"}
NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")


def find_root(start):
    """Project root: the nearest folder upward that holds a brands/ folder."""
    for folder in [Path(start).resolve(), *Path(start).resolve().parents]:
        if (folder / "brands").is_dir():
            return folder
    return None


class Reel:
    def __init__(self, folder):
        self.dir = Path(folder).resolve()
        if not (self.dir / "shots.json").is_file():
            die(f"{self.dir} has no shots.json")
        self.cfg = read_json(self.dir / "shots.json")
        self.id = self.cfg.get("id") or self.dir.name
        self.script = read_lines(self.dir / "script.txt") if (self.dir / "script.txt").is_file() else []
        vis = read_lines(self.dir / "visual.txt") if (self.dir / "visual.txt").is_file() else []
        self.cover_line = vis[0] if vis and vis[0].lower().startswith("cover:") else None
        self.visual = vis[1:] if self.cover_line else vis
        self.shots = self.cfg.get("shots", [])
        self.build = self.dir / "build"
        self.brand = self._brand()

    def _brand(self):
        b = self.cfg.get("brand")
        if isinstance(b, dict):
            return b
        path = None
        if isinstance(b, str):
            path = (self.dir / b)
        else:
            root = find_root(self.dir)
            if root and self.cfg.get("account"):
                path = root / "brands" / (self.cfg["account"] + ".json")
        if path and path.is_file():
            brand = read_json(path)
            if brand.get("logo") and not re.match(r"^(https?:|file:|/)", brand["logo"]):
                brand["logo"] = (path.parent / brand["logo"]).resolve().as_uri()
            return brand
        return {}

    def lines_of(self, shot):
        return shot.get("lines", [])

    def spoken(self, shot):
        return " ".join(self.script[i - 1] for i in self.lines_of(shot) if 0 < i <= len(self.script))


def texts(obj, key=None):
    """Every on-screen text string inside a card's data."""
    out = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            out += texts(v, k)
    elif isinstance(obj, list):
        for v in obj:
            out += texts(v, key)
    elif isinstance(obj, (str, int, float)) and key in TEXT_KEYS:
        out.append(str(obj))
    return out


def shot_texts(shot):
    out = []
    if shot.get("type") == "card":
        out += texts(shot.get("data", {}))
    if isinstance(shot.get("overlay"), dict):
        out += texts(shot["overlay"].get("data", {}))
    return out


def numbers(s):
    """Numbers in a string as plain digit strings: '$1,200' -> '1200', '50%' -> '50'."""
    return [re.sub(r"\.0+$", "", m.replace(",", "")) for m in NUM.findall(s)]


def plain(s):
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9$% ]+", " ", s.lower().replace("*", "").replace("_", " "))).strip()
