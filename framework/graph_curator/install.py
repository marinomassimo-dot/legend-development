"""Install the private atlas in a local LEGEND checkout and activate its user services."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import uuid

from portal import atomic


def quoted(value):
    # systemd unit argument quoting, without a shell or environment interpolation.
    value = str(value)
    if any(c in value for c in "\n\r\x00"):
        raise ValueError("Percorso non valido")
    return (
        '"'
        + value.replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("%", "%%")
        .replace("$", "$$")
        + '"'
    )


def command(args):
    return " ".join(quoted(arg) for arg in args)


def install(root, thread, publish_atlas=False):
    here = Path(__file__).resolve().parent
    private = root / "files/graph-curation/bin/framework"
    for name in (
        "annotations.py",
        "catalog.py",
        "records.py",
        "attachments.py",
        "portal.py",
        "portal.html",
        "curator.py",
        "review.py",
    ):
        atomic(private / "graph_curator" / name, (here / name).read_bytes())
    for name in (
        "scientific_graph.py",
        "scientific_graph_sources.py",
        "scientific_graph_view.html",
        "scientific_graph_navigator.js",
        "scientific_graph_navigator.css",
        "derived_inputs.py",
        "registry_records.py",
        "repurposing_compound_analyses.py",
    ):
        atomic(
            private / "scripts" / name, (here.parent / "scripts" / name).read_bytes()
        )

    destination = Path.home() / ".config/systemd/user"
    launcher = [
        sys.executable,
        private / "graph_curator/curator.py",
        "--root",
        root,
        "--rev",
        "refs/remotes/development/main",
    ]
    jobs = {
        "legend-graph-curator": (
            "Aggiornamento del grafo LEGEND",
            "oneshot",
            launcher + ["refresh", "--fetch", "--attachment-seconds", "45"],
        ),
        "legend-graph-view": (
            "Consultazione privata del grafo LEGEND",
            "simple",
            launcher + ["serve"],
        ),
    }
    calendars = {"legend-graph-curator": "*-*-* *:00/10:00"}
    if publish_atlas:
        public_bin = root / "files/graph-curation/bin/public-atlas"
        for name in ("sync_pages.py", "agent_access.py", "map_assets.py"):
            atomic(public_bin / name, (here / name).read_bytes())
        sync_script = public_bin / "sync_pages.py"
        jobs["legend-atlas-public-sync"] = (
            "Aggiornamento delle fonti e delle annotazioni pubblicabili di LEGEND",
            "oneshot",
            [sys.executable, sync_script, root],
        )
        calendars["legend-atlas-public-sync"] = "*-*-* *:24:00 UTC"
    if thread:
        codex = shutil.which("codex")
        if not codex:
            raise RuntimeError("Codex non disponibile per la revisione scientifica")
        jobs["legend-graph-review"] = (
            "Verifica privata del Curatore LEGEND",
            "oneshot",
            [
                sys.executable,
                private / "graph_curator/review.py",
                root,
                str(uuid.UUID(thread)),
                codex,
            ],
        )
        calendars["legend-graph-review"] = "*-*-* 07:00:00 Europe/Rome"
    units = []
    for name, (description, kind, args) in jobs.items():
        service = (
            "[Unit]\nDescription="
            + description
            + "\n[Service]\nType="
            + kind
            + "\nUMask=0077\nNice=10\nWorkingDirectory="
            + str(root).replace("%", "%%")
            + "\nExecStart="
            + command(args)
            + "\n"
        )
        if kind == "simple":
            service += "Restart=on-failure\n[Install]\nWantedBy=default.target\n"
            units.append(name + ".service")
        else:
            service += "TimeoutStartSec=35min\n"
        atomic(destination / (name + ".service"), service.encode())
        if name in calendars:
            timer = (
                "[Unit]\nDescription="
                + description
                + "\n[Timer]\nOnCalendar="
                + calendars[name]
                + "\nPersistent=true\nAccuracySec=20s\n"
                + "[Install]\nWantedBy=timers.target\n"
            )
            atomic(destination / (name + ".timer"), timer.encode())
            units.append(name + ".timer")
    subprocess.run(["systemctl", "--user", "daemon-reload"], check=True)
    subprocess.run(["systemctl", "--user", "enable", *units], check=True)
    subprocess.run(["systemctl", "--user", "restart", *units], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--review-thread")
    parser.add_argument(
        "--publish-atlas",
        action="store_true",
        help="Abilita la sincronizzazione del sito da questo laboratorio",
    )
    args = parser.parse_args()
    os.umask(0o077)
    install(args.root.resolve(), args.review_thread, args.publish_atlas)
