"""ADV-424: derive per-cell-class WWOX/Wwox detection tables from saved CZ CELLxGENE WMG v2 responses.

Run (outside the repo data directory):  python3 -I build_wmg_tables.py RAW_DIR OUT_DIR
RAW_DIR holds the WMG responses (pool_mouse.json, pool_human.json, ds_*.json and *.ids.json written by the query
step, see README_REPRODUCE_ADV424.md). Nothing third-party is committed: only the derived tables.

Fields of a WMG expression_summary entry (verified internally in this window: n / pc and n / tpc reproduce
integer cell counts): n = cells with expression above 0; pc = n / cells of that class in that tissue;
tpc = n / all cells of that tissue; me = mean expression of the expressing cells (the source's log scale).
Detection fraction here = pc.  Controls: the 20-gene pool of ADV-147, qualifying when the tissue-level
detection of the control is within +-25 percent (relative) of the tissue-level detection of WWOX;
fewer than 3 qualifying controls = UNMATCHED and no low value is interpreted.
"""
import json, math, os, statistics, sys

raw, out = sys.argv[1:3]

JOBS = [
    # (file, species, tissue term, label, min cells, age/depth note)
    ("pool_mouse.json", "mouse", "UBERON:0000955", "mouse_brain_all_WMG", 1000),
    ("pool_human.json", "human", "UBERON:0000970", "human_eye_all_WMG", 1000),
    ("pool_human.json", "human", "UBERON:0000955", "human_brain_all_WMG", 1000),
    ("ds_mouse_retina_unified.json", "mouse", "UBERON:0000970", "mouse_retina_MRCA_Li2024", 100),
    ("ds_mouse_hypomap.json", "mouse", "UBERON:0000955", "mouse_hypothalamus_HypoMap_Steuernagel2022", 200),
    ("ds_human_hypomap.json", "human", "UBERON:0000955", "human_hypothalamus_HYPOMAP_Tadross2025", 200),
    ("ds_human_hbca_hypothalamus_only.json", "human", "UBERON:0000955", "human_hypothalamus_HBCA_Siletti2023", 200),
    ("ds_human_hbca_brainstem_only.json", "human", "UBERON:0000955", "human_brainstem_HBCA_Siletti2023", 200),
    ("ds_human_optic_nerve.json", "human", "UBERON:0000970", "human_optic_nerve_atlas_mixed_with_retina", 150),
    ("ds_human_retina_exact.json", "human", "UBERON:0000970", "human_retina_atlas_8datasets_adult", 1000),
]


def wilson(k, n, z=1.96):
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


rows_out = []
summary = []
for fn, sp, tissue, label, minc in JOBS:
    p = os.path.join(raw, fn)
    d = json.load(open(p))
    ids = json.load(open(p + ".ids.json"))
    es = d["expression_summary"]
    names = {}
    for t, cts in d["term_id_labels"]["cell_types"].items():
        for ct, v in cts.items():
            names.setdefault(ct, v["aggregated"]["name"])

    def ttpc(g):
        e = es[ids[g]].get(tissue, {}).get("tissue_stats", {}).get("aggregated")
        return e["tpc"] if e else None

    w = ttpc("WWOX")
    ctl = [g for g in ids if g != "WWOX" and ttpc(g) is not None and w and abs(ttpc(g) - w) <= 0.25 * w]
    matched = "MATCHED" if len(ctl) >= 3 else "UNMATCHED"
    ts = es[ids["WWOX"]][tissue]["tissue_stats"]["aggregated"]
    tissue_cells = round(ts["n"] / ts["tpc"])
    summary.append((label, sp, tissue, tissue_cells, round(ts["tpc"], 4), len(ctl), matched))
    groups = {}
    for ct, v in es[ids["WWOX"]][tissue].items():
        if ct == "tissue_stats":
            continue
        a = v["aggregated"]
        tot = round(a["n"] / a["pc"]) if a["pc"] else None
        lab = d["term_id_labels"]["cell_types"].get(tissue, {}).get(ct, {}).get("aggregated")
        if lab:
            tot = lab["total_count"]
        if tot is None or tot < minc:
            continue
        groups.setdefault((tot, a["n"]), []).append((ct, a))
    for (tot, n), lst in groups.items():
        als = sorted({names.get(ct, ct) for ct, _ in lst})
        a = lst[0][1]
        cpcs = []
        for g in ctl:
            c = es[ids[g]].get(tissue, {}).get(lst[0][0], {}).get("aggregated")
            cpcs.append(c["pc"] if c and "pc" in c else 0.0)
        med = statistics.median(cpcs) if cpcs else None
        lo, hi = wilson(n, tot)
        rows_out.append([label, sp, tissue, "|".join(als), tot, n, f"{a['pc']:.4f}", f"{lo:.4f}", f"{hi:.4f}",
                         f"{a['me']:.3f}", len(ctl), matched,
                         "" if med is None else f"{med:.4f}",
                         "" if not med else f"{a['pc'] / med:.3f}"])
rows_out.sort(key=lambda r: (r[0], -r[4]))
hdr = ["source_group", "species", "wmg_tissue_term", "class_labels_aliases", "cells_or_nuclei_in_class", "expressing",
       "detection_fraction", "wilson95_lo", "wilson95_hi", "mean_expr_of_expressing_source_log_units",
       "n_qualifying_controls", "control_match", "control_median_detection", "ratio_over_control_median"]
with open(os.path.join(out, "TABLE_WMG_CLASS_DETECTION_ADV424.tsv"), "w") as o:
    o.write("\t".join(hdr) + "\n")
    for r in rows_out:
        o.write("\t".join(str(x) for x in r) + "\n")
with open(os.path.join(out, "TABLE_WMG_SOURCE_GROUPS_ADV424.tsv"), "w") as o:
    o.write("source_group\tspecies\twmg_tissue_term\ttissue_cells_or_nuclei\ttissue_level_detection\tn_qualifying_controls\tcontrol_match\n")
    for s in summary:
        o.write("\t".join(str(x) for x in s) + "\n")
print(len(rows_out), "class rows;", len(summary), "source groups")
