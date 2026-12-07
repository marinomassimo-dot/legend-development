#!/usr/bin/env python3
"""Extract the pre-registered genes from the two MaxQuant outputs of PRIDE PXD001250.

Usage: python3 -I extract_it44q05.py <download_dir> <out_dir>
<download_dir> holds cultured.zip (search_v3_CulturedCellTypes.zip) and singleshot.zip
(search_v2_SingleShot_Matched_To_Library.zip); neither is committed (checksums in SHA256SUMS).
Rules applied are those of PREREG_IT44Q05_IT_20261207.md.
"""
import io
import os
import re
import statistics
import sys
import zipfile

GENES = ["Pdk1", "Pdk2", "Pdk3", "Pdk4", "Pdp1", "Pdp2", "Kcnq2", "Kcnq3", "Kcnq5",
         "Kcnj2", "Kcnj12", "Kcnj4", "Kcnj14", "Wwox",
         "Pdha1", "Snap25", "Aldh1l1", "Mbp", "Aif1", "Kcnj10"]


def num(text):
    try:
        value = float(text)
    except ValueError:
        return 0.0
    return value if value == value else 0.0


def read(path, label):
    """Return {gene: [(row_id, majority_ids, {sample: (lfq, ibaq, msms, razor_unique)})]}."""
    found = {g: [] for g in GENES}
    wanted = {g.lower(): g for g in GENES}
    with zipfile.ZipFile(path) as archive:
        with archive.open("proteinGroups.txt") as raw:
            lines = io.TextIOWrapper(raw, encoding="utf-8", errors="replace", newline="")
            header = lines.readline().rstrip("\r\n").split("\t")
            col = {name: i for i, name in enumerate(header)}
            samples = [n[5:] for n in header if n.startswith("iBAQ ")]
            for line in lines:
                row = line.rstrip("\r\n").split("\t")
                if any(row[col[f]] == "+" for f in ("Reverse", "Contaminant", "Potential contaminant", "Only identified by site") if f in col):
                    continue
                names = {x.strip().lower() for x in row[col["Gene names"]].split(";")}
                for key in names & set(wanted):
                    values = {}
                    for s in samples:
                        values[s] = tuple(
                            num(row[col[p + s]]) if p + s in col else 0.0
                            for p in ("LFQ intensity ", "iBAQ ", "MS/MS Count ", "Razor + unique peptides "))
                    found[wanted[key]].append((row[col["id"]], row[col["Majority protein IDs"]], values))
    return samples, found


def group_of(sample):
    return re.sub(r" \d+$", "", sample)


def main(download_dir, out_dir):
    long_rows = ["search\tgene\tprotein_group_id\tmajority_protein_ids\tsample\tlfq\tibaq\tmsms_count\trazor_unique_peptides"]
    summary = ["search\tgene\tprotein_group_id\tgroup\tn\tn_lfq_pos\tmedian_lfq_of_pos\tn_ibaq_pos\tmedian_ibaq_of_pos\tn_with_msms\tcall"]
    for label, name in (("cultured_fractionated", "cultured.zip"), ("single_run", "singleshot.zip")):
        samples, found = read(os.path.join(download_dir, name), label)
        groups = {}
        for s in samples:
            groups.setdefault(group_of(s), []).append(s)
        for gene in GENES:
            if not found[gene]:
                summary.append(f"{label}\t{gene}\t-\t(all)\t-\t-\t-\t-\t-\t-\tno protein group")
            for row_id, ids, values in found[gene]:
                for s in samples:
                    lfq, ibaq, msms, pep = values[s]
                    long_rows.append(f"{label}\t{gene}\t{row_id}\t{ids}\t{s}\t{lfq:.0f}\t{ibaq:.0f}\t{msms:.0f}\t{pep:.0f}")
                for group, members in groups.items():
                    lfqs = [values[s][0] for s in members if values[s][0] > 0]
                    ibaqs = [values[s][1] for s in members if values[s][1] > 0]
                    own = sum(1 for s in members if values[s][2] > 0)
                    # Rule 1 reads LFQ; rule 3 flags groups with no MS/MS of their own.
                    need = 2 if len(members) == 3 else (len(members) // 2 + 1)
                    if len(lfqs) >= need:
                        call = "quantified" if own else "matched only"
                    elif lfqs:
                        call = "ambiguous"
                    else:
                        call = "not quantified"
                    med = lambda v: f"{statistics.median(v):.3g}" if v else "-"
                    summary.append(f"{label}\t{gene}\t{row_id}\t{group}\t{len(members)}\t{len(lfqs)}\t{med(lfqs)}\t{len(ibaqs)}\t{med(ibaqs)}\t{own}\t{call}")
    with open(os.path.join(out_dir, "values_per_sample.tsv"), "w") as handle:
        handle.write("\n".join(long_rows) + "\n")
    with open(os.path.join(out_dir, "calls_per_group.tsv"), "w") as handle:
        handle.write("\n".join(summary) + "\n")
    print(len(long_rows) - 1, "sample rows;", len(summary) - 1, "group calls")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
