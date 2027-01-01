"""Verify each Atlas edition and switch complete MCP reader packages atomically."""
import argparse
import asyncio
import fcntl
import gzip
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import tomllib
import traceback

import uuid

import agent_access
import reader_checks
from install import command, reader_modules
from portal import atomic

ROOT = Path(__file__).resolve().parents[2]
HERE = Path.home() / ".local/state/legend/atlas-reader"
ENTRY = ROOT / "files/graph-curation/bin/public-atlas/agent_access.py"
MODULES = ("agent_access.py", "map_assets.py", *reader_modules(Path(__file__).parent))
UNIT = "legend-atlas-mcp-guard"
PREMISE = "finding:par-pulse-width"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, timeout=30)


def public_revision():
    revision = agent_access.Atlas().read("revisione.json")["revision"]
    if not isinstance(revision, str) or len(revision) != 40 or any(
            c not in "0123456789abcdef" for c in revision):
        raise ValueError("Invalid Atlas revision")
    return revision


def stage(revision):
    folder = HERE / revision
    folder.mkdir(mode=0o700, exist_ok=True)
    for name in MODULES:
        path = folder / name
        source = "framework/graph_curator/" + name
        contents = git("show", revision + ":" + source)
        if contents != git("show", "main:" + source):
            raise RuntimeError("Published reader differs from local main")
        if not path.exists():
            atomic(path, contents)
        if path.is_symlink() or path.read_bytes() != contents:
            raise RuntimeError("Staged reader differs from its Git blob")
    return folder / ENTRY.name


def replace(entry):
    ENTRY.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=ENTRY.parent) as temp:
        link = Path(temp) / "reader"
        link.symlink_to(entry)
        os.replace(link, ENTRY)


class RolledBack(RuntimeError):
    """The shared path has been restored after a failed switch."""


def save(path, data):
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as file:
        json.dump(data, file, indent=2)
        file.flush()
        os.fsync(file.fileno())
    os.replace(file.name, path)


def hashes(entry):
    return {name: hashlib.sha256((entry.parent / name).read_bytes()).hexdigest()
            for name in MODULES}


def verify_configuration():
    config = tomllib.loads((Path.home() / ".codex/config.toml").read_text())
    reader = config["mcp_servers"]["legend-atlas"]
    if (reader["command"] != sys.executable or reader["args"] not in
            ([str(ENTRY)], ["-B", str(ENTRY)]) or reader.get("enabled") is False):
        raise RuntimeError("Configure legend-atlas with this interpreter and the shared reader path")


def installed():
    meta = json.loads((HERE / "activated.json").read_text())
    entry = HERE / meta["revision"] / "agent_access.py"
    if not ENTRY.is_symlink() or ENTRY.resolve() != entry or hashes(entry) != meta["modules"]:
        raise RuntimeError("Installed reader differs from the recorded package")
    return entry, meta


def restore():
    pending = json.loads((HERE / "guard-pending.json").read_text())
    if "pair" in pending:
        active = HERE / "editions/active.json"
        if pending["pair"] is None:
            active.unlink(missing_ok=True)
        else:
            save(active, pending["pair"])
    if pending["old"] is None:
        if ENTRY.is_symlink() and ENTRY.resolve() == Path(pending["candidate"]):
            ENTRY.unlink()
        if ENTRY.exists() or ENTRY.is_symlink():
            raise RuntimeError("Unexpected reader during initial installation")
        (HERE / "activated.json").unlink(missing_ok=True)
        (HERE / "guard-pending.json").unlink()
        return
    old = Path(pending["old"])
    if hashes(old) != pending["metadata"]["modules"]:
        raise RuntimeError("Rollback package integrity check failed")
    if ENTRY.resolve() == Path(pending["candidate"]):
        replace(old)
    if ENTRY.resolve() != old:
        raise RuntimeError("Shared path changed during rollback")
    save(HERE / "activated.json", pending["metadata"])
    (HERE / "guard-pending.json").unlink()
    print("Rollback verified", old.parent.name, flush=True)


def verify_remote(revision):
    remote = git("ls-remote", "development", "refs/heads/main").decode().split()
    if not remote:
        raise RuntimeError("Missing development/main")
    head = remote[0]
    # A separate publisher can advance the remote before the local checkout.
    # Fetch objects without moving local refs. stage() still checks every module.
    if any(subprocess.run(["git", "cat-file", "-e", commit + "^{commit}"],
                          cwd=ROOT, timeout=20).returncode for commit in (head, revision)):
        git("fetch", "--no-tags", "--no-write-fetch-head", "development", "refs/heads/main")
    if head == revision:
        return
    # The manual alone does not trigger the Pages workflow. Only accept that
    # exact difference on the published commit's own line of history.
    git("merge-base", "--is-ancestor", revision, head)
    changed = git("diff", "--no-renames", "--name-only", "-z", revision, head)
    if changed != b"framework/manuals/scientific_graph.md\0":
        raise RuntimeError("Pages and development/main differ")


