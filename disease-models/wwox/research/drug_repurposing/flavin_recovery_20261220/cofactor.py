"""Aggregate controls for FAD use. No kinetic parameters inferred from RNA."""
from pathlib import Path
from itertools import product
import sys
import csv
import numpy as np
from hashlib import sha256
from shuttle_transfer import INPUTS, wwox


def assembly(files):
    src = files/'deepening_downloads/gse215425'
    assert sha256((src/list(INPUTS)[0]).read_bytes()).hexdigest() == INPUTS[list(INPUTS)[0]]
    out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    out.writerow('model weighting ref_n mutant_n gene vs log2 pair_min pair_max valid_pairs'.split())
    tests = [('SDHA','SDHB SDHC SDHD'), ('SDHAF2','SDHA'), ('SDHAF4','SDHA'),
             ('SDHAF4','CS VDAC1 TOMM20 HSPD1 MDH2'), ('GPD2','SDHA'), ('GPD2','CS VDAC1 TOMM20 HSPD1 MDH2')]
    for label, mode, data, (a,b), sex in wwox(files,src):
        if mode not in ('original','equal_sex'):
            continue
        def log(g):
            v = data[g][a+b]
            assert min(v)>0
            return np.log2(v)
        for g, ref in tests:
            rel = log(g)-np.mean([log(h) for h in ref.split()],axis=0)
            def effect(i=None, j=None):
                def avg(indices, omit):
                    ix = [k for k in indices if k != omit]
                    if sex is None:
                        return rel[ix].mean()
                    groups = [[k for k in ix if sex[(a+b)[k]] == t] for t in ('M','F')]
                    return np.mean([rel[v].mean() for v in groups]) if all(groups) else np.nan
                return avg(range(len(a),len(a+b)),j)-avg(range(len(a)),i)
            pairs = [effect(i,j) for i,j in product(range(len(a)),range(len(a),len(a+b)))]
            valid = [x for x in pairs if np.isfinite(x)]
            assert valid and np.isfinite(effect())
            out.writerow([label,mode,len(a),len(b),g,ref.replace(' ',','),
                          *(f'{x:.5f}' for x in (effect(),min(valid),max(valid))),len(valid)])


# Approximate aggregate vertical positions on public 1200 px-wide figures.
# z is the zero coordinate extrapolated for the relevant axis segment (7A is broken).
# All entries compare Slc25a32 K235R/K235R with WT under the same assay condition.
BARS = [('5A','mitochondrial_FAD',190,114,152),
        ('7A','SBCAD_no_addition',215,182,208),('7D','SCAD_no_addition',215,167,212),
        ('7E','MCAD_no_addition',498,446,493),('7A','SBCAD_added',176,116,110),
        ('7D','SCAD_added',215,95,194),('7E','MCAD_added',498,393,485),
        ('7H','SBCAD_protein',782,688,694),('7H','SCAD_protein',782,688,762),
        ('7H','MCAD_protein',782,688,740)]


def bars():
    print('figure endpoint zero wt_tip mutant_tip ratio pixel_low pixel_high'.replace(' ','\t'))
    for fig,key,z,w,m in BARS:
        checks = [max(0,z+i-m-j)/(z+i-w-k) for i,j,k in product((-1,1),(-2,2),(-2,2))]
        print(fig,key,z,w,m,f'{(z-m)/(z-w):.3f}',f'{min(checks):.3f}',f'{max(checks):.3f}',sep='\t')


def bounds():
    # r = enzyme amount ratio, q = ratio of active turnover under matched conditions,
    # f = reference occupancy. Hypothetical ceilings for a change in occupancy alone.
    print('r q ref_occupancy maximum_relative_capacity occupancy_to_reach_0.8 possible'.replace(' ','\t'))
    for r,q,f in product((0.6,0.8,1.0),(0.8,1.0),(0.5,0.75,0.9)):
        ceiling = r*q/f
        required = 0.8*f/(r*q)
        assert np.isclose(required*ceiling,0.8)
        print(r,q,f,f'{ceiling:.3f}',f'{required:.3f}',int(required <= 1+1e-12),sep='\t')


if __name__ == '__main__':
    if sys.argv[1]=='assembly':
        assembly(Path(sys.argv[2]))
    else:
        {'bars':bars,'bounds':bounds}[sys.argv[1]]()
