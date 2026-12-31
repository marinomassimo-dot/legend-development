"""Show the next unread SINAPSI item before a WWOX Loop 4 round is chosen.

Run the shared checkout's copy, including from linked worktrees. Only --record
writes, to the private handoff. A decision is not evidence of its application.
"""
import argparse
import datetime as dt
import fcntl
import json
from pathlib import Path
import re
import sys
import tempfile

HOME = Path(__file__).resolve().parents[2] / "files/handoffs/SINAPSI"
READERS = ("SL", "LA", "KE")
SECTION = "## **5. Sintesi delle risposte dei ricercatori**"


def pending(home, reader):
    """Oldest first. A new latest.md never retires an earlier synthesis."""
    latest = (home / "latest.md").resolve(strict=True)
    if latest.parent != home or latest.suffix != ".md":
        raise ValueError("Invalid shared edition")
    dates = {dt.date.fromisoformat(latest.stem).isoformat()}
    root = home / "riscontri"
    for folder in root.glob("????-??-??"):
        if folder.is_dir():
            dates.add(dt.date.fromisoformat(folder.name).isoformat())
    for day in sorted(dates):
        folder = root / day
        notes = sorted(folder.glob("ritorno-[0-9][0-9][0-9].md"))
        inbox = folder / "avvio"
        expected = inbox / "attesi.json"
        if day != latest.stem and not notes and not (
            expected.exists() and reader in json.loads(expected.read_text(encoding="utf-8"))
        ):
            continue
        report = home / (day + ".md")
        original = home / "storico" / (day + "-prima-dei-riscontri.md")
        if not original.exists():
            if notes or SECTION in report.read_text(encoding="utf-8").splitlines():
                raise ValueError(f"{day}: recuperare la copia precedente ai riscontri")
            original = report
        items = [("E", original)]
        for n, note in enumerate(notes, 1):
            if note.name != f"ritorno-{n:03}.md":
                raise ValueError(f"{day}: controllare la sequenza delle restituzioni")
            items.append((f"R{n}", note))
        for phase, path in items:
            key = f"SINAPSI-{day.replace('-', '')}-{phase}-{reader}"
            record = inbox / (key + ".json")
            if record.exists():
                data = json.loads(record.read_text(encoding="utf-8"))
                if data.get("id") != key or not (data.get("verified_source") or
                        all(data.get(k) for k in ("task", "round", "before", "after", "test"))):
                    raise ValueError(f"{key}: riscontro incompleto")
                continue
            yield key, path, record


def respond(item, args):
    key, _, record = item
    if args.record != key:
        raise ValueError("Ordine o destinatario errato. Rileggere la prossima voce.")
    reply = {"id": key, "recorded_utc": dt.datetime.now(dt.timezone.utc).isoformat()}
    for field in ("task", "round", "before", "after", "test"):
        value = (getattr(args, field) or "").strip()
        if not value or value.lower() in {"ack", "ok", "letto", "todo", "n/a", "-"}:
            raise ValueError(f"Indicare --{field} per {key}")
        reply[field] = value
    record.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=record.parent) as tmp:
        staged = Path(tmp) / "decision.json"
        staged.write_text(json.dumps(reply, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        staged.chmod(0o600)
        record.hardlink_to(staged)
    print(f"{key} · risposta registrata. Verifica nel round ancora aperta.")


def main(argv=None, home=HOME):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reader", choices=READERS)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--status", action="store_true", help="Mostra solo gli ID pendenti")
    mode.add_argument("--record", metavar="ID", help="Registra la propria risposta prima della scelta")
    for field in ("task", "round", "before", "after", "test"):
        parser.add_argument("--" + field)
    args = parser.parse_args(argv)
    try:
        # Share the publishers' lock. Never create a receipt during a read.
        with (home / ".lock").open("rb") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX if args.record else fcntl.LOCK_SH)
            todo = list(pending(home, args.reader))
            if args.status:
                print(json.dumps([key for key, _, _ in todo]))
                return 0
            if args.record:
                if not todo:
                    raise ValueError("Nessuna risposta da registrare")
                respond(todo.pop(0), args)
            if not todo:
                print("SINAPSI · nessuna lettura pendente. Verificare l'uso alla chiusura del round.")
                return 0
            key, path, _ = todo[0]
            text = path.read_text(encoding="utf-8").strip()
            if not text or ("-E-" in key and SECTION in text.splitlines()):
                raise ValueError(f"{key}: verificare il documento originale")
            if "-E-" not in key and not re.search(r" · " + key.split("-")[2] + r" · ", text.splitlines()[0]):
                raise ValueError(f"{key}: versione non corrispondente")
            print(f"{key} · PRIMA DI SCEGLIERE IL ROUND\n\n{text}\n")
            if "-E-" in key:
                print("Rispondi alla domanda del rapporto prima di leggere la sintesi.")
            else:
                print("Indica cosa adotti, cosa contesti o quale dato manca e come cambia il prossimo confronto.")
            print("Cita l'ID nella tua chat e nel mandato. Registra la decisione con --record", key,
                  "--task ... --round ... --before ... --after ... --test ...")
            print("Prosegui fino a esaurire le letture prima di fissare le quattro domande.")
            return 0
    except (OSError, ValueError) as exc:
        print(f"SINAPSI · verifica richiesta: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
