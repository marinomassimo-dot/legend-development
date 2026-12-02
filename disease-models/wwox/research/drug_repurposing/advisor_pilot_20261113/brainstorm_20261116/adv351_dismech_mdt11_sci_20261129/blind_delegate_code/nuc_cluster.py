"""Nuclei: load, cluster, assign classes per nuclei_rules.md. Prints NO genotype information before labels are final."""
import gzip, io, sys
import numpy as np

GEO = "/home/desktop/.claude/jobs/b9ec2871/tmp/geo/GSE158684"
OUT = "/home/desktop/.claude/jobs/b9ec2871/tmp/blind"
STEROL = ("Hmgcr Hmgcs1 Mvd Mvk Pmvk Idi1 Fdft1 Sqle Lss Cyp51 Tm7sf2 Msmo1 Nsdhl "
          "Hsd17b7 Ebp Sc5d Dhcr7 Dhcr24 Acat2").split()


def load(prefix):
    with gzip.open(f"{GEO}/GSE158684_{prefix}_filtered_features.tsv.gz", "rt") as fh:
        feats = [l.rstrip("\n").split("\t") for l in fh]
    with gzip.open(f"{GEO}/GSE158684_{prefix}_filtered_barcodes.tsv.gz", "rt") as fh:
        bcs = [l.strip() for l in fh]
    with gzip.open(f"{GEO}/GSE158684_{prefix}_filtered_matrix.mtx.gz", "rb") as fh:
        raw = fh.read()
    lines_start = 0
    pos = 0
    hdr = []
    while True:
        e = raw.index(b"\n", pos)
        line = raw[pos:e]
        pos = e + 1
        if line.startswith(b"%"):
            continue
        ng, nc, nnz = map(int, line.split())
        break
    arr = np.fromstring(raw[pos:], dtype=np.int64, sep=" ").reshape(-1, 3)
    assert arr.shape[0] == nnz, (arr.shape, nnz)
    return feats, bcs, ng, nc, arr[:, 0] - 1, arr[:, 1] - 1, arr[:, 2]


fc, bc, ngc, ncc, rc, cc, vc = load("ctrl")
fk, bk, ngk, nck, rk, ck, vk = load("ko")
assert fc == fk and ngc == ngk
genes = np.array([f[1] for f in fc]); gid = np.array([f[0] for f in fc])
print("genes", len(genes), "dup symbols", len(genes) - len(set(genes)), "types", set(f[2] for f in fc))
rows = np.r_[rc, rk]; cols = np.r_[cc, ck + ncc]; vals = np.r_[vc, vk].astype(np.float32)
N = ncc + nck
geno = np.r_[np.zeros(ncc, int), np.ones(nck, int)]  # 0 ctrl 1 ko (NOT printed before labelling)
tot = np.bincount(cols, weights=vals, minlength=N)
print("nuclei", N, "min total umi", tot.min())
np.savez_compressed(f"{OUT}/nuc_sparse.npz", rows=rows, cols=cols, vals=vals, geno=geno, genes=genes, gid=gid,
                    barcodes=np.array(bc + bk))

# lognorm for a subset of genes
def dense_ln(gidx):
    pos = -np.ones(len(genes), int); pos[gidx] = np.arange(len(gidx))
    m = pos[rows] >= 0
    D = np.zeros((N, len(gidx)), np.float32)
    D[cols[m], pos[rows[m]]] = np.log1p(vals[m] / tot[cols[m]] * 1e4)
    return D

# detection
det = np.bincount(rows, minlength=len(genes)) / N
excl = np.isin(genes, STEROL + ["Cntn1"])
cand = np.flatnonzero((det >= 0.01) & ~excl)
D = dense_ln(cand)


def hvg(D, n):
    mean = D.mean(0); var = D.var(0)
    # dispersion z-scored within mean bins
    bins = np.quantile(mean, np.linspace(0, 1, 21)[1:-1])
    b = np.searchsorted(bins, mean)
    disp = var / (mean + 1e-9)
    z = np.zeros_like(disp)
    for k in np.unique(b):
        s = b == k
        z[s] = (disp[s] - disp[s].mean()) / (disp[s].std() + 1e-9)
    return np.argsort(-z)[:n]


def pca(X, npc):
    X = X - X.mean(0)
    sd = X.std(0) + 1e-9
    X = np.clip(X / sd, -10, 10)
    U, S, Vt = np.linalg.svd(X, full_matrices=False)
    return U[:, :npc] * S[:npc]


def kmeans(X, k, restarts, seed):
    rng = np.random.default_rng(seed)
    best, bl = np.inf, None
    for r in range(restarts):
        # k-means++
        c = [X[rng.integers(len(X))]]
        d2 = ((X - c[0]) ** 2).sum(1)
        for _ in range(1, k):
            c.append(X[rng.choice(len(X), p=d2 / d2.sum())])
            d2 = np.minimum(d2, ((X - c[-1]) ** 2).sum(1))
        C = np.array(c)
        for it in range(100):
            dist = (X ** 2).sum(1)[:, None] - 2 * X @ C.T + (C ** 2).sum(1)[None]
            lab = dist.argmin(1)
            Cn = np.array([X[lab == j].mean(0) if (lab == j).any() else C[j] for j in range(k)])
            if np.allclose(Cn, C):
                break
            C = Cn
        inertia = dist[np.arange(len(X)), lab].sum()
        if inertia < best:
            best, bl = inertia, lab.copy()
    return bl


