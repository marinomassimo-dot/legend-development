"""Distinguish late parent response from matched metabolite exposure."""

import csv
import gzip
from collections import defaultdict
from pathlib import Path
import sys
import numpy as np
from neural_drugs import MONITOR
from project import MODULES, assess, disease, normalized, write


def run(files, src, folder):
    folder.mkdir(exist_ok=True, parents=True)
    records = defaultdict(list)
    refs = disease(files, 2)
    for t in ["4h", "24h"]:
        for substance, control in [
            ("DMF", "MMF"),
            ("DMF", "DMSO"),
            ("MMF", "DMSO"),
            ("DMSO", "EtOH"),
        ]:
            with gzip.open(
                src / f"GSE274435_DESeq2_results_{substance}_vs_{control}_t{t}_W_basal.tsv.gz", "rt"
            ) as fp:
                rd = csv.DictReader(fp, delimiter="\t")
                groups = [[f"{k}_{t}_{i}" for i in [1, 2, 3]] for k in [control, substance]]
                assert set(rd.fieldnames[13:-1]) == set(sum(groups, []))
                bins = defaultdict(list)
                for r in rd:
                    gene = r["symbol"].upper()
                    if gene not in ("", "NA", "-") and all(
                        r[k] not in ("NA", "") for k in sum(groups, [])
                    ):
                        bins[gene].append(r)
            table = {g: p[0] for g, p in bins.items() if len(p) == 1}
            data = {g: np.array([r[n] for n in sum(groups, [])], float) for g, r in table.items()}
            arms = [[0, 1, 2], [3, 4, 5]]
            idx, x = normalized(data, "normalized", arms)
            tag = dict(
                study="GSE274435",
                drug=substance,
                cell="primary_hippocampal",
                time=t,
                control=control,
                context="hip",
                norm="normalized",
            )
            assess(idx, x, arms, "hip", refs, tag, records, paired=True)
            diff = x[:, 3:] - x[:, :3]
            for label, genes in [(g, [g]) for g in MONITOR] + [
                (k, v.split()) for k, v in MODULES.items()
            ]:
                used = [g for g in genes if g in idx]
                if not used or len(used) * 2 < len(genes):
                    continue
                estimates = diff[[idx[g] for g in used]].mean(0)
                omits = (estimates.sum() - estimates) / 2
                effects = [
                    float(table[g]["log2FC"]) for g in used if table[g]["log2FC"] not in ("NA", "")
                ]
                records["comparison"].append(
                    tag
                    | dict(
                        target=label,
                        n=len(used),
                        n_total=len(genes),
                        avg=estimates.mean(),
                        paired_lower=min(omits),
                        paired_upper=max(omits),
                        n_positive=int((estimates > 0).sum()),
                        author_mean=np.mean(effects) if effects else "NA",
                        author_q=table[label]["padj"] if label in MONITOR else "NA",
                    )
                )
    for k, data in records.items():
        write(folder, k, data)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
