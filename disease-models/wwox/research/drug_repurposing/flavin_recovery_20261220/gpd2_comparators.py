"""Public comparator checks. No animal matching inferred from array order."""
import csv
from pathlib import Path
import sys
import numpy as np
from creatine_shuttle import load


def creatine(folder, writer):
    data, probes, exposed = load(folder)
    writer.writerow('gene probes log2p1 omit_min omit_max probe_min probe_max'.split())

    def difference(v, omit=None):
        mask = np.arange(len(exposed)) != omit
        return v[exposed & mask].mean() - v[~exposed & mask].mean()

    for g in 'GPD2 GPD1 IMMP2L SLC23A2 SLC2A3 SLC16A7 RFK FLAD1 CKB CKMT1'.split():
        if not probes[g]:
            print('Unresolved', g, file=sys.stderr)
            continue
        values = np.stack([data[p] for p in probes[g]])
        assert np.isfinite(values).all() and (values >= 0).all()
        effect = np.log2(1 + np.median(values, axis=0))
        single = [difference(np.log2(1 + row)) for row in values]
        omitted = [difference(effect, i) for i in range(len(exposed))]
        writer.writerow([g, len(single), *[round(x, 5) for x in
                         (difference(effect), min(omitted), max(omitted), min(single), max(single))]])


def transfer(writer):
    # Cottingham and Ragan, PMID 6272693, printed p. 24 Table 3.
    # Rates in micromoles of cytochrome c per minute per mg of dehydrogenase.
    writer.writerow('III_to_enzyme no_Q added_Q doubled_Q added_plus_antimycin fold doubled_vs_added_pct blocked_pct'.split())
    for ratio, base, mid, high, blocked in [(.7, .084, .66, .50, .01), (2.8, .16, 1.55, 1.39, .08)]:
        writer.writerow([ratio, base, mid, high, blocked, round(mid/base, 4),
                         round(100*(high/mid - 1), 3), round(100*(1 - blocked/mid), 3)])


if __name__ == '__main__':
    out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    if len(sys.argv) == 1:
        transfer(out)
    else:
        creatine(Path(sys.argv[1]), out)
