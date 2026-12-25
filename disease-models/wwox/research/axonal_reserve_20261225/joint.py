"""Litter-level sensitivity for a post hoc question. Uses existing aggregate contributions."""
import argparse
import csv
import itertools
from pathlib import Path
import resolution


def run(directory, out):
    import numpy as np
    output = []

    def collect(group, tag, genes, totals):
        if tag != 'subclass':
            return
        n = len(totals)
        swaps = np.asarray(list(itertools.product([False, True], repeat=n)))[:, :, None]
        for c, arm in [(1,'nt'),(2,'safe')]:
            for numerator, denominator in [('Ckb','Nadk2'), ('Ckb','Nadk'), ('Nadk2','Nadk'), ('Ckb','Slc25a51')]:
                idx = [genes.index(g) for g in (numerator,denominator)]
                ko, ctrl = totals[:,0,idx], totals[:,c,idx]
                def ratio(a,b):
                    return (a[...,0]*b[...,1]) / (a[...,1]*b[...,0])
                a = np.where(swaps,ctrl,ko).sum(axis=1)
                b = np.where(swaps,ko,ctrl).sum(axis=1)
                assert a.min()>0 and b.min()>0
                x = ratio(a,b)
                omitted = ratio(a[0]-ko,b[0]-ctrl)
                tail = (abs(np.log(x))>=abs(np.log(x[0]))-1e-10).sum()
                diff = ko[:,0]*ctrl[:,1]-ko[:,1]*ctrl[:,0]
                estimable = (ko.min(axis=1)>0)&(ctrl.min(axis=1)>0)
                output.append([group,arm,numerator,denominator,n,sum(estimable),
                               sum((diff>0)&estimable),tail,len(x),
                               *[f'{v:.5f}' for v in [x[0],omitted.min(),omitted.max(),tail/len(x)]]])

    for _ in resolution.rows(directory, collect):
        pass
    with (out / 'joint.tsv').open('w',newline='') as stream:
        writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow('group arm top bottom litters positive_both higher tail assignments ratio omit_min omit_max fraction'.split())
        writer.writerows(output)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs',type=Path)
    parser.add_argument('out',type=Path)
    args = parser.parse_args()
    run(args.inputs,args.out)
