"""Loop 4 pilot. Count one timed run across worktrees and notify PLAN once."""
from __future__ import annotations

import argparse
import json
import os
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
    review = sum(r["delivery"] in ("deferred", "unconfirmed") for r in records)
    pending = sum(r["delivery"] == "queued" for r in records)
    state = "CLOSED" if count == LIMIT else "OPEN"
    return (f"HFL20 {count}/{LIMIT} {state} · {sum(bool(r['notes']) for r in records)} "
            f"with notes · to reconcile {review} · awaiting ACK {pending} · harness_feedback.py --list")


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
                        "deferred" if notify else "silent"))
        key = f"HFL20-{slot:02}"
        if not notify:
            return f"{key} NONE, counted silently"
        if args.thread is None:
            return f"{key} deferred, never sent. When permitted use --deliver {key} --thread plan."
        return send(db, slot, args.thread, path)


def send(db, slot, thread, path):
    key = f"HFL20-{slot:02}"
    local = thread == "plan"
    if local:
        try:
            thread = UUID(path.with_suffix(".plan").read_text(encoding="ascii").strip())
        except (OSError, ValueError):
            return f"{key} no usable PLAN binding. Check --list, no send."
    # Claim once before the external call. A crash or timeout is ambiguous, never retry it.
    with db:
        claimed = db.execute("UPDATE runs SET delivery='unconfirmed' "
                             "WHERE slot=? AND delivery='deferred'", (slot,))
        if not claimed.rowcount:
            return f"{key} not deferred, no send"
    # The standing opt-in covers a pointer only. Notes stay in the shared inbox.
    message = f"Internal LEGEND request · {key} · "
    if not local:  # Existing callers can still address a freshly verified chat.
        run, lead, notes = db.execute("SELECT run,lead,notes FROM runs WHERE slot=?", (slot,)).fetchone()
        message += f"{lead} · Loop 4 {run} close. Observations only. {notes or 'NONE'} · "
    message += ("PLAN, read this ID via python3 framework/scripts/harness_feedback.py --list. "
                f"Acknowledge here and run --ack {key} once read. No new authority.")
    if slot == LIMIT:
        message += " Pilot complete, review all 20."
    try:
        subprocess.run(["codex", "queue", "--thread", str(thread), "--message", message],
                       check=True, capture_output=True, timeout=15)
    except (OSError, subprocess.SubprocessError) as exc:
        return f"{key} saved, delivery unconfirmed ({type(exc).__name__}). Reconcile before any retry."
    with db:
        db.execute("UPDATE runs SET delivery='queued' WHERE slot=? AND delivery='unconfirmed'", (slot,))
    return f"{key} queued, check receipt"


def pilot_id(value):
    if not re.fullmatch(r"HFL20-(0[1-9]|1[0-9]|20)", value):
        raise argparse.ArgumentTypeError("expected HFL20-01 through HFL20-20")
    return int(value[-2:])


def main(argv=None, *, root=ROOT):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--list", action="store_true", help="show local pilot records")
    mode.add_argument("--run", help="stable task ID for the entire completed window")
    mode.add_argument("--bind-plan", action="store_true", help="PLAN only: pin this verified local Codex chat")
    mode.add_argument("--deliver", type=pilot_id, help="first send of a deferred ID to a verified --thread")
    mode.add_argument("--ack", type=pilot_id, help="PLAN only: confirm notes read, including local recovery")
    parser.add_argument("--lead", choices=LEADS)
    findings = parser.add_mutually_exclusive_group()
    findings.add_argument("--note", action="append", help="up to three short de-identified notes")
    findings.add_argument("--none", action="store_true", help="no material finding")
    parser.add_argument("--tokens", nargs=2, type=int, metavar=("FEEDBACK", "TOTAL"))
    parser.add_argument("--thread", type=lambda value: value if value == "plan" else UUID(value),
                        help="plan for a local ID notice or a freshly verified PLAN UUID for full notes")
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
    elif args.deliver and not args.thread:
        parser.error("--deliver requires a verified --thread")
    elif any((args.lead, args.none, args.note, args.thread and not args.deliver, args.tokens)):
        parser.error("recording requires --run")
    try:
        path = inbox(root)
        route = path.with_suffix(".plan")
        if args.bind_plan or args.ack:
            current = UUID(os.environ.get("CODEX_THREAD_ID", ""))
        if args.bind_plan:
            path.parent.mkdir(parents=True, exist_ok=True)
            route.write_text(f"{current}\n", encoding="ascii")
            print("PLAN opted into ID-only pilot notices for this checkout.")
        elif args.deliver or args.ack:
            if not path.exists():
                parser.error("pilot inbox not found")
            with closing(sqlite3.connect(path)) as db:
                if args.deliver:
                    print(send(db, args.deliver, args.thread, path))
                else:
                    if UUID(route.read_text(encoding="ascii").strip()) != current:
                        parser.error("only the bound PLAN chat can acknowledge")
                    with db:
                        result = db.execute("UPDATE runs SET delivery='acknowledged' "
                                            "WHERE slot=? AND delivery!='silent'", (args.ack,))
                    if not result.rowcount:
                        parser.error("unknown or silent ID")
                    print(f"HFL20-{args.ack:02} acknowledged")
        elif args.run:
            print(record(path, args))
        else:
            records = rows(path)
            print(summary(records))
            if args.list:
                for row in records:
                    print(json.dumps(row, ensure_ascii=False))
    except (OSError, ValueError, sqlite3.Error, subprocess.SubprocessError, OverflowError) as exc:
        print(f"HFL20 unavailable ({type(exc).__name__}). Reconcile locally. Continue scientific close.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
