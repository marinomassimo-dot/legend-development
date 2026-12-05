"""ADV-500 own recompute of the cross-preparation WWOX contrasts for lactate-handling genes.

usage: python3 -I recompute_bulk_contrasts.py FILES_DIR OUT_TSV
FILES_DIR is the `files/` folder holding geo/GSE156243, geo/GSE158682, geo/GSE158681 and
reference_ensembl_r92 (public GEO matrices and the public Ensembl r92 mouse cDNA headers).
Written independently of the round's code: transcripts are summed to genes with the cDNA header
gene_symbol, values are log2(1 + x) per library, the contrast is mean(KO) - mean(WT).
Prints the sha-256 of each input and the contrast with the leave-one-library-out range.
"""
import gzip, hashlib, math, re, sys
from pathlib import Path

files = Path(sys.argv[1]); out = Path(sys.argv[2])
GENES = ["Ldha", "Ldhb", "Slc16a1", "Slc16a7", "Slc16a3", "Atf4"]

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

# transcript -> symbol (mouse)
t2s = {}
fa = next((files / "reference_ensembl_r92").glob("*.fa.gz"))
with gzip.open(fa, "rt") as f:
    for line in f:
        if line.startswith(">"):
            tid = line[1:].split()[0].split(".")[0]
            m = re.search(r"gene_symbol:(\S+)", line)
            if m:
                t2s[tid] = m.group(1)

def load(path, symbols, mouse):
    with gzip.open(path, "rt") as f:
        header = f.readline().rstrip("\n").split("\t")
        if mouse:
            cols = header[3:]
            acc = {s: [0.0] * len(cols) for s in symbols}
            for line in f:
                p = line.rstrip("\n").split("\t")
                sym = t2s.get(p[0].split(".")[0])
                if sym in acc:
                    for i, v in enumerate(p[3:]):
                        acc[sym][i] += float(v)
            return cols, acc
        cols = header[1:]
        want = {s.upper(): s for s in symbols}
        acc = {}
        totals = [0.0] * len(cols)
        for line in f:
            p = line.rstrip("\n").split("\t")
            vals = [float(v) for v in p[1:]]
            totals = [t + v for t, v in zip(totals, vals)]
            if p[0] in want:
                acc[want[p[0]]] = vals
        # human counts are put on a counts-per-million scale per library (total of all genes)
        acc = {g: [1e6 * v / t for v, t in zip(vals, totals)] for g, vals in acc.items()}
        return cols, acc

MODELS = [
    ("human_organoid", "GSE156243", "*count_table.txt.gz", False, "cwt", "cko"),
    ("mouse_cortex", "GSE158682", "*TPM_Table.txt.gz", True, "CRTX_S_Ctrl_", "CRTX_S_KO_"),
    ("mouse_hippocampus", "GSE158681", "*TPM_Table.txt.gz", True, "S_Ctrl_", "S_KO_"),
]
rows = []
for model, acc_id, pat, mouse, wtp, kop in MODELS:
    path, = (files / "geo" / acc_id).glob(pat)
    print(model, acc_id, path.name, sha(path))
    cols, acc = load(path, GENES, mouse)
    wt = [i for i, c in enumerate(cols) if c.startswith(wtp)]
    ko = [i for i, c in enumerate(cols) if c.startswith(kop)]
    series = {g: [math.log2(1 + v) for v in acc[g]] for g in GENES}
    series["LDHA_over_LDHB"] = [a - b for a, b in zip(series["Ldha"], series["Ldhb"])]
    for g, y in series.items():
        def eff(skip=None):
            k = [y[i] for i in ko if i != skip]; w = [y[i] for i in wt if i != skip]
            return sum(k) / len(k) - sum(w) / len(w)
        om = [eff(i) for i in wt + ko]
        rows.append((model, acc_id, g.upper(), len(wt), len(ko), eff(), min(om), max(om)))
out.write_text("model\taccession\tfeature\tWT_libraries\tKO_libraries\tKO_minus_WT_log2\tleave_one_out_min\tleave_one_out_max\n" +
               "\n".join("\t".join(str(round(x, 3)) if isinstance(x, float) else str(x) for x in r) for r in rows) + "\n")
for r in rows:
    print(*[round(x, 3) if isinstance(x, float) else x for x in r])
