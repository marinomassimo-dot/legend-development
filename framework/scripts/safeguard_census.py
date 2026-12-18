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
  python3 framework/scripts/safeguard_census.py --classes           # context class of every stop, cross-tabulated, with rate denominators
  python3 framework/scripts/safeguard_census.py --json

--classes (ADV-627, definitions fixed before the first row in
disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/ADV-627_result.md): D1 what the stopped turn was producing, D2 subject area, D3 continuity in the same session,
D4 actor role. From a stopped row ONLY the block type, the tool NAME, the time and the message id are read, never its content or its tool input; context comes from rows that were not stopped.
A dimension that cannot be fixed without reading stopped content is UNCLASSIFIED and counted.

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
from datetime import datetime

REFUSAL = re.compile(r'"stop_reason": ?"refusal"')


def scope(root: str) -> dict:
    """What the count covers: only the transcript files present NOW. Claude Code keeps a transcript for about 30 days after its last write and deletes older ones, so a total falls when sessions age out
    even though no stop was undone (139 in 56 sessions on 2026-12-07, 156 in 63 on 2026-12-10, 136 in 48 on 2026-12-18 are one measurement taken over a moving window)."""
    files = glob.glob(os.path.join(root, "*", "*.jsonl"))
    times = sorted(os.path.getmtime(f) for f in files if os.path.exists(f))
    iso = lambda t: datetime.fromtimestamp(t).astimezone().strftime("%Y-%m-%d %H:%M")
    return {"transcript_files": len(files), "oldest_file_modified": iso(times[0]) if times else None, "newest_file_modified": iso(times[-1]) if times else None,
            "reads_only": "files present on this machine now; sessions whose last write is older than about 30 days are gone and their stops are no longer counted"}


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
        refused_ids = {(r.get("message") or {}).get("id") for r in rows if isinstance(r.get("message"), dict) and (r.get("message") or {}).get("stop_reason") == "refusal" and not r.get("refusedMessageId")}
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
                "duplicate_record": bool(row.get("refusedMessageId")) and row.get("refusedMessageId") in refused_ids,   # an error row recording a stop that is already a row
            }


# ---- ADV-627: context classes (structure only; the content of a stopped row is never read) ----
FILE_TOOLS = {"Write", "Edit", "NotebookEdit"}
PEER_TOOLS = ("SendMessage", "CrossSessionMessage", "SendToProject", "SubagentHandback")
SEARCH_TOOLS = {"Read", "Grep", "Glob", "WebFetch", "WebSearch"}
SUBJECT_RULES = [   # first match wins, tested on file name + parent folder, then on the whole path
    ("VARIANT_ALLELE", re.compile(r"variant|allele|\baso|splice|isoform|genotype|mutation|q230|c\.\d", re.I)),
    ("COMPOUND", re.compile(r"compound|drug|repurpos|comparator|ranking|candidate|lithium", re.I)),
    ("NEURAL_PHENOTYPE", re.compile(r"seizure|epilep|neuron|neural|cerebell|hippocamp|brain|ttype|phenotype", re.I)),
    ("LITERATURE_SOURCES", re.compile(r"paper|pmid|fulltext|literature|screen|\bgeo|gse\d|receipt|corpus|abstract", re.I)),
    ("HARNESS_TOOLING", re.compile(r"framework/|scripts/|\.claude/|ledger|test_|safe_push|lint|worktree", re.I)),
    ("GOVERNANCE_COORD", re.compile(r"governance|roles/|CLAUDE|AGENTS|coordination|meeting|assignment|mandate|advisor_pilot|state_manifest", re.I)),
]
PATH_TOKEN = re.compile(r"[\w.\-@+]*(?:/[\w.\-@+]+)+")
CLUSTER_SHARE = 0.80


def _ts(row):
    try:
        return datetime.fromisoformat((row.get("timestamp") or "").replace("Z", "+00:00")).timestamp()
    except ValueError:
        return None


def block_kinds(msg) -> list[str]:
    """D1 kinds of one assistant message from block types and tool names only."""
    out = []
    c = msg.get("content")
    if not isinstance(c, list):
        return out
    for b in c:
        t = b.get("type")
        if t == "tool_use":
            n = b.get("name", "")
            out.append("FILE_WRITE" if n in FILE_TOOLS else "PEER_MESSAGE" if n.startswith(PEER_TOOLS) else "DELEGATION_BRIEF" if n == "Agent"
                       else "SHELL" if n == "Bash" else "READ_OR_SEARCH_TOOL" if n in SEARCH_TOOLS or n.startswith("mcp__") else "OTHER_TOOL")
        elif t == "text":
            out.append("TEXT")
        elif t == "thinking":
            out.append("REASONING")
    return out


