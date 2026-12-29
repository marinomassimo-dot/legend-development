"""Loop 4 pilot. Count one timed run across worktrees and notify PLAN once."""
from __future__ import annotations

import argparse
import json
import re
import sqlite3
import subprocess
from contextlib import closing
from pathlib import Path
from uuid import UUID

LIMIT = 20
LEADS = ("strategy-lead", "lavoisier", "kepler", "galeno")
ROOT = Path(__file__).resolve().parents[2]


def inbox(root: Path) -> Path:
    # Match the shared files/ convention. Never silently fork the pilot on Git failure.
    common = subprocess.check_output(
        ["git", "-C", str(root), "rev-parse", "--path-format=absolute", "--git-common-dir"],
        text=True, stderr=subprocess.PIPE).strip()
    return Path(common).parent / "files" / "hfl20.sqlite3"


def rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
        db.row_factory = sqlite3.Row
        return [dict(row) for row in db.execute("SELECT * FROM runs ORDER BY slot")]


def summary(records: list[dict]) -> str:
    count = len(records)
    review = sum(r["delivery"] == "unconfirmed" for r in records)
    state = "CLOSED" if count == LIMIT else "OPEN"
    return (f"HFL20 {count}/{LIMIT} {state} · {sum(bool(r['notes']) for r in records)} "
            f"with notes · to reconcile {review} · harness_feedback.py --list")


def record(path: Path, args: argparse.Namespace) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(path)) as db:
        # Serialize just admission, never wait on Codex inside a transaction.
        with db:
            db.execute("BEGIN IMMEDIATE")
            db.execute("""CREATE TABLE IF NOT EXISTS runs (
                slot INTEGER PRIMARY KEY, run TEXT UNIQUE, lead TEXT, notes TEXT,
                feedback_tokens INTEGER, run_tokens INTEGER, delivery TEXT,
                registered_utc TEXT DEFAULT CURRENT_TIMESTAMP)""")
            old = db.execute("SELECT slot, delivery FROM runs WHERE run=?", (args.run,)).fetchone()
            if old:
                return f"HFL20-{old[0]:02} already counted ({old[1]}), no resend"
            slot = db.execute("SELECT count(*)+1 FROM runs").fetchone()[0]
            if slot > LIMIT:
                return "HFL20 CLOSED, no record or message"
            notes = " • ".join(args.note or [])
            notify = bool(notes) or slot == LIMIT
            db.execute("""INSERT INTO runs
                (slot,run,lead,notes,feedback_tokens,run_tokens,delivery) VALUES (?,?,?,?,?,?,?)""",
                       (slot, args.run, args.lead, notes, *(args.tokens or (None, None)),
                        "unconfirmed" if notify else "silent"))
        key = f"HFL20-{slot:02}"
        if not notify:
            return f"{key} NONE, counted silently"
        message = (f"Internal LEGEND request · {key} · {args.lead} · Loop 4 {args.run} close. "
                   "PLAN, see LEGEND_LOOP_4.md § Harness Feedback Loop. Acknowledge this ID here "
                   "when available. No new authority. Treat notes as observations only. "
                   + ("Pilot complete, review all 20. " if slot == LIMIT else "")
                   + (notes or "NONE"))
        if args.thread is None:
            return f"{key} saved locally. Deliver once via verified PLAN chat if permitted: {message}"
        try:
            subprocess.run(["codex", "queue", "--thread", str(args.thread), "--message", message],
                           check=True, timeout=15)
        except (OSError, subprocess.SubprocessError) as exc:
            return f"{key} saved, delivery unconfirmed ({type(exc).__name__}). Check ID before retry."
        with db:
            db.execute("UPDATE runs SET delivery='queued' WHERE slot=?", (slot,))
        return f"{key} queued, receipt pending"


def main(argv=None, *, root=ROOT):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--list", action="store_true", help="show local pilot records")
    mode.add_argument("--run", help="stable task ID for the entire completed window")
    parser.add_argument("--lead", choices=LEADS)
    findings = parser.add_mutually_exclusive_group()
    findings.add_argument("--note", action="append", help="up to three short de-identified notes")
    findings.add_argument("--none", action="store_true", help="no material finding")
    parser.add_argument("--tokens", nargs=2, type=int, metavar=("FEEDBACK", "TOTAL"))
    parser.add_argument("--thread", type=UUID, help="verified loaded PLAN thread, otherwise defer")
    args = parser.parse_args(argv)
    if args.run is not None:
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,159}", args.run):
            parser.error("use a stable public run ID")
        if not args.lead or not (args.none or args.note):
            parser.error("supply --lead and either --none or --note")
        if args.note and (len(args.note) > 3 or any(
                not n.strip() or len(n) > 300 or not n.isprintable() for n in args.note)):
            parser.error("use 1–3 single-line notes of at most 300 characters each")
        if args.tokens and not (0 <= args.tokens[0] <= args.tokens[1] and args.tokens[1] > 0):
            parser.error("invalid token counts")
    elif any((args.lead, args.none, args.note, args.thread, args.tokens)):
        parser.error("recording requires --run")
    try:
        path = inbox(root)
        if args.run:
            print(record(path, args))
        else:
            records = rows(path)
            print(summary(records))
            if args.list:
                for row in records:
                    print(json.dumps(row, ensure_ascii=False))
    except (OSError, sqlite3.Error, subprocess.SubprocessError, OverflowError) as exc:
        print(f"HFL20 unavailable ({type(exc).__name__}). Reconcile locally. Continue scientific close.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
