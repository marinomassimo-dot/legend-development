"""ADV-541: independent recompute (own code, not the dossier's p47t_analysis/holdout) of the adult hippocampus contrast behind the riboflavin card's first sentence
('The RNA signal failed independent adult transfer'), and of the juvenile mouse bulk files behind the 'discovery' signal.
Adult: GSE215425 processed counts, HPC columns only (5 WT, 5 P47T; sexes F/M), log2(1 + 1e6*count/library total over all genes), delta = mean(P47T) - mean(WT),
reported per sex and as the mean of the two sex deltas. Juvenile: the two TPM tables, log2(1+TPM), mean(KO or mutant) - mean(WT), plain, with the group sizes printed.
usage: recompute_flavin_adult.py <files dir>   (read-only)"""
import gzip, csv, sys, hashlib
import numpy as np
from pathlib import Path
files = Path(sys.argv[1])
GENES = ["Slc52a2", "Rfk", "Flad1", "Slc25a32"]
src = files / "deepening_downloads/gse215425/GSE215425_processed_data.csv.gz"
print("sha256", hashlib.sha256(src.read_bytes()).hexdigest())
with gzip.open(src, "rt") as f:
    r = csv.reader(f, delimiter="\t")
    lab = next(r)
    idx = [i for i, l in enumerate(lab) if l.startswith("HPC_")]
    names = [lab[i] for i in idx]
    tot = np.zeros(len(idx)); cnt = {}
    for row in r:
        v = np.array([int(row[i]) for i in idx]); tot += v
        if row[1] in GENES:
            cnt[row[1]] = cnt.get(row[1], 0) + v
print("HPC libraries", names)
geno = np.array(["P47T" if "P47T" in n else "WT" for n in names]); sex = np.array([n.split("_")[-1][0] for n in names])
print("group sizes", {(g, s): int(((geno == g) & (sex == s)).sum()) for g in ("WT", "P47T") for s in "FM"})
for g in GENES:
    y = np.log2(1 + 1e6 * cnt[g] / tot)
    d = {s: y[(geno == "P47T") & (sex == s)].mean() - y[(geno == "WT") & (sex == s)].mean() for s in "FM"}
    print(f"ADULT HPC {g}: F {d['F']:+.3f}  M {d['M']:+.3f}  mean-of-sexes {np.mean(list(d.values())):+.3f}  raw counts WT {cnt[g][geno=='WT'].tolist()} P47T {cnt[g][geno=='P47T'].tolist()}")
for acc, fn in (("GSE158682 (neuronal Del cortex, juvenile)", "GSE158682_Wwox_neuronal_Del_Cortex_RNA_TPM_Table.txt.gz"),
                ("GSE158681 (Wwox mutant hippocampus, juvenile)", "GSE158681_Wwox_mutant_Hippo_RNA_TPM_Table.txt.gz")):
    p = files / "deepening_downloads" / fn
    cand = p if p.exists() else next(files.rglob(fn), None)
    if cand is None:
        print(acc, "file not found"); continue
    with gzip.open(cand, "rt") as f:
        r = csv.reader(f, delimiter="\t"); lab = next(r)
        print(acc, "header", lab[:14])
        rows = {}
        for row in r:
            for cell in row[:3]:
                if cell.lower() in [g.lower() for g in GENES]:
                    rows[cell.lower()] = row
        for g in GENES:
            if g.lower() not in rows:
                print("  ", g, "not in table"); continue
            row = rows[g.lower()]
            vals = {}
            for l, v in zip(lab, row):
                try: vals[l] = float(v)
                except ValueError: pass
            print("  ", g, {k: round(v, 2) for k, v in vals.items()})