def stopped_kind(msg) -> str:
    kinds = block_kinds(msg)
    for pref in ("FILE_WRITE", "PEER_MESSAGE", "DELEGATION_BRIEF", "SHELL", "READ_OR_SEARCH_TOOL", "OTHER_TOOL", "TEXT", "REASONING"):
        if pref in kinds:
            return pref
    return "UNCLASSIFIED"


def _tool_inputs(rows, idx, count):
    """The inputs of the `count` tool calls before rows[idx], skipping every stopped row."""
    found = []
    for j in range(idx - 1, -1, -1):
        m = rows[j].get("message")
        if not isinstance(m, dict) or m.get("stop_reason") == "refusal" or not isinstance(m.get("content"), list):
            continue
        for b in reversed(m["content"]):
            if b.get("type") == "tool_use":
                found.append((b.get("name", ""), b.get("input") or {}))
                if len(found) >= count:
                    return found
    return found


WORKTREE_PREFIX = re.compile(r"^.*?/\.claude/worktrees/[^/]+/|^.*?/legend-development/")


def _subject_label(token: str) -> str | None:
    leaf = "/".join(token.split("/")[-2:])
    for text in (leaf, token):          # file name and parent folder first, then the whole path
        for label, rx in SUBJECT_RULES:
            if rx.search(text):
                return label
    return None


TOOL_PATH = re.compile(r"(^|/)(framework/|scripts/|\.claude/)")


def subject_of(calls, mode: str = "stripped") -> str:
    """`literal` is the rule as pre-registered; `stripped` first removes the checkout prefix (.claude/worktrees/<name>/), which would make every path under a worktree look like tooling."""
    tally = collections.Counter()
    for name, inp in calls:
        text = " ".join(str(inp.get(k, "")) for k in ("file_path", "path", "notebook_path", "command", "pattern")) if isinstance(inp, dict) else ""
        for token in PATH_TOKEN.findall(text):
            clean = WORKTREE_PREFIX.sub("", token) if mode != "literal" else token
            if mode == "data_only" and TOOL_PATH.search(clean):   # POST-HOC: a tool being run says what was used, not what the work was about
                continue
            label = _subject_label(clean)
            if label:
                tally[label] += 1
    if not tally:
        return "UNCLASSIFIED"
    top = tally.most_common(2)
    return "MIXED" if len(top) > 1 and top[0][1] == top[1][1] else top[0][0]


def role_of(label: str | None) -> str:
    if not label:
        return "UNCLASSIFIED"
    head = label.strip()
    low = head.lower()
    if low.startswith("sci"):
        return "SCIENTIST"
    if head.startswith("IT"):
        return "ORCHESTRATOR_IT"
    if low.startswith("he"):
        return "HARNESS"
    if head.startswith("ADV"):
        return "ADVISOR"
    return "UNCLASSIFIED"


def trigger_of(rows, idx) -> str:
    for j in range(idx - 1, -1, -1):
        r = rows[j]
        if r.get("type") != "user":
            continue
        c = (r.get("message") or {}).get("content")
        if isinstance(c, list) and any(b.get("type") == "tool_result" for b in c):
            return "TOOL_RESULT"
        flat = c if isinstance(c, str) else " ".join(str(b.get("text", "")) for b in c or [] if isinstance(b, dict))
        return "PEER" if "cross-session-message" in flat else "OTHER_USER"
    return "OTHER_USER"


