"""ADV-608 step 2 (input): per-gene iBAQ of the pre-registered protein classes from the two held MaxQuant outputs of PRIDE
PXD001250 (Sharma 2015, mouse). Usage: python3 -I extract_class_ibaq_adv608.py <download_dir> <out_tsv>
<download_dir> holds cultured.zip and singleshot.zip (sha256 as in pdk_protein_it50_20261207/SHA256SUMS_IT44Q05.txt).
Rows: Reverse, contaminant and site-only protein groups are dropped. A gene is the FIRST symbol of "Gene names"; when
several protein groups carry the same first symbol the one with the largest summed iBAQ over the kept samples is used
(no summing across groups). Output (not committed: third-party derived table): gene, then per group the median iBAQ
and the number of replicates with iBAQ > 0.
"""
import io
import re
import statistics
import sys
import zipfile

if len(sys.argv) != 3:
    print(__doc__)
    raise SystemExit(0)

KEEP = {
    "cultured": ["cortical neurons div15", "Astrocytes", "mature Oligodendrocytes", "adult microglia"],
    "single": ["CGNeurons", "Astrocytes", "Oligodendrocytes div04", "adult Microglia",
               "Brain Neurons", "Brain Astrocytes", "Brain Oligodendrocytes", "Brain Microglia"],
}
ZIPS = {"cultured": "cultured.zip", "single": "singleshot.zip"}


def num(text):
    try:
        v = float(text)
    except ValueError:
        return 0.0
    return v if v == v else 0.0


def read(path, groups):
    with zipfile.ZipFile(path) as archive:
        with archive.open("proteinGroups.txt") as raw:
            lines = io.TextIOWrapper(raw, encoding="utf-8", errors="replace", newline="")
            header = lines.readline().rstrip("\r\n").split("\t")
            col = {n: i for i, n in enumerate(header)}
            samples = [n[5:] for n in header if n.startswith("iBAQ ")]
            want = {}
            for s in samples:
                g = re.sub(r" \d+$", "", s)
                if g in groups:
                    want.setdefault(g, []).append(s)
            missing = [g for g in groups if g not in want]
            assert not missing, missing
            best = {}
            for line in lines:
                row = line.rstrip("\r\n").split("\t")
                if any(row[col[f]] == "+" for f in ("Reverse", "Potential contaminant", "Contaminant", "Only identified by site") if f in col):
                    continue
                names = row[col["Gene names"]].split(";")
                if not names or not names[0].strip():
                    continue
                gene = names[0].strip()
                vals = {g: [num(row[col["iBAQ " + s]]) for s in members] for g, members in want.items()}
                total = sum(sum(v) for v in vals.values())
                if gene not in best or total > best[gene][0]:
                    best[gene] = (total, vals)
    return want, best


def main(download_dir, out):
    tables = {}
    for key, fn in ZIPS.items():
        want, best = read(download_dir.rstrip("/") + "/" + fn, KEEP[key])
        print(key, {g: len(m) for g, m in want.items()}, "genes", len(best))
        tables[key] = best
    genes = sorted(set(tables["cultured"]) | set(tables["single"]))
    head = ["gene"]
    for key in ("cultured", "single"):
        for g in KEEP[key]:
            head += [f"{key}|{g}|median_ibaq", f"{key}|{g}|n_pos"]
    with open(out, "w") as fh:
        fh.write("\t".join(head) + "\n")
        for gene in genes:
            row = [gene]
            for key in ("cultured", "single"):
                best = tables[key].get(gene)
                for g in KEEP[key]:
                    if best is None:
                        row += ["NA", "NA"]
                    else:
                        v = best[1][g]
                        row += ["%.1f" % statistics.median(v), str(sum(1 for x in v if x > 0))]
            fh.write("\t".join(row) + "\n")
    print("wrote", len(genes), "genes")


main(sys.argv[1], sys.argv[2])
