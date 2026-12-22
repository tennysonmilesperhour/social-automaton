#!/usr/bin/env python3
"""Validate and summarize the private Geck Inspect learning records (stdlib only)."""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent / "memory" / "entries"
ID = re.compile(r"^\d{4}-\d{2}-\d{2}--(codex|claude|owner)--[a-z0-9]+(?:-[a-z0-9]+)*$")
REQUIRED = set("id date author kind status topic scope window finding limits next sources".split())
OPTIONAL = set("metrics supersedes responds_to review_by".split())
KINDS = {"observation", "decision", "experiment", "handoff"}
STATUSES = {"verified", "proposed", "open", "blocked", "resolved", "retired", "uncertain"}
# A limited safety screen, not a substitute for manual de-identification.
SENSITIVE = re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|\b(?:sk_live_|sk_test_|sb_secret_|ghp_|github_pat_|xai-)[A-Za-z0-9_-]+|\b(?:MRR|ARR)\b|\$\s*\d|\b\d{3}[-. ]\d{3}[-. ]\d{4}\b", re.I)

def validate(root=ROOT):
    rows, errors = {}, []
    for path in sorted(root.glob("*.json")):
        try:
            row = json.loads(path.read_text(encoding="utf-8"))
            assert isinstance(row, dict), "record must be object"
            assert REQUIRED <= row.keys() <= REQUIRED | OPTIONAL, "missing or unexpected fields"
            ident = row["id"]
            assert isinstance(ident, str) and ID.fullmatch(ident), "bad id"
            assert ident == path.stem and ident not in rows, "duplicate or mismatched ID"
            assert dt.date.fromisoformat(row["date"]).isoformat() == ident[:10], "date mismatch"
            assert row["author"] == ident.split("--")[1], "author mismatch"
            assert row["kind"] in KINDS and row["status"] in STATUSES, "invalid kind/status"
            for field in ("topic", "scope", "window", "finding", "limits", "next"):
                assert isinstance(row[field], str) and row[field].strip(), f"empty {field}"
            for field in ("sources", "supersedes", "responds_to"):
                arr = row.get(field, [])
                assert isinstance(arr, list) and all(isinstance(v, str) and v.strip() for v in arr), f"invalid {field}"
                assert len(set(arr)) == len(arr), f"duplicate {field}"
            assert row["sources"], "source required"
            if "review_by" in row:
                assert dt.date.fromisoformat(row["review_by"]) >= dt.date.fromisoformat(row["date"]), "review earlier than record"
            assert isinstance(row.get("metrics", []), list), "invalid metrics"
            labels = set()
            for m in row.get("metrics", []):
                assert isinstance(m, dict) and m.keys() == {"label", "count", "denominator"}, "invalid metric fields"
                assert isinstance(m["label"], str) and m["label"].strip() and m["label"] not in labels, "invalid/duplicate metric label"
                labels.add(m["label"])
                for key in ("count", "denominator"):
                    n = m[key]
                    assert n is None or type(n) is int and n >= 0, "metric must be nonnegative integer or null"
                if m["count"] is not None and m["denominator"] is not None:
                    assert m["count"] <= m["denominator"], "count exceeds denominator"
            assert not SENSITIVE.search(json.dumps(row, ensure_ascii=False)), "possible sensitive data: review manually"
            rows[ident] = row
        except (OSError, ValueError, TypeError, AssertionError, KeyError) as exc:
            errors.append(f"{path.name}: {exc}")
    for ident, row in rows.items():
        for key in ("supersedes", "responds_to"):
            for ref in row.get(key, []):
                if ref not in rows or ref == ident or (ref in rows and rows[ref]["date"] > row["date"]):
                    errors.append(f"{ident}: invalid {key} reference {ref}")
    # No circular correction or reply chains, even within a day.
    def visit(ident, active, done):
        if ident in active:
            errors.append(f"{ident}: circular reference")
            return
        if ident in done or ident not in rows:
            return
        active.add(ident)
        row = rows[ident]
        for ref in row.get("supersedes", []) + row.get("responds_to", []):
            visit(ref, active, done)
        active.remove(ident)
        done.add(ident)
    done = set()
    for ident in rows:
        visit(ident, set(), done)
    return rows, errors

def digest(rows, show_all=False, today=None):
    today = today or dt.datetime.now(ZoneInfo("America/Denver")).date()
    hidden = {ref for row in rows.values() for ref in row.get("supersedes", [])}
    answered = {ref for row in rows.values() if row["status"] == "resolved" and row["id"] not in hidden for ref in row.get("responds_to", [])}
    current = [r for r in rows.values() if r["id"] not in hidden]
    open_items = [r for r in current if (r["kind"] in {"handoff", "experiment"} and r["status"] in {"open", "blocked", "proposed", "uncertain"} and r["id"] not in answered)]
    decisions = [r for r in current if r["kind"] == "decision"]
    obs = [r for r in current if r["kind"] == "observation"]
    other = [r for r in current if r not in open_items + decisions + obs]
    def newest(items):
        return sorted(items, key=lambda r: (r["date"], r["id"]), reverse=True)
    groups = [("All entries", newest(list(rows.values())))] if show_all else [
        ("Current decisions", newest(decisions)),
        ("Open experiments and handoffs", newest(open_items)),
        ("Recent observations", newest(obs)[:12]),
        ("Other current entries", newest(other)[:6])]
    lines = [f"# Geck Inspect learning digest — {today}", "No platform or production status is inferred from this digest."]
    for title, items in groups:
        lines.extend(["", "## " + title])
        for r in items:
            overdue = " — REVIEW DUE" if r in open_items and r.get("review_by", "9999-12-31") <= today.isoformat() else ""
            lines.append(f"- **{r['topic']}** [{r['status']}{overdue}] ({r['id']})")
            lines.append(f"  {r['scope']} | {r['window']}. {r['finding']}")
            for m in r.get("metrics", []):
                n, d = m["count"], m["denominator"]
                val = "unavailable" if n is None else str(n)
                if d is not None: val += f"/{d}" + (" (rate undefined)" if d == 0 else "")
                lines.append(f"  - {m['label']}: {val}")
            lines.extend([f"  Limits: {r['limits']}", f"  Next: {r['next']}", "  Sources: " + "; ".join(r["sources"])])
        if not items:
            lines.append("- None recorded.")
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("command", choices=["validate", "digest"])
    p.add_argument("--all", action="store_true", help="include superseded and historical entries")
    args = p.parse_args()
    rows, errors = validate()
    if errors or not rows:
        print("\n".join(errors or ["No shared records found."]), file=sys.stderr)
        return 1
    print(f"Validated {len(rows)} unique entries." if args.command == "validate" else digest(rows, args.all))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