def verify_edition(revision):
    atlas = agent_access.Atlas()
    if public_revision() != revision:
        raise RuntimeError("Atlas changed during verification")
    data = {name: atlas.read(name) for name in agent_access.COMPARISON_FILES}
    agent_access.validate_snapshot(data, revision)
    verify_remote(revision)
    paths = git("ls-tree", "--name-only", revision + ":framework/graph_curator").decode().splitlines()
    if {p for p in paths if p.startswith("memory_") and p.endswith(".py")} != {
            p for p in MODULES if p.startswith("memory_")}:
        raise RuntimeError("Reader dependencies changed")
    return data


def prepare_pair(directory, revision, data, prior):
    """Stage an immutable comparison export. Only the guard switches the manifest."""
    agent_access.validate_snapshot(data, revision)
    directory.mkdir(mode=0o700, exist_ok=True)
    digests = dict(prior["digests"]) if prior else {}
    previous = prior["current"] if prior else None
    if previous == revision:
        previous = prior["previous"]
    if previous:
        agent_access.snapshot(directory, previous, digests[previous])
    payload = gzip.compress(json.dumps(data, ensure_ascii=False, separators=(",", ":"),
                                       sort_keys=True).encode(), compresslevel=2, mtime=0)
    digest = hashlib.sha256(payload).hexdigest()
    path = directory / (revision + ".json.gz")
    if path.is_symlink():
        raise RuntimeError("Unexpected comparison snapshot link")
    if path.exists():
        # gzip headers may change across Python versions. Preserve the original bytes.
        existing = path.read_bytes()
        digest = hashlib.sha256(existing).hexdigest()
        if existing != payload and gzip.decompress(existing) != gzip.decompress(payload):
            raise RuntimeError("Existing comparison export differs at the same revision")
    else:
        atomic(path, payload)
    if digests.setdefault(revision, digest) != digest:
        raise RuntimeError("Comparison export failed integrity check")
    agent_access.snapshot(directory, revision, digest)
    return dict(current=revision, previous=previous, digests=digests,
                reconstructed=prior.get("reconstructed", []) if prior else [])


def premise_cases(revision):
    def cli(view, node, query=""):
        args = [sys.executable, "-B", "framework/scripts/scientific_graph.py", "--rev",
                revision, "--json", "consult", view, node, "--limit", "12"]
        if query:
            args.extend(["--query", query])
        result = json.loads(subprocess.check_output(args, cwd=ROOT, timeout=90))
        assert result["revision"] == revision
        return result

    why = cli("why", PREMISE)
    row, = [item for item in why["items"] if item.get("premise_id") and item.get("scope") == "finding"]
    assert row["role"] == "necessary" and row["finding_id"] == PREMISE
    assert row["source_blob"] == git("rev-parse", revision + ":" + row["path"]).decode().strip()
    query = row["premise_id"]
    impact = cli("what_if", PREMISE, query)
    effect, = impact["items"]
    assert effect["record"]["id"] == PREMISE and effect["survives"] and effect["reconsider"]
    revive = cli("revive", PREMISE)
    assert any(item["conditions"] and item["source_line"] == row["line"] for item in revive["items"])
    sibling = "finding:par-pulse-gap"
    other = cli("why", sibling)
    assert all(item.get("premise_id") != query and item.get("finding_id") != PREMISE for item in other["items"])
    return [("why", PREMISE, "", why), ("what_if", PREMISE, query, impact),
            ("revive", PREMISE, "", revive), ("why", sibling, "", other)]


def test(entry, revision, expected, premises, previous=None):
    asyncio.run(reader_checks.run(entry, revision, expected=expected, premises=premises,
                                  previous=previous))


def check_reader(revision):
    verify_configuration()
    active = HERE / "editions/active.json"
    prior = json.loads(active.read_bytes()) if active.exists() else None
    pair = prepare_pair(active.parent, revision, verify_edition(revision), prior)
    if not ENTRY.is_symlink() and not ENTRY.exists() and not (HERE / "activated.json").exists():
        old, meta = None, {}
    else:
        old, meta = installed()
    candidate = stage(revision)
    expected = reader_checks.cli(ROOT, revision)
    premises = premise_cases(revision)
    same = hashes(candidate) == meta.get("modules")
    if not same:
        test(candidate, revision, expected, premises)
        verify_edition(revision)
    else:
        candidate = old
    if old is None:
        if ENTRY.exists() or ENTRY.is_symlink():
            raise RuntimeError("Reader appeared during installation")
    elif installed() != (old, meta):
        raise RuntimeError("Reader changed during verification")
    previous = str(old) if old else None
    save(HERE / "guard-pending.json",
         dict(old=previous, candidate=str(candidate), metadata=meta, pair=prior))
    try:
        if not same:
            replace(candidate)
        save(active, pair)
        test(ENTRY, revision, expected, premises, pair["previous"])
        verify_edition(revision)
        if ENTRY.resolve() != candidate:
            raise RuntimeError("Unexpected active reader")
        if not same:
            save(HERE / "activated.json", dict(revision=revision, previous=previous, modules=hashes(candidate)))
        (HERE / "guard-pending.json").unlink()
    except BaseException as exc:
        restore()
        raise RolledBack(f"Rollback verified after {type(exc).__name__}") from exc