PANELS = {
    "ExN": "Slc17a7 Slc17a6 Neurod6 Neurod2 Satb2 Camk2a Prox1".split(),
    "InN": "Gad1 Gad2 Slc32a1".split(),
    "Astro": "Aqp4 Aldh1l1 Gja1 Slc1a2 Slc1a3 Agt".split(),
    "OLlineage": "Sox10 Olig1 Olig2 Plp1".split(),
    "Micro": "Csf1r Cx3cr1 P2ry12 C1qa C1qb Ctss".split(),
    "Vasc": "Cldn5 Flt1 Pecam1 Pdgfrb Rgs5".split(),
}
OLP = {
    "OPC": "Pdgfra Cspg4 Pcdh15 Vcan".split(),
    "COP_NFOL": "Bcas1 Enpp6 Gpr17 Tcf7l2 Itpr2".split(),
    "MOL": "Mog Mobp Opalin Mag Mal Cldn11".split(),
}
allmark = sorted({g for p in list(PANELS.values()) + list(OLP.values()) for g in p})
gpos = {g: np.flatnonzero(genes == g) for g in allmark}
print("markers missing/duplicated:", [(g, len(v)) for g, v in gpos.items() if len(v) != 1])
M = dense_ln(np.array([gpos[g][0] for g in allmark])); mi = {g: i for i, g in enumerate(allmark)}

hv = hvg(D, 2000)
P = pca(D[:, hv], 20)
lab = kmeans(P, 30, 10, 1)
K = lab.max() + 1


def score_clusters(labels, K, panels, thr):
    cm = np.array([M[labels == j].mean(0) if (labels == j).any() else np.zeros(M.shape[1]) for j in range(K)])
    scal = cm / (cm.max(0) + 1e-9)
    sc = {c: np.mean([scal[:, mi[g]] for g in gs], axis=0) for c, gs in panels.items()}
    names = list(panels)
    S = np.array([sc[c] for c in names]).T
    cls = [names[i] if S[j, i] >= thr else "unassigned" for j, i in enumerate(S.argmax(1))]
    return cls, S, names

cls, S, names = score_clusters(lab, K, PANELS, 0.30)
print("cluster -> class (size, scores):")
for j in range(K):
    print(j, int((lab == j).sum()), cls[j], np.round(S[j], 2))
major = np.array([cls[l] for l in lab], dtype=object)

# OL sub-split
ol = np.flatnonzero(major == "OLlineage")
print("OL lineage nuclei", len(ol))
sub = np.array(["" for _ in range(N)], dtype=object)
if len(ol) > 100:
    cand2 = np.flatnonzero((np.bincount(rows[np.isin(cols, ol)], minlength=len(genes)) / len(ol) >= 0.02) & ~excl)
    Dol = dense_ln(cand2)[ol]
    hv2 = hvg(Dol, 1500)
    P2 = pca(Dol[:, hv2], 10)
    lab2 = kmeans(P2, 8, 10, 2)
    Mol = M[ol]
    cm = np.array([Mol[lab2 == j].mean(0) for j in range(8)])
    scal = cm / (cm.max(0) + 1e-9)
    names2 = list(OLP)
    S2 = np.array([[np.mean([scal[j, mi[g]] for g in OLP[c]]) for c in names2] for j in range(8)])
    print("OL subclusters:")
    for j in range(8):
        print(j, int((lab2 == j).sum()), names2[S2[j].argmax()], np.round(S2[j], 2))
    for j in range(8):
        sub[ol[lab2 == j]] = names2[S2[j].argmax()]
final = np.where(major == "OLlineage", sub, major)

# secondary per-nucleus rule
names_all = ["ExN", "InN", "Astro", "OLlineage", "Micro", "Vasc"]
SC = np.array([M[:, [mi[g] for g in PANELS[c]]].mean(1) for c in names_all]).T
pn = np.array([names_all[i] if SC[n, i] > 0 else "unassigned" for n, i in enumerate(SC.argmax(1))], dtype=object)
olp = np.array([M[:, [mi[g] for g in OLP[c]]].mean(1) for c in OLP]).T
pn2 = pn.copy()
isol = pn == "OLlineage"
pn2[isol] = [list(OLP)[i] if olp[n, i] > 0 else "OL_unspecified" for n, i in zip(np.flatnonzero(isol), olp[isol].argmax(1))]
np.savez(f"{OUT}/nuc_labels.npz", cluster=lab, major=major.astype(str), final=final.astype(str), pernuc=pn2.astype(str), geno=geno)
print("saved labels; classes:", sorted(set(final)))
