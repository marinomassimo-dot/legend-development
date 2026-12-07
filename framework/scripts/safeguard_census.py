#!/usr/bin/env python3
"""Count response-level safeguard stops in the local session transcripts. Counts only, never content.

WHY: a stop by the model provider's safety classifier is recorded in a transcript as an assistant
row with `stop_reason: refusal` and `stop_details.category`. The withheld text is NOT stored, so a
single stop cannot be diagnosed from its content; it can be diagnosed from its PATTERN. On
2026-12-07 one stop was parked as "held, no resume condition" without anyone counting that the
laboratory had 137 such stops in 55 sessions since 2026-10-20. See
framework/protocols/safeguard_stops.md.

  python3 framework/scripts/safeguard_census.py                    # per day and per category
  python3 framework/scripts/safeguard_census.py --session d1b29e0f # one session: when, how many, what ran just before (tool names only)
  python3 framework/scripts/safeguard_census.py --json

Read-only. Prints no transcript text. Exit 0 always (it measures; it gates nothing).
"""
from __future__ import annotations

import argparse
import collections
import glob
import json
import os
import re
import sys

REFUSAL = re.compile(r'"stop_reason": ?"refusal"')


def events(root: str, session: str | None):
    for f in sorted(glob.glob(os.path.join(root, "*", "*.jsonl"))):
        sid = os.path.basename(f)[:-6]
        if session and not sid.startswith(session):
            continue
        try:
            text = open(f, errors="ignore").read()
        except OSError:
            continue
        if not REFUSAL.search(text):
            continue
        rows = []
        for line in text.split("\n"):
            try:
                rows.append(json.loads(line))
            except ValueError:
                pass
        for i, row in enumerate(rows):
            msg = row.get("message")
            if not isinstance(msg, dict) or msg.get("stop_reason") != "refusal":
                continue
            before = []
            for j in range(max(0, i - 8), i):
                m = rows[j].get("message")
                c = m.get("content") if isinstance(m, dict) else None
                if isinstance(c, list):
                    before += [b.get("name", "") for b in c if b.get("type") == "tool_use"]
            yield {
                "session": sid[:8],
                "day": (row.get("timestamp") or "")[:10],
                "time": (row.get("timestamp") or "")[:19],
                "category": (msg.get("stop_details") or {}).get("category"),
                "tools_before": before[-3:],
            }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=os.path.expanduser("~/.claude/projects"))
    ap.add_argument("--session", help="session id prefix")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    ev = list(events(a.root, a.session))
    summary = {
        "stops": len(ev),
        "sessions": len({e["session"] for e in ev}),
        "by_category": dict(collections.Counter(e["category"] for e in ev)),
        "by_day": dict(sorted(collections.Counter(e["day"] for e in ev).items())),
        "worst_sessions": collections.Counter(e["session"] for e in ev).most_common(5),
    }
    if a.session:
        summary["events"] = ev
    if a.json:
        print(json.dumps(summary, indent=1))
    else:
        print(f"stops {summary['stops']} in {summary['sessions']} sessions; by category {summary['by_category']}")
        for d, n in summary["by_day"].items():
            print(f"  {d}  {n}")
        print("sessions with most stops:", summary["worst_sessions"])
        for e in summary.get("events", []):
            print(" ", e["time"], e["category"], "tools before:", ",".join(e["tools_before"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