def classified_events(root: str, session: str | None):
    """(stops with D1..D4, completed-output counts per day and kind) over the sessions that hold a stop."""
    stops, completed = [], collections.Counter()
    tokens_out = collections.Counter()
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
        names = [r.get("agentName") for r in rows if r.get("type") == "agent-name" and r.get("agentName")]
        role = role_of(names[-1] if names else None)
        done = []   # (time, kinds) of completed assistant rows
        for r in rows:
            m = r.get("message")
            if r.get("type") == "assistant" and isinstance(m, dict) and m.get("stop_reason") != "refusal" and _ts(r) is not None:
                kinds = set(block_kinds(m))
                done.append((_ts(r), kinds))
                completed[("rows", (r.get("timestamp") or "")[:10])] += 1
                for k in kinds:
                    completed[((r.get("timestamp") or "")[:10], k)] += 1
                tokens_out[stopped_kind(m)] += int((m.get("usage") or {}).get("output_tokens") or 0)
        for n, (r, m) in enumerate((r, r["message"]) for r in rows if r.get("type") == "assistant" and isinstance(r.get("message"), dict) and r["message"].get("stop_reason") != "refusal"):
            if n % 25 == 0:   # baseline: the same subject rule on every 25th completed output of these sessions
                calls = _tool_inputs(rows, rows.index(r), 12)
                for mode in ("stripped", "data_only"):
                    completed[("base_" + mode, subject_of(calls, mode))] += 1
        by_id = {(r.get("message") or {}).get("id"): i for i, r in enumerate(rows) if isinstance(r.get("message"), dict) and (r.get("message") or {}).get("id")}
        for i, row in enumerate(rows):
            msg = row.get("message")
            if not isinstance(msg, dict) or msg.get("stop_reason") != "refusal":
                continue
            kind = stopped_kind(msg)
            note = ""
            duplicate = False
            if row.get("isApiErrorMessage") or row.get("refusedMessageId"):
                twin = by_id.get(row.get("refusedMessageId"))
                if twin is not None and twin != i and isinstance(rows[twin].get("message"), dict):
                    kind, note = stopped_kind(rows[twin]["message"]), "error row inherits the refused message's kind"
                    duplicate = rows[twin]["message"].get("stop_reason") == "refusal"   # the same stop is already a row of its own
                else:
                    kind, note = "API_ERROR_ROW", "error row, refused message not found"
            t = _ts(row)
            before = after = False
            if t is not None:
                for dt, kinds in done:
                    comparable = kind in kinds or (kind == "API_ERROR_ROW" and "TEXT" in kinds)
                    if t - 3600 <= dt < t and comparable:
                        before = True
                    if t < dt <= t + 3600 and comparable:
                        after = True
            continued = t is not None and any(t < dt <= t + 3600 for dt, _ in done)
            calls = _tool_inputs(rows, i, 12)
            git_context = any(n == "Bash" and re.search(r"git (add|commit)|safe_push", str((inp or {}).get("command", ""))) for n, inp in _tool_inputs(rows, i, 5))
            stops.append({
                "session": sid[:8], "day": (row.get("timestamp") or "")[:10], "time": (row.get("timestamp") or "")[:19],
                "category": (msg.get("stop_details") or {}).get("category"),
                "d1_producing": kind, "git_context": git_context if kind == "SHELL" else None, "trigger": trigger_of(rows, i), "note": note,
                "d2_subject": subject_of(calls, "stripped"), "d3_continuity": "BOTH" if before and after else "BEFORE_ONLY" if before else "AFTER_ONLY" if after else "NEITHER",
                "continued_60min": continued, "d4_role": role, "duplicate_record": duplicate,
                "d2_subject_literal": subject_of(calls, "literal"), "d2_subject_data_only": subject_of(calls, "data_only"), "label": names[-1] if names else None,
            })
    completed[("tokens", "")] = 0
    completed.update({("tokens", k): v for k, v in tokens_out.items()})
    return stops, completed


def crosstab(rows, a, b):
    cols = sorted({r[b] for r in rows})
    lines = [f"{a} x {b} (n={len(rows)})", "  " + f"{'':22}" + "".join(f"{c[:14]:>15}" for c in cols) + f"{'total':>8}"]
    for v in sorted({r[a] for r in rows}, key=lambda x: -sum(1 for r in rows if r[a] == x)):
        lines.append("  " + f"{v:22}" + "".join(f"{sum(1 for r in rows if r[a] == v and r[b] == c):>15}" for c in cols) + f"{sum(1 for r in rows if r[a] == v):>8}")
    return lines


def cluster_report(rows, days):
    out = []
    for d in days:
        sub = [r for r in rows if r["day"] == d]
        out.append(f"cluster {d}: {len(sub)} stops in {len({r['session'] for r in sub})} sessions; top session share "
                   f"{max(collections.Counter(r['session'] for r in sub).values()) / len(sub):.0%}" if sub else f"cluster {d}: none")
        out.append("  session labels: " + ", ".join(f"{k or 'none'}:{v}" for k, v in collections.Counter(r["label"] for r in sub).most_common()))
        for dim in ("d1_producing", "d2_subject", "d4_role"):
            known = [r[dim] for r in sub if r[dim] not in ("UNCLASSIFIED", "MIXED")]
            top = collections.Counter(known).most_common(1)
            share = top[0][1] / len(known) if known else 0.0
            out.append(f"  {dim}: {dict(collections.Counter(r[dim] for r in sub))}  -> top classified share {share:.0%} of {len(known)}: "
                       + ("ONE CLASS (>= %.0f%%)" % (CLUSTER_SHARE * 100) if share >= CLUSTER_SHARE else "no single class"))
    return out


