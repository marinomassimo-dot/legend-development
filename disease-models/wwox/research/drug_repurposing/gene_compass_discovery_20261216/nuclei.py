"""Public pharmacology subset only. No cells treated as independent animals."""

import gzip
import sys
from pathlib import Path

import numpy as np

from inputs import metadata
from project import write

MARKERS = {
    "exc": "Slc17a7 Camk2a Satb2",
    "inh": "Gad1 Gad2 Slc32a1",
    "astro": "Aqp4 Aldh1l1 Slc1a2",
    "microglia": "Cx3cr1 P2ry12 Csf1r",
    "OPC": "Pdgfra Cspg4 Cspg5 Pcdh15",
    "COP": "Gpr17 Neu4 Bmp4 Vcan",
    "NFOL": "Tcf7l2 Itpr2 Enpp6 Bcas1 Tmem2 Fyn Casr",
    "MFOL": "Mal Mog Opalin Serinc5 Mag",
    "MOL": "Klk6 Apod Pmp22 Slc5a11 Ermn Hapln2",
    "vascular": "Cldn5 Flt1 Kdr Pdgfrb",
    "other": "Ttr Foxj1",
}
ALTERNATE = MARKERS | {
    "microglia": "Sall1 Fcrls Siglech Hexb",
    "astro": "Glul Slc1a3 Aldoc",
    "inh": "Slc6a1 Lhx6 Dlx1 Dlx2",
    "exc": "Slc17a7 Rbfox3 Tbr1",
}
CLASSES = ["microglia", "astro", "inh", "exc"]


def tdi_rows(src):
    rows = metadata(src / "GSE334405_series_matrix.txt.gz")
    selected = [r for r in rows if r.get("treatment") in ("Ctrl", "TDI")]
    assert len(selected) == 16
    for r in selected:
        assert r["tissue"] == "hippocampus"
        r["group"] = ("M" if "+/-" in r["genotype"] else "W") + str(int(r["treatment"] == "TDI"))
    assert len(set(r["geo_accession"] for r in selected)) == 16
    return selected


def matrix(src, meta):
    def file(i):
        return gzip.open(src / meta["supplementary_file_" + str(i)].split("/")[-1], "rt")

    with file(1) as f:
        n = sum(1 for _ in f)
    with file(2) as f:
        genes = [r.split("\t")[1] for r in f]
    with file(3) as f:
        dims = [int(x) for x in next(l for l in f if not l.startswith("%")).split()]
        assert dims[:2] == [len(genes), n]
        # Bound peak memory. A single sample is processed at a time.
        a = np.empty((dims[2], 3), dtype=np.int32)
        offset = 0
        tail = ""
        while buf := f.read(8 * 1024 * 1024):
            chunk, _, tail = (tail + buf).rpartition("\n")
            part = np.fromstring(chunk, dtype=np.int32, sep=" ").reshape(-1, 3)
            a[offset : offset + len(part)] = part
            offset += len(part)
        assert not tail.strip() and offset == len(a)
    a[:, :2] -= 1
    assert a.min() >= 0 and a[:, 0].max() < len(genes) and a[:, 1].max() < n
    row, col, val = a.T
    depth = np.bincount(col, weights=val, minlength=n)
    return genes, depth, row, col, val


def classify(genes, depth, row, col, val):
    n = len(depth)
    index = {g: i for i, g in enumerate(genes)}
    wanted = sorted(set(x for m in (MARKERS, ALTERNATE) for gs in m.values() for x in gs.split()))
    loc = [index[g] for g in wanted if g in index]
    mask = np.isin(row, loc, kind="table")
    r, c, w = row[mask], col[mask], val[mask]
    hot = {}
    for k in loc:
        take = r == k
        hot[genes[k]] = np.log2(
            1 + np.bincount(c[take], weights=w[take], minlength=n) * 1e6 / depth.clip(1)
        )
    # Fixed positive marker support and margin. No scale estimated on treated responses.
    yield "all", depth >= 500
    for method, sets, cut, margin in [
        ("broad", MARKERS, 500, 0),
        ("strict", MARKERS, 1000, 1),
        ("alternate", ALTERNATE, 500, 0),
    ]:
        keys = list(sets)
        x = np.stack(
            [np.mean([hot[g] for g in gs.split() if g in hot], axis=0) for gs in sets.values()]
        )
        assert np.isfinite(x).all()
        best = x.argmax(0)
        high = np.sort(x, axis=0)[-2:]
        valid = (depth >= cut) & (high[1] > 0) & (high[1] - high[0] > margin)
        for group in CLASSES:
            yield method + "_" + group, valid & (best == keys.index(group))


def collect(src, out):
    info = []
    out.mkdir(exist_ok=True, parents=True)
    for r in tdi_rows(src):
        gsm = r["geo_accession"]
        print(gsm, r["group"], flush=True)
        genes, depth, row, col, val = matrix(src, r)
        bulk = {}
        for group, mask in classify(genes, depth, row, col, val):
            select = mask[col]
            y = np.bincount(row[select], weights=val[select], minlength=len(genes))
            assert y.sum() == depth[mask].sum()
            bulk[group] = y.astype(np.int64)
            info.append(
                dict(
                    gsm=gsm,
                    arm=r["group"],
                    age=r["age"],
                    sex=r["Sex"],
                    subset=group,
                    total=len(depth),
                    assigned=int(mask.sum()),
                    umis=int(y.sum()),
                )
            )
        np.savez_compressed(out / (gsm + ".npz"), symbols=np.asarray(genes), **bulk)
        del row, col, val
    write(out, "pseudobulk", info)


if __name__ == "__main__":
    collect(*map(Path, sys.argv[1:]))