def notify(revision, problem):
    dest = str(uuid.UUID((HERE / "plan.binding").read_text().strip()))
    binding = ROOT / "files/hfl20.plan"
    if binding.exists() and dest != binding.read_text().strip():
        raise RuntimeError("PLAN destination changed")
    msg = (f"Internal LEGEND request · ATLAS-MCP-FAIL · PLAN, avvisa l’operatore. "
           f"Errore nel collaudo automatico Atlas {revision}: {problem}. "
           f"Controlla {HERE}/guard.log e il ripristino prima di riferire. "
           "Solo verifica e avviso in questa chat, nessun push o riavvio.")
    subprocess.run([(HERE / "codex.path").read_text().strip(), "queue", "--thread", dest,
                    "--message", msg, "--resume"], check=True, timeout=55, capture_output=True)


def run(*, force=False, alerts=True):
    state_file = HERE / "guard-state.json"
    pending = HERE / "guard-pending.json"
    state = json.loads(state_file.read_text()) if state_file.exists() else {}
    revision = "unavailable"
    try:
        if pending.exists():
            restore()
            raise RolledBack("Interrupted verification, rollback complete")
        revision = public_revision()
        if force or revision != state.get("passed"):
            check_reader(revision)
            print("PASS", revision, flush=True)
        else:
            verify_configuration()
            installed()
        if state != {"passed": revision}:
            save(state_file, {"passed": revision})
    except Exception as exc:
        traceback.print_exc()
        problem = type(exc).__name__ + ": " + str(exc).split("\n")[0][:180]
        if state.get("failed") != revision:
            state = {"passed": state.get("passed"), "failed": revision, "attempts": 0}
        state["attempts"] += 1
        save(state_file, state)
        actionable = isinstance(exc, RolledBack) or state["attempts"] >= 2 or pending.exists()
        if alerts and not state.get("notified") and actionable:
            notify(revision, problem)
            state["notified"] = True
            save(state_file, state)
        raise


def install(thread):
    binding = ROOT / "files/hfl20.plan"
    if binding.exists() and binding.read_text().strip() != thread:
        raise RuntimeError("PLAN destination differs from the local registration")
    codex = shutil.which("codex")
    if not codex:
        raise RuntimeError("Codex CLI required for failure notifications")
    subprocess.run([codex, "queue", "--help"], check=True, capture_output=True, timeout=20)
    run(force=True, alerts=False)
    atomic(HERE / "plan.binding", thread.encode())
    atomic(HERE / "codex.path", codex.encode())
    units = Path.home() / ".config/systemd/user"
    launch = command([sys.executable, "-B", Path(__file__).resolve(), "--state-dir", HERE])
    log = str(HERE / "guard.log").replace("%", "%%")
    service = f"""[Unit]
Description=LEGEND MCP reader verification and rollback after Atlas publication
After=network-online.target

[Service]
Type=oneshot
WorkingDirectory={str(ROOT).replace("%", "%%")}
ExecStart={launch}
TimeoutStartSec=12min
UMask=0077
StandardOutput=append:{log}
StandardError=inherit
"""
    timer = """[Unit]
Description=Check for a new public LEGEND Atlas every five minutes

[Timer]
OnCalendar=*:0/5
Persistent=true
AccuracySec=15s

[Install]
WantedBy=timers.target
"""
    atomic(units / (UNIT + ".service"), service.encode())
    atomic(units / (UNIT + ".timer"), timer.encode())
    subprocess.run(["systemctl", "--user", "daemon-reload"], check=True)
    subprocess.run(["systemctl", "--user", "enable", "--now", UNIT + ".timer"], check=True)


def main():
    global HERE
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state-dir", type=Path, default=HERE)
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument("--install", type=uuid.UUID, metavar="PLAN_THREAD")
    actions.add_argument("--check", action="store_true", help="Repeat the complete verification")
    args = parser.parse_args()
    if not __debug__:
        parser.error("The verification requires Python assertions")
    HERE = args.state_dir.resolve()
    HERE.mkdir(mode=0o700, parents=True, exist_ok=True)
    with (HERE / "guard.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if args.install:
            install(str(args.install))
        else:
            run(force=args.check, alerts=not args.check)


if __name__ == "__main__":
    main()
