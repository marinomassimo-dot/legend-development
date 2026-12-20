"""Two-state counterexample and empirical recovery summaries, kept separate."""
from pathlib import Path
import csv
from math import isclose
import sys
from competition import fraction
from terminals import derive


def paired_states():
    out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    out.writerow('ATP_ref_uM ADP_ref_uM ATP_low_uM ADP_high_uM early_weight lower_energy_first higher_energy_first ratio'.split())
    high = fraction(1400, 50, 30, 33)
    for a, d in [(700, 150), (350, 250)]:
        low = fraction(a, d, 30, 33)
        for early in (.2, .5, .8):
            first = low*early + high*(1-early)
            second = high*early + low*(1-early)
            assert isclose(first + second, low + high)
            if early == .5:
                assert isclose(first/second, 1)
            out.writerow([1400, 50, a, d, early] + [f'{x:.6f}' for x in (first, second, first/second)])


def recovery(folder):
    groups = derive(Path(folder))
    out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    out.writerow('arm n cutoff_pct end_ge late_ge crossed_up crossed_down net_count net_pct_points'.split())
    for arm in ('control', 'TZ', 'PGK1'):
        obs = groups[arm]
        for cutoff in range(70, 106, 5):
            n0 = sum(v['end'] >= cutoff for v in obs)
            n1 = sum(v['late'] >= cutoff for v in obs)
            up = sum(v['end'] < cutoff <= v['late'] for v in obs)
            down = sum(v['late'] < cutoff <= v['end'] for v in obs)
            assert n1-n0 == up-down
            out.writerow([arm, len(obs), cutoff, n0, n1, up, down, n1-n0,
                          f'{100*(n1-n0)/len(obs):.3f}'])


if __name__ == '__main__':
    if len(sys.argv) == 1:
        paired_states()
    else:
        recovery(sys.argv[1])
