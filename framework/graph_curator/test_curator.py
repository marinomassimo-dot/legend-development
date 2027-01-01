"""Exercise the normal catalogue update on an isolated repository and private overlay."""

import hashlib
import json
import os
import time
import portal
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from annotations import checked, checked_labels, review_inputs, apply_annotations, sample
from catalog import SCHEMA, update
from curator import search, matching_sources
from portal import publish
from shared_annotations import digest, english_annotations, project


class CuratorTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

        def git(*args):
            subprocess.run(
                ["git", "-C", str(self.root), *args], check=True, capture_output=True
            )

        git("init", "-q")
        table = self.root / "new-register.tsv"
        table.write_text(
            "subject\trelation\tobject\tstatus\tsource_pmid\tstrength\n"
            "WWOX\tlinks to\tB\thypothesis\t20530675\tprovisional\n"
        )
        (self.root / ".gitignore").write_text("files/\n")
        git("add", ".")
        git(
            "-c",
            "user.name=Test",
            "-c",
            "user.email=test@example.invalid",
            "commit",
            "-qm",
            "initial",
        )
        self.files = self.root / "files"
        self.files.mkdir()
        self.doc = self.files / "note.jsonl"
        self.doc.write_text('{"pmid":"20530675","result":"draft alpha"}\n')
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript(SCHEMA)

    def scan(self, extra=()):
        return update(self.db, self.root, "HEAD", extra)

    def test_priority_once_per_version(self):
        path = "source.md"
        (self.root / path).write_text("unclassified result " * 12)
        subprocess.run(["git", "add", path], cwd=self.root, check=True)
        subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                        "commit", "-qm", "source"], cwd=self.root, check=True)
        self.scan()
        queue = {path: "Check source"}
        first = sample(self.db, self.files, finding_review=queue)[0]
        self.assertEqual(first["review_reason"], "Check source")
        (self.files / "test.json").write_text(json.dumps({"reviewed": [first["key"]]}))
        again = sample(self.db, self.files, finding_review=queue)
        self.assertNotIn(first["key"], [row["key"] for row in again])

    def test_english_annotation_preserves_node_ids_and_source_version(self):
        annotation = dict(
            scope="SCI_CODEX",
            path="files/note.jsonl",
            line=3,
            version="current",
            anchor_sha256="excerpt",
            subject="Original subject",
            relation="Original relation",
            object="Original object",
        )
        export = self.root / "annotations.jsonl"

        def render(edge, version):
            export.write_text(json.dumps(edge) + "\n")
            graph = {"nodes": {}, "edges": []}
            project(graph, export, {}, {annotation["path"]: version})
            return graph

        original = render(annotation, "current")
        localized, = english_annotations(
            [annotation],
            {digest(b"Original subject"): "English subject",
             digest(b"Original relation"): "English relation"},
        )
        english = render(localized, "current")

        self.assertEqual(original["nodes"].keys(), english["nodes"].keys())
        self.assertEqual(original["edges"][0][:2], english["edges"][0][:2])
        self.assertEqual(english["edges"][0][2], "English relation")
        self.assertEqual(
            english["nodes"][english["edges"][0][0]]["label"], "English subject"
        )
        self.assertEqual(render(localized, "stale"), {"nodes": {}, "edges": []})

    def test_new_registry_revisions_and_removal(self):
        _, delta, errors, _ = self.scan()
        self.assertFalse(errors)
        self.assertEqual(delta["aggiunte"], 3)
        self.assertEqual(
            self.db.execute("select key from ref where key like 'PMID:%'").fetchone()[
                0
            ],
            "PMID:20530675",
        )
        record = self.db.execute(
            "select line,subject,predicate,object,qualifiers from directed"
        ).fetchone()
        self.assertEqual(record[:4], (2, "WWOX", "links to", "B"))
        self.assertEqual(json.loads(record[4])["status"], "hypothesis")
        self.assertEqual(json.loads(record[4])["strength"], "provisional")
        self.assertEqual(
            set(matching_sources(self.db, "20530675")),
            {row[0] for row in search(self.db, "20530675", 10)},
        )
        original = search(self.db, "alpha", 2)[0][0]
        self.assertFalse(self.scan()[1])
        self.doc.write_text('{"result":"beta"}\n')
        self.assertEqual(self.scan()[1], {"riviste": 1})
        self.assertFalse(search(self.db, "alpha", 2))
        self.assertEqual(search(self.db, "beta", 2)[0][0], original)
        self.doc.unlink()
        self.assertEqual(self.scan()[1], {"ritirate": 1})
        self.assertFalse(search(self.db, "beta", 2))
        self.assertEqual(
            self.db.execute(
                "select count(*) from change_log where path='files/note.jsonl'"
            ).fetchone()[0],
            3,
        )

    def test_inaccessible_scope_and_generated_files(self):
        excluded = self.files / "graph-curation/output"
        excluded.mkdir(parents=True)
        (excluded / "hidden.txt").write_text("generated")
        (self.files / ".env.local").write_text("ignored")
        (self.files / "external").symlink_to("/etc")
        self.scan()
        self.assertEqual(self.db.execute("select count(*) from src").fetchone()[0], 3)
        self.doc.unlink()
        _, delta, errors, _ = self.scan([("unmounted", self.root / "unmounted")])
        self.assertTrue(errors)
        self.assertNotIn("ritirate", delta)

    def test_a_worktree_removed_during_the_scan_is_dropped_not_counted_as_errors(self):
        """2026-12-15: sync_pages.py removed its temporary checkout while the scan was reading it; 14,924 file errors, none on the rerun. A path that was never reachable stays an error."""
        import catalog
        work = Path(self.temp.name + "-work")
        subprocess.run(["git", "-C", str(self.root), "worktree", "add", "--detach", "-q", str(work), "HEAD"], check=True, capture_output=True)
        self.addCleanup(lambda: subprocess.run(["git", "-C", str(self.root), "worktree", "remove", "--force", str(work)], capture_output=True))
        (work / "files").mkdir()
        (work / "files" / "late.jsonl").write_text('{"pmid":"1","result":"x"}\n')
        real = catalog.scan_dir

        def vanishing(base, start, scope, errors, excluded):
            if base == work:
                yield from real(base, start, scope, errors, excluded)
                errors.append((scope, str(work / "files" / "late.jsonl"), "FileNotFoundError"))      # what the walk reported once the directory was gone
                subprocess.run(["git", "-C", str(self.root), "worktree", "remove", "--force", str(work)], check=True, capture_output=True)
                return
            yield from real(base, start, scope, errors, excluded)

        with patch.object(catalog, "scan_dir", vanishing):
            _, _, errors, excluded = self.scan()
        self.assertEqual([e for e in errors if str(work) in e[0] or str(work) in e[1]], [])
        self.assertEqual(excluded["worktree rimosso durante la scansione"], 1)
        self.assertEqual(self.db.execute("select count(*) from src where scope like ?", ("lavoro:" + str(work) + "%",)).fetchone()[0], 0)
        _, _, errors, excluded = self.scan([("unmounted", self.root / "unmounted")])               # a genuinely unreachable scope is still reported
        self.assertTrue([e for e in errors if e[0] == "unmounted"])
        self.assertNotIn("worktree rimosso durante la scansione", excluded)

    def test_status_compares_the_installed_public_reader_with_the_source_at_the_revision_it_describes(self):
        """2026-12-16 (ADV STRATEGY-62): the installed worker has no sibling agent_access.py, and the revision described is not always the checkout. Unknown target is not a mismatch."""
        from curator import public_reader_status, READER
        root = self.root
        def commit(text, message):
            (root / READER).parent.mkdir(parents=True, exist_ok=True)
            (root / READER).write_text(text)
            subprocess.run(["git", "-C", str(root), "add", READER], check=True)
            subprocess.run(["git", "-C", str(root), "-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "-qm", message], check=True)
            return subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()
        first = commit("reader one\n", "one")
        installed = root / "files/graph-curation/bin/public-atlas/agent_access.py"
        self.assertIsNone(public_reader_status(root, first)["installed"])                    # nothing installed: a known target, no reader
        self.assertFalse(public_reader_status(root, first)["current"])
        installed.parent.mkdir(parents=True)
        installed.write_text("reader one\n")                                                   # no sibling file anywhere: the worker's installed layout
        self.assertTrue(public_reader_status(root, first)["current"])
        second = commit("reader two\n", "two")                                                 # the revision described differs from the checkout's older one
        self.assertTrue(public_reader_status(root, first)["current"])
        self.assertFalse(public_reader_status(root, second)["current"])
        installed.write_text("reader two\n")                                                   # a changed installed file
        self.assertTrue(public_reader_status(root, second)["current"])
        installed.write_text("reader two, edited\n")
        self.assertFalse(public_reader_status(root, second)["current"])
        unknown = public_reader_status(root, "0" * 40)                                         # an unavailable target reads as unknown, separate from a mismatch
        self.assertIsNone(unknown["current"]); self.assertIsNone(unknown["intended"])

    def test_curator_proposals_require_exact_evidence_and_retire_on_source_change(self):
        self.scan()
        stamp = self.db.execute(
            "select stamp from src where path='files/note.jsonl'"
        ).fetchone()[0]
        source = dict(
            key="sample",
            scope="laboratorio",
            path="files/note.jsonl",
            stamp=stamp,
            line=1,
            excerpt=self.doc.read_text(),
        )
        edge = dict(
            key="sample",
            subject="note",
            relation="records",
            object="draft alpha",
            anchor="draft alpha",
        )
        response = dict(report="Review", reviewed=["sample"], relations=[edge])
        audit = checked(response, [source])
        labelled = review_inputs([source])
        self.assertEqual(labelled[0]["key"], "S1")
        proposal = dict(response, reviewed=["S1"], relations=[dict(edge, key="S1")])
        self.assertEqual(checked_labels(proposal, [source]), audit)
        proposal["relations"][0]["key"] = "S9"
        with self.assertRaises(ValueError):
            checked_labels(proposal, [source])

        report = self.files / "reviews"
        report.mkdir()
        (report / "one.json").write_text(json.dumps(audit))
        graph = {"nodes": {}, "edges": []}
        annotated, counts = apply_annotations(graph, self.db, report)
        self.assertEqual(len(annotated["edges"]), 1)
        self.assertEqual(counts["visibili"], 1)
        self.assertEqual(graph["edges"], [])
        edge["anchor"] = "unrecorded"
        with self.assertRaises(ValueError):
            checked(response, [source])
        self.doc.write_text("revision")
        self.scan()
        newer, counts = apply_annotations(graph, self.db, report)
        self.assertEqual(newer["edges"], [])
        self.assertEqual(counts["da_rivedere"], 1)

        self.doc.write_text(source["excerpt"] + '{"added":"later context"}\n')
        self.scan()
        priority = sample(self.db, report, per_group=1)[0]
        self.assertEqual(priority["path"], source["path"])
        self.assertIn("review_reason", priority)
        self.assertNotEqual(priority["stamp"], source["stamp"])
        revised = checked(
            dict(
                response,
                reviewed=[priority["key"]],
                relations=[dict(edge, key=priority["key"], anchor="draft alpha")],
            ),
            [priority],
        )
        (report / "two.json").write_text(json.dumps(revised))
        current, counts = apply_annotations(graph, self.db, report)
        self.assertEqual(counts, {"visibili": 1, "da_rivedere": 0})
        self.assertEqual(len(current["edges"]), 1)
        self.assertEqual(json.loads((report / "one.json").read_text()), audit)

    def test_offline_navigation_and_declared_edges(self):
        self.scan()
        output = self.files / "graph-curation/output"
        page = publish(
            self.db, self.root, output, {"nodes": {}}, {"revision": "a" * 40}
        )
        self.assertTrue(page.is_file())
        data = self.inline_catalog(page)
        self.assertFalse(any(p.read_bytes().startswith(portal.BOOTSTRAP)
                             for p in (output / "nav").glob("*.js")))
        self.assertEqual(len(data["sources"]), 3)
        pages = next(iter(data["edge_pages"].values()))
        self.assertIn("hypothesis", (output / "nav" / pages[0]).read_text())


    @staticmethod
    def inline_catalog(page):
        return json.loads(page.read_text().split("<script>window.LEGEND_CATALOG=", 1)[1]
                          .split(";</script>", 1)[0])

    def test_private_status_churn_no_extra_indexes_or_injection(self):
        self.scan()
        out = self.files / "graph-curation/output"
        attack = "</ScRiPt><script>alert(1)</script><!-- CATALOG_SCRIPT ASSET_PREFIX"
        snapshots = []
        for i in range(5):
            page = publish(self.db, self.root, out, {"nodes": {}}, {"i": i, "value": attack})
            self.assertNotIn(attack, page.read_text())
            self.assertEqual(self.inline_catalog(page)["state"], {"i": i, "value": attack})
            snapshots.append({p.name for p in (out / "nav").glob("*.js")})
        self.assertTrue(snapshots[0])
        self.assertTrue(all(x == snapshots[0] for x in snapshots))
        self.assertEqual(page.stat().st_mode & 0o777, 0o600)
        public = self.root / "public"
        page = publish(self.db, self.root, public, {"nodes": {}}, {"revision": "b" * 40},
                       public_page=public / "catalogo.html")
        name = json.loads((public / "catalogue-index.json").read_bytes())["asset"]
        payload = (public / "nav" / name).read_bytes()
        self.assertEqual(name, hashlib.sha256(payload).hexdigest() + ".js")
        self.assertTrue(payload.startswith(portal.BOOTSTRAP))
        self.assertIn('src="nav/' + name + '"', page.read_text())
        self.assertNotIn("window.LEGEND_CATALOG=", page.read_text())
        self.assertFalse((public / "nav-retired.json").exists())

    def test_expiry_runs_from_retirement_even_after_reuse(self):
        nav = self.files / "nav"
        page = self.files / "page.html"
        old = portal.asset(nav, b"window.GRAPH_CHUNK({});")
        boot = portal.asset(nav, portal.BOOTSTRAP + b'{"missing":"incomplete.js"};')
        page.write_text('<script src="nav/' + boot + '"></script>')
        for name in [old, boot]:
            os.utime(nav / name, (1, 1))
        foreign = nav / "unmanaged.js"
        foreign.write_text("external")
        start = int(time.time())
        def rotate(days, live):
            with patch("portal.time.time", return_value=start + days * 86400):
                portal.private_page(page, nav, live, portal.SCRIPT_TAG, "nav", {})
        rotate(0, set())
        rotate(6, {old})
        rotate(8, set())
        self.assertFalse((nav / boot).exists())
        rotate(15, set())
        self.assertTrue((nav / old).exists())
        rotate(16, set())
        self.assertFalse((nav / old).exists())
        self.assertTrue(foreign.exists())

    def test_crash_after_revival_cannot_reuse_stale_expiry(self):
        nav = self.files / "nav"
        page = self.files / "page.html"
        name = portal.asset(nav, b"window.GRAPH_CHUNK([]);")
        ledger = self.files / "nav-retired.json"
        ledger.write_text(json.dumps({name: 1}))
        save = portal.atomic
        def interrupted(path, data):
            save(path, data)
            if path == page:
                raise OSError("interrupted after page switch")
        with patch("portal.atomic", side_effect=interrupted), self.assertRaises(OSError):
            portal.private_page(page, nav, {name}, portal.SCRIPT_TAG, "nav", {})
        portal.private_page(page, nav, set(), portal.SCRIPT_TAG, "nav", {})
        self.assertTrue((nav / name).exists())
        self.assertGreater(json.loads(ledger.read_bytes())[name], 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
