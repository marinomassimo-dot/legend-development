"""Small public dossier comparison, without constructing the full Atlas."""
import json
from pathlib import Path
import unittest

import consultation
from map_assets import record
import memory_conflicts as mc


class Conflicts(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).resolve().parents[2]
        nodes = {}
        for name in ("protection_activation_recovery/par-ph176",
                     "vesicle_recovery_20261230/vesicle-transmitter"):
            path = root / "disease-models/wwox/research" / (name + ".finding.json")
            card = json.loads(path.read_text(encoding="utf-8"))
            source = path.with_name(card["source"])
            key = "finding:" + card["id"]
            details = {k: card[k] for k in ("source_blob", "evidence_sets", "reading_depth")}
            details["phase_mentions"] = mc.extract(source.read_text(encoding="utf-8"))
            nodes[key] = dict(id=key, kind="classified finding", label=card["id"],
                              path=source.relative_to(root).as_posix(), line=card["line"], details=details)
        self.graph = consultation.attach(dict(nodes=nodes, edges=[]))
        self.records = {k: record(n, "r", extended=True) for k, n in nodes.items()}

    def query(self, q="", node="PMID:20418874", **kwargs):
        return consultation.consult(self.records, "r", "conflicts", node, q, **kwargs)

    def test_two_sources_three_pairs(self):
        result = self.query("Fig. 5c")
        self.assertEqual(result["total"], 3)
        rows = {(Path(r["path"]).name, r["line"], r["phase"]): r for r in result["items"]}
        for key, counts in [(("route176.md", 64, "after"), [10, 5]), (("v5.md", 15, "after"), [6, 5]),
                            (("v5.md", 15, "during"), [10, 6])]:
            self.assertEqual(rows[key]["denominator"], counts)
            self.assertEqual(rows[key]["discrepancy"], key[-1] == "after")
            self.assertEqual(rows[key]["verification"], "denominator unverified")
            self.assertEqual(rows[key]["panel_status"], {"3E": "cited", "5C": "cited"})
        self.assertEqual(self.query("during")["items"][0]["unit"], "unspecified")
        self.assertEqual(self.query("5C during 10/5")["total"], 0)

    def test_filter_and_page_after_grouping(self):
        result = self.query("fig5c post train", "finding:vesicle-transmitter", limit=1, offset=1)
        self.assertEqual((result["total"], result["offset"], result["omitted"]), (2, 1, 1))
        narrow = self.query("PMID:20418874 5c 10/5", "")
        self.assertEqual(narrow["total"], 1)
        for page in (result, narrow):
            self.assertEqual(page["items"][0]["reported_pairs"], [[6, 5], [10, 5]])
        self.assertEqual(self.query("5c", "PMID:20691264")["total"], 0)
        self.assertEqual(self.query("5d")["total"], 0)
        self.assertNotEqual(self.query("5d")["reason"], self.query("", "PMID:20691264")["reason"])

    def test_receipt_is_not_count_verification(self):
        c = self.records["finding:par-ph176"]["consultation"]
        c["locators"] = [dict(pmid="20418874", line=1, status="receipt mention"),
                         dict(id="PMID:20418874:fig", matched_panel="5C", status="verified", receipt=True)]
        row = self.query("route176")["items"][0]
        self.assertEqual(row["receipt_lines"], [1])
        self.assertEqual(row["panel_status"], {"3E": "cited", "5C": "verified"})
        self.assertEqual(row["verification"], "denominator unverified")
        self.assertEqual(self.query("v5 after")["items"][0]["panel_status"]["5C"], "cited")

    def test_only_linked_comparable_units(self):
        node = self.graph["nodes"]["finding:par-ph176"]
        node["details"]["phase_mentions"][0]["unit"] = "mice"
        consultation.attach(self.graph)
        rows = mc.conflicts(self.graph["nodes"], "", "", 0, 6)["items"]
        self.assertEqual(len(rows), 3)
        self.assertFalse(any(r["discrepancy"] for r in rows))
        node["details"]["evidence_sets"] = []
        consultation.attach(self.graph)
        self.assertEqual(mc.conflicts(self.graph["nodes"], "", "", 0, 6)["total"], 2)

    def test_ambiguous_or_unbound(self):
        head = "PMID 20418874, Fig. 5c"
        for tail in (". Figure 7b. Post-train 8 and 5 cells.", ". During-train groups (8 and 5 ms).",
                     "–e. Post-train 8 and 5 cells.", ". During and post-train n=10.",
                     ". PMID 20691264 post-train 8 and 5 cells.", ". Post-train 8 and 5 percent.",
                     ". During the train and post-train 8 and 5 cells."):
            self.assertEqual(mc.extract(head + tail), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
