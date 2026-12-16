"""One pool per genotype. Challenge transfer to hippocampus without counting nuclei as donors."""

from pathlib import Path
import sys
import numpy as np
from project import checked, write
from replay import assigned_nuclei, totals, standardized
from bulk_lineage import AXES

STATE = AXES["late"].split()
LINE = AXES["lineage"].split()
GENES = STATE + LINE


def axes(x):
    st = np.log2(1 + x[: len(STATE)]).mean()
    ln = np.log2(1 + x[len(STATE) :]).mean()
    return dict(state=st, lineage=ln, residual=st - ln)


def run(files, out):
    for i in range(8, 14):
        checked(i, files / "geo/GSE158684")
    wanted = [g.capitalize() for g in GENES]
    total = totals(files, wanted)
    summaries = []
    entries = []
    mix = []
    for rule, omit in [("disjoint", ("Mal", "Opalin", "Klk6", "Ermn")), ("original", ())]:
        parts = {
            (a, c): (d, v)
            for a, c, d, v in assigned_nuclei(files, [], [], wanted, exclude_markers=omit)
        }
        classes = [c for a, c in parts if a == "ctrl"]
        assert len(classes) == 9

        def add(group, values, sparse):
            result = list(map(axes, values))
            summaries.append(
                dict(
                    assignment=rule,
                    group=group,
                    unsupported=",".join(sorted(sparse)) or "-",
                    **{
                        prefix + "_" + k: v
                        for row, prefix in zip(result, ["ctrl", "ko"])
                        for k, v in row.items()
                    },
                    **{"delta_" + k: result[1][k] - result[0][k] for k in result[0]},
                )
            )

        using = []
        sparse = set()
        for c in ("MFOL", "MOL"):
            by_gene = []
            rare = set()
            for g in wanted:
                d, v = zip(*(parts[a, c] for a in ("ctrl", "ko")))
                pair = [(d[i], v[i][g]) for i in range(2)]
                overlap, r, k = standardized(*pair)
                npos = [int((arr > 0).sum()) for _, arr in pair]
                invalid = min(npos) < 10 or overlap < 20
                if invalid:
                    rare.add(g.upper())
                assert overlap > 0
                entries.append(
                    dict(
                        assignment=rule,
                        group=c,
                        gene=g.upper(),
                        ctrl_n=len(d[0]),
                        ko_n=len(d[1]),
                        ctrl_detected=npos[0],
                        ko_detected=npos[1],
                        overlap=overlap,
                        ctrl_adjusted_cpm=r,
                        ko_adjusted_cpm=k,
                        sparse=int(invalid),
                    )
                )
                by_gene.append([r, k])
            mat = np.array(by_gene).T
            add(c + "_standardized", mat, rare)
            using.append(mat)
            sparse.update(rare)
        add("both_equal", np.mean(using, axis=0), sparse)
        blocks = []
        for a in ("ctrl", "ko"):
            size, raw = total[a]
            depth = np.array([parts[a, c][0].sum() for c in classes])
            count = np.array([[parts[a, c][1][g].sum() for g in wanted] for c in classes])
            depth = np.append(depth, size - depth.sum())
            count = np.vstack([count, np.array([raw[g] for g in wanted]) - count.sum(0)])
            assert depth.min() > 0 and count.min() >= 0
            blocks.append((depth / size, 1e6 * count / depth[:, None]))
        (a, x), (b, y) = blocks
        ref, mut = a @ x, b @ y
        add("all_retained", [ref, mut], [])
        within = ((a + b) / 2) @ (y - x)
        composition = ((x + y) / 2).T @ (b - a)
        assert np.allclose(within + composition, mut - ref)
        for g, i in zip(GENES, range(len(GENES))):
            mix.append(
                dict(
                    assignment=rule,
                    gene=g,
                    ctrl_cpm=ref[i],
                    ko_cpm=mut[i],
                    delta=mut[i] - ref[i],
                    within=within[i],
                    mixture=composition[i],
                )
            )
    for label, rows in [
        ("nuclear_gene", entries),
        ("nuclear_summary", summaries),
        ("nuclear_mixture", mix),
    ]:
        write(out, label, rows)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