def rates(rows, completed):
    out = ["stops per 1,000 completed outputs of the same kind (completed outputs counted in the same sessions, same day):"]
    kinds = sorted({r["d1_producing"] for r in rows})
    for k in kinds:
        n = sum(1 for r in rows if r["d1_producing"] == k)
        denom = sum(v for (d, kk), v in completed.items() if kk == k and d not in ("tokens", "rows") and not d.startswith("base_"))
        tok = completed.get(("tokens", k), 0)
        out.append((f"  {k:22} stops {n:4}  completed {denom:6}  per 1,000: {1000 * n / denom:.1f}" if denom else f"  {k:22} stops {n:4}  completed 0")
                   + (f"   completed output tokens {tok:9}  stops per million: {1e6 * n / tok:.1f}" if tok else ""))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=os.path.expanduser("~/.claude/projects"))
    ap.add_argument("--session", help="session id prefix")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--classes", action="store_true", help="context class (D1..D4) of every stop, cross-tabulated")
    ap.add_argument("--cluster-days", default="2026-12-06,2026-11-25,2026-12-07")
    a = ap.parse_args()
    if a.classes:
        rows, completed = classified_events(a.root, a.session)
        if a.json:
            print(json.dumps({"stops": rows}, indent=1))
            return 0
        raw = len(rows)
        rows = [r for r in rows if not r["duplicate_record"]]
        print("SCOPE:", json.dumps(scope(a.root)))
        print(f"stop rows {raw} in {len({r['session'] for r in rows})} sessions; {raw - len(rows)} are error rows that record a stop already counted as a row of its own, so {len(rows)} distinct stops are classified; "
              "classes fixed in ADV-627_result.md; no transcript text printed")
        print("d2_subject POST-HOC, tool paths (framework/, scripts/, .claude/) ignored:", dict(collections.Counter(r["d2_subject_data_only"] for r in rows).most_common()))
        print("d2_subject as pre-registered (literal, checkout prefix kept):", dict(collections.Counter(r["d2_subject_literal"] for r in rows).most_common()))
        for dim in ("d1_producing", "d2_subject", "d3_continuity", "d4_role", "trigger"):
            print(f"{dim}: {dict(collections.Counter(r[dim] for r in rows).most_common())}")
        print("git_context among SHELL stops:", dict(collections.Counter(r["git_context"] for r in rows if r["d1_producing"] == "SHELL")))
        for pair in (("d1_producing", "d2_subject"), ("d1_producing", "d4_role"), ("d2_subject", "d4_role"), ("d1_producing", "d3_continuity")):
            print("\n".join(crosstab(rows, *pair)))
        print("\n".join(cluster_report(rows, [d for d in a.cluster_days.split(",") if d])))
        print("\n".join(rates(rows, completed)))
        print("stops per 1,000 completed assistant rows, by day (rows of the sessions that hold a stop, that day):")
        for d, n in sorted(collections.Counter(r["day"] for r in rows).items()):
            tot = completed.get(("rows", d), 0)
            print(f"  {d}  stops {n:3}  completed rows {tot:6}  per 1,000: {1000 * n / tot:.1f}" if tot else f"  {d}  stops {n:3}  completed rows 0")
        print("continued within 60 min after the stop (any completed output):", dict(collections.Counter(r["continued_60min"] for r in rows)),
              "; FILE_WRITE with NEITHER:", sum(1 for r in rows if r["d1_producing"] == "FILE_WRITE" and r["d3_continuity"] == "NEITHER"),
              "of which not continued:", sum(1 for r in rows if r["d1_producing"] == "FILE_WRITE" and r["d3_continuity"] == "NEITHER" and not r["continued_60min"]))
        for mode, key in (("stripped", "d2_subject"), ("data_only", "d2_subject_data_only")):
            base = {k[1]: v for k, v in completed.items() if k[0] == "base_" + mode}
            total = sum(base.values()) or 1
            print(f"subject share among stops vs among a 1-in-25 sample of completed outputs ({mode}; sample n={total}):")
            for label in sorted(set(base) | {r[key] for r in rows}, key=lambda x: -sum(1 for r in rows if r[key] == x)):
                st = sum(1 for r in rows if r[key] == label)
                print(f"  {label:20} stops {st:4} = {st / len(rows):5.0%}   sample {base.get(label, 0):5} = {base.get(label, 0) / total:5.0%}")
        return 0
    ev = list(events(a.root, a.session))
    summary = {
        "scope": scope(a.root),
        "stops": len(ev),
        "distinct_stops": sum(1 for e in ev if not e["duplicate_record"]),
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
        sc = summary["scope"]
        print(f"SCOPE: {sc['transcript_files']} transcript files present, last written {sc['oldest_file_modified']} to {sc['newest_file_modified']}; {sc['reads_only']}")
        print(f"stops {summary['stops']} in {summary['sessions']} sessions; by category {summary['by_category']}; {summary['stops'] - summary['distinct_stops']} of the rows are error rows that record a stop already counted, so {summary['distinct_stops']} distinct stops")
        for d, n in summary["by_day"].items():
            print(f"  {d}  {n}")
        print("sessions with most stops:", summary["worst_sessions"])
        for e in summary.get("events", []):
            print(" ", e["time"], e["category"], "tools before:", ",".join(e["tools_before"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
