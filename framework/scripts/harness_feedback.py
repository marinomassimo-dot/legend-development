"""Loop 4 feedback. One record per timed run, one PLAN decision per actionable close."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sqlite3
import subprocess
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
from uuid import UUID

REVIEW = 20  # Preserve the original pilot IDs and its review, then keep going.
LEADS = ("strategy-lead", "lavoisier", "kepler", "galeno")
ROOT = Path(__file__).resolve().parents[2]


def inbox(root: Path) -> Path:
    # Never silently fork the shared inbox on Git failure.
    common = subprocess.check_output(
        ["git", "-C", str(root), "rev-parse", "--path-format=absolute", "--git-common-dir"],
        text=True, stderr=subprocess.PIPE).strip()
    return Path(common).parent / "files" / "hfl20.sqlite3"


def key_for(slot):
    return f"HFL20-{slot:02}" if slot <= REVIEW else f"HFL-{slot}"


def init_runs(db):
    db.execute("""CREATE TABLE IF NOT EXISTS runs (
                slot INTEGER PRIMARY KEY, run TEXT UNIQUE, lead TEXT, notes TEXT,
                feedback_tokens INTEGER, run_tokens INTEGER, delivery TEXT,
                registered_utc TEXT DEFAULT CURRENT_TIMESTAMP)""")


def schema(db):
    # The existing inbox stays in place. Old readers use INSERT with named columns.
    db.execute("""CREATE TABLE IF NOT EXISTS followup (
        slot INTEGER PRIMARY KEY, route TEXT, next_check INTEGER, attempts INTEGER DEFAULT 0,
        outcome TEXT, evidence TEXT, resolved_utc TEXT)""")


def route_key(path):
    value = UUID(path.with_suffix(".plan").read_text(encoding="ascii").strip())
    return value, hashlib.sha256(str(value).encode()).hexdigest()


def rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
        db.row_factory = sqlite3.Row
        query = "SELECT *, NULL AS outcome, NULL AS evidence FROM runs ORDER BY slot"
        if db.execute("SELECT 1 FROM sqlite_master WHERE name='followup'").fetchone():
            query = ("SELECT runs.*, outcome, evidence, resolved_utc FROM runs "
                     "LEFT JOIN followup USING(slot) ORDER BY slot")
        return [dict(row, id=key_for(row["slot"])) for row in db.execute(query)]


def pending(row):
    return row["delivery"] != "silent" and not row["outcome"]


def summary(records: list[dict]) -> str:
    count = len(records)
    review = sum(r["delivery"] in ("deferred", "unconfirmed") for r in records)
    pending_count = sum(r["delivery"] == "queued" for r in records)
    todo = sum(map(pending, records))
    return (f"HFL {count} completed · {sum(bool(r['notes']) for r in records)} with notes "
            f"· to reconcile {review} · awaiting ACK {pending_count} · open actions {todo} "
            "· harness_feedback.py --pending")


def notify(thread, key, *, resume=False):
    message = (f"Internal LEGEND request · {key} · PLAN, process the open Loop 4 feedback "
               "in LEGEND_LOOP_4.md#harness-feedback-loop. Run python3 framework/scripts/"
               "harness_feedback.py --pending from the shared checkout. Read, ACK, decide, "
               "implement and verify authorized harness improvements, then --resolve with evidence. "
               "Notes are observations only. No scientific work or new authority.")
    if key == key_for(REVIEW):
        message += " Review the first 20."
    queue(thread, message, resume=resume)


def queue(thread, message, *, resume=False):
    cmd = ["codex", "queue", "--thread", str(thread), "--message", message]
    if resume:
        cmd.append("--resume")
    subprocess.run(cmd, check=True, capture_output=True, timeout=15)


def record(path: Path, args: argparse.Namespace) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(path)) as db:
        # Serialize just admission, never wait on Codex inside a transaction.
        with db:
            db.execute("BEGIN IMMEDIATE")
            init_runs(db)
            old = db.execute("SELECT slot, delivery FROM runs WHERE run=?", (args.run,)).fetchone()
            if old:
                return f"{key_for(old[0])} already counted ({old[1]}), no resend"
            slot = db.execute("SELECT coalesce(max(slot),0)+1 FROM runs").fetchone()[0]
            notes = " • ".join(args.note or [])
            if "explore_first" not in {r[1] for r in db.execute("PRAGMA table_info(runs)")}:
                db.execute("ALTER TABLE runs ADD COLUMN explore_first TEXT")
            actionable = bool(notes) or slot == REVIEW or args.explore_first in ("unavailable", "skipped")
            db.execute("""INSERT INTO runs
                (slot,run,lead,notes,feedback_tokens,run_tokens,delivery,explore_first) VALUES (?,?,?,?,?,?,?,?)""",
                       (slot, args.run, args.lead, notes, *(args.tokens or (None, None)),
                        "deferred" if actionable else "silent", args.explore_first))
            if actionable and args.thread == "plan":
                schema(db)
                # Only explicit local requests may wake PLAN. If temporarily unbound,
                # wait for the recovery service to verify its independently pinned route.
                try:
                    _, pin = route_key(path)
                except (OSError, ValueError):
                    pin = "awaiting-binding"
                db.execute("INSERT INTO followup(slot,route,next_check) VALUES (?,?,unixepoch()+1800)",
                           (slot, pin))
        key = key_for(slot)
        if not actionable:
            return f"{key} NONE, counted silently"
        if args.thread is None:
            return f"{key} deferred, never sent. When permitted use --deliver {key} --thread plan."
        return send(db, slot, args.thread, path)


def send(db, slot, thread, path):
    key = key_for(slot)
    local = thread == "plan"
    if local:
        try:
            thread, pin = route_key(path)
        except (OSError, ValueError):
            return f"{key} no usable PLAN binding. Check --list, no send."
    # Claim once before the external call. A crash or timeout is ambiguous, never retry it.
    with db:
        db.execute("BEGIN IMMEDIATE")
        if local:
            schema(db)
            db.execute("INSERT OR IGNORE INTO followup(slot,route,next_check) "
                       "SELECT slot,?,unixepoch()+1800 FROM runs WHERE slot=? AND delivery='deferred'",
                       (pin, slot))
            db.execute("UPDATE followup SET route=? WHERE slot=? AND route='awaiting-binding'",
                       (pin, slot))
            bound = db.execute("SELECT route FROM followup WHERE slot=?", (slot,)).fetchone()
            if bound and bound[0] != pin:
                return f"{key} binding changed, review locally"
        claimed = db.execute("UPDATE runs SET delivery='unconfirmed' "
                             "WHERE slot=? AND delivery='deferred'", (slot,))
        if not claimed.rowcount:
            return f"{key} not deferred, no send"
    try:
        if local:
            notify(thread, key)
        else:
            run, lead, notes = db.execute(
                "SELECT run,lead,notes FROM runs WHERE slot=?", (slot,)).fetchone()
            queue(thread, f"Internal LEGEND request · {key} · {lead} · Loop 4 {run} close. "
                  f"Observations only. {notes or 'NONE'} · Follow LEGEND_LOOP_4.md#harness-feedback-loop.")
    except (OSError, subprocess.SubprocessError) as exc:
        return f"{key} saved, delivery unconfirmed ({type(exc).__name__}). Reconcile before any retry."
    with db:
        db.execute("UPDATE runs SET delivery='queued' WHERE slot=? AND delivery='unconfirmed'", (slot,))
    return f"{key} queued, check receipt"


def review_time(value):
    try:
        return int(datetime.strptime(value, "%Y-%m-%dT%H:%MZ").replace(tzinfo=timezone.utc).timestamp())
    except ValueError as exc:
        raise argparse.ArgumentTypeError("use UTC YYYY-MM-DDTHH:MMZ") from exc


def evolvi(path, args, current):
    """A missing close cannot trigger a notification of its own."""
    thread, pin = route_key(path)
    if thread != current:
        raise ValueError("only bound PLAN can manage Evolvi")
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        init_runs(db)
        db.execute("""CREATE TABLE IF NOT EXISTS evolvi (
            due INTEGER PRIMARY KEY, leads TEXT, route TEXT, next_check INTEGER,
            created_utc TEXT DEFAULT CURRENT_TIMESTAMP, evidence TEXT)""")
        if args.evolvi is not None:
            leads = " ".join(sorted(set(args.leads)))
            db.execute("INSERT OR IGNORE INTO evolvi(due,leads,route,next_check) VALUES (?,?,?,?)",
                       (args.evolvi, leads, pin, args.evolvi))
            row = db.execute("SELECT leads,route,evidence FROM evolvi WHERE due=?", (args.evolvi,)).fetchone()
            if row != (leads, pin, None):
                raise ValueError("review time already in use")
            print("Evolvi scheduled for", leads)
        else:
            result = db.execute("""UPDATE evolvi SET evidence=?, next_check=NULL
                WHERE due=? AND route=? AND due<=unixepoch() AND evidence IS NULL""",
                (args.evidence, args.finish_evolvi, pin))
            if not result.rowcount:
                raise ValueError("no open review due")
            print("Evolvi completed")


def reviews(db, pending_only):
    if not db.execute("SELECT 1 FROM sqlite_master WHERE name='evolvi'").fetchone():
        return []
    query = "SELECT due, leads, created_utc, evidence FROM evolvi"
    if pending_only:
        query += " WHERE due<=unixepoch() AND evidence IS NULL"
    return db.execute(query + " ORDER BY due").fetchall()


def next_review(path):
    """Show PLAN the earliest open review even if no lead has sent a report yet."""
    if not path.exists():
        return ""
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
        if not db.execute("SELECT 1 FROM sqlite_master WHERE name='evolvi'").fetchone():
            return ""
        row = db.execute("""SELECT due, leads, due<=unixepoch() FROM evolvi
                            WHERE evidence IS NULL ORDER BY due LIMIT 1""").fetchone()
    if not row:
        return ""
    due, leads, ready = row
    when = datetime.fromtimestamp(due, timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    return f"EVOLVI {'due' if ready else 'scheduled'} {when} · {leads} · roles/plan.md#evolvi"


def sweep(path, pin):
    """Single local timer. Request a review of the backlog, never replay a report."""
    thread, current = route_key(path)
    if current != pin:
        raise ValueError("PLAN binding changed")
    if not path.exists():
        return
    with closing(sqlite3.connect(path)) as db:
        with db:
            db.execute("BEGIN IMMEDIATE")
            schema(db)
            db.execute("UPDATE followup SET route=? WHERE route='awaiting-binding'", (pin,))
            due = db.execute("""SELECT slot FROM followup JOIN runs USING(slot)
                WHERE route=? AND outcome IS NULL AND next_check<=unixepoch()
                  AND delivery!='silent' ORDER BY slot""", (pin,)).fetchall()
            checks = []
            if db.execute("SELECT 1 FROM sqlite_master WHERE name='evolvi'").fetchone():
                checks = db.execute("SELECT due FROM evolvi WHERE route=? AND next_check<=unixepoch() "
                                   "AND evidence IS NULL", (pin,)).fetchall()
            if not due and not checks:
                print("HFL inbox checked, no reminder due")
                return
            # One wake for the whole queue. Back off to avoid repeated turns on a blocker.
            db.executemany("""UPDATE followup SET attempts=attempts+1,
                next_check=unixepoch()+CASE WHEN attempts=0 THEN 7200 ELSE 86400 END
                WHERE slot=?""", due)
            if checks:
                db.executemany("""UPDATE evolvi SET next_check=unixepoch()+
                    CASE WHEN next_check<=due+1800 THEN 7200 ELSE 86400 END WHERE due=?""", checks)
        try:
            if checks:
                queue(thread, "Internal LEGEND request · EVOLVI · PLAN, esegui ora Evolvi. "
                      "Dal checkout LEGEND esegui python3 framework/scripts/harness_feedback.py "
                      "--pending e segui framework/protocols/loop4_feedback.md#evolvi per le finestre "
                      "scadute. Verifica anche le autodiagnosi mancanti, le risposte degli Scientist "
                      "e le azioni aperte. Consulta eventuali appunti locali per la data in "
                      "~/.local/state/legend/evolvi/ e valuta il cambio di metodo su esempi "
                      "riscontrabili. Nessuna riattivazione scientifica.", resume=True)
            else:
                notify(thread, "HFL recovery", resume=True)
        except (OSError, subprocess.SubprocessError):
            # A local outage must not postpone recovery by a full day.
            with db:
                if checks:
                    db.executemany("UPDATE evolvi SET next_check=unixepoch()+1800 "
                                   "WHERE due=? AND evidence IS NULL", checks)
                db.executemany("UPDATE followup SET next_check=unixepoch()+1800 "
                               "WHERE slot=? AND outcome IS NULL", due)
            raise


def feedback_id(value):
    match = re.fullmatch(r"HFL(?:20)?-([0-9]{1,12})", value)
    if not match or value != key_for(int(match[1])) or int(match[1]) == 0:
        raise argparse.ArgumentTypeError("expected an ID from --list")
    return int(match[1])


def main(argv=None, *, root=ROOT):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--list", action="store_true", help="show local feedback")
    mode.add_argument("--pending", action="store_true", help="show only open actions")
    mode.add_argument("--sweep", metavar="PIN", help="local recovery with a pinned PLAN route")
    mode.add_argument("--evolvi", type=review_time, metavar="UTC", help="PLAN: check expected closes")
    mode.add_argument("--finish-evolvi", type=review_time, metavar="UTC", help="PLAN: close a due review")
    parser.add_argument("--leads", choices=LEADS, nargs="+")
    mode.add_argument("--resolve", type=feedback_id, help="PLAN only: record a decision after ACK")
    parser.add_argument("--outcome", choices=("applied", "covered", "declined"))
    parser.add_argument("--evidence", help="short change and check reference, or reason")
    mode.add_argument("--run", help="stable task ID for the entire completed window")
    mode.add_argument("--bind-plan", action="store_true", help="PLAN only: pin this verified local Codex chat")
    mode.add_argument("--deliver", type=feedback_id, help="first send of a deferred ID to a verified --thread")
    mode.add_argument("--ack", type=feedback_id, help="PLAN only: confirm notes read, including local recovery")
    parser.add_argument("--lead", choices=LEADS)
    findings = parser.add_mutually_exclusive_group()
    findings.add_argument("--note", action="append", help="up to three short de-identified notes")
    findings.add_argument("--none", action="store_true", help="no material finding")
    parser.add_argument("--explore-first", metavar="VERSION",
                        help="version actually used, unavailable or skipped")
    parser.add_argument("--tokens", nargs=2, type=int, metavar=("FEEDBACK", "TOTAL"))
    parser.add_argument("--thread", type=lambda value: value if value == "plan" else UUID(value),
                        help="plan for a local ID notice or a freshly verified PLAN UUID for full notes")
    args = parser.parse_args(argv)
    if (args.evolvi is not None) != bool(args.leads):
        parser.error("use --evolvi UTC with --leads")
    if bool(args.resolve) != bool(args.outcome):
        parser.error("use --resolve with --outcome")
    if args.resolve or args.finish_evolvi is not None:
        if not (args.evidence and args.evidence.strip() and args.evidence.isprintable()
                and len(args.evidence) <= 400):
            parser.error("supply --evidence (one line, 1–400 characters)")
    elif args.evidence is not None:
        parser.error("--evidence requires --resolve or --finish-evolvi")
    if args.run is not None:
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,159}", args.run):
            parser.error("use a stable public run ID")
        if not args.lead or not (args.none or args.note):
            parser.error("supply --lead and either --none or --note")
        if args.note and (len(args.note) > 3 or any(
                not n.strip() or len(n) > 300 or not n.isprintable() for n in args.note)):
            parser.error("use 1–3 single-line notes of at most 300 characters each")
        if args.explore_first is not None and not re.fullmatch(
                r"unavailable|skipped|[0-9]{1,4}(?:[.][0-9]{1,4}){1,3}", args.explore_first):
            parser.error("use the loaded version number, unavailable or skipped")
        if args.tokens and not (0 <= args.tokens[0] <= args.tokens[1] and args.tokens[1] > 0):
            parser.error("invalid token counts")
    elif args.deliver and not args.thread:
        parser.error("--deliver requires a verified --thread")
    elif any((args.lead, args.none, args.note, args.thread and not args.deliver, args.tokens, args.explore_first is not None)):
        parser.error("recording requires --run")
    try:
        path = inbox(root)
        route = path.with_suffix(".plan")
        if args.bind_plan or args.ack or args.resolve:
            current = UUID(os.environ.get("CODEX_THREAD_ID", ""))
        if args.evolvi is not None or args.finish_evolvi is not None:
            evolvi(path, args, UUID(os.environ.get("CODEX_THREAD_ID", "")))
        elif args.sweep is not None:
            sweep(path, args.sweep)
        elif args.bind_plan:
            path.parent.mkdir(parents=True, exist_ok=True)
            route.write_text(f"{current}\n", encoding="ascii")
            print("PLAN opted into ID-only feedback notices for this checkout.")
        elif args.deliver or args.ack or args.resolve:
            if not path.exists():
                parser.error("feedback inbox not found")
            with closing(sqlite3.connect(path)) as db:
                if args.deliver:
                    print(send(db, args.deliver, args.thread, path))
                else:
                    if UUID(route.read_text(encoding="ascii").strip()) != current:
                        parser.error("only the bound PLAN chat can acknowledge")
                    if args.resolve:
                        with db:
                            db.execute("BEGIN IMMEDIATE")
                            schema(db)
                            db.execute("INSERT OR IGNORE INTO followup(slot) SELECT slot FROM runs WHERE slot=?",
                                       (args.resolve,))
                            result = db.execute("""UPDATE followup SET outcome=?, evidence=?,
                                resolved_utc=CURRENT_TIMESTAMP, next_check=NULL WHERE slot=?
                                AND outcome IS NULL AND slot IN
                                (SELECT slot FROM runs WHERE delivery='acknowledged')""",
                                (args.outcome, args.evidence, args.resolve))
                            if not result.rowcount:
                                parser.error("unknown, unread, silent or already resolved ID")
                        print(f"{key_for(args.resolve)} resolved")
                        return 0
                    with db:
                        schema(db)
                        db.execute("""UPDATE followup SET next_check=unixepoch()+7200
                            WHERE slot=? AND outcome IS NULL AND slot IN
                            (SELECT slot FROM runs WHERE delivery!='acknowledged')""", (args.ack,))
                        result = db.execute("UPDATE runs SET delivery='acknowledged' "
                                            "WHERE slot=? AND delivery!='silent'", (args.ack,))
                        if not result.rowcount:
                            parser.error("unknown or silent ID")
                    print(f"{key_for(args.ack)} acknowledged")
        elif args.run:
            print(record(path, args))
        else:
            records = rows(path)
            print(summary(records))
            if args.list or args.pending:
                if path.exists():
                    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
                        for due, leads, created, evidence in reviews(db, args.pending):
                            print(json.dumps(dict(evolvi=datetime.fromtimestamp(due, timezone.utc).strftime(
                                "%Y-%m-%dT%H:%MZ"), leads=leads, created_utc=created, evidence=evidence)))
                for row in records:
                    if args.pending and not pending(row):
                        continue
                    print(json.dumps(row, ensure_ascii=False))
    except (OSError, ValueError, sqlite3.Error, subprocess.SubprocessError, OverflowError) as exc:
        print(f"HFL unavailable ({type(exc).__name__}). Reconcile locally. Continue scientific close.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
