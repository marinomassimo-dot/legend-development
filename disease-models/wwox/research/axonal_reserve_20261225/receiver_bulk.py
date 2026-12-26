"""Recheck Gjd2 in the public tissue series against inhibitory and excitatory denominators."""
import argparse
import csv
import gzip
import re
from collections import defaultdict
from pathlib import Path
import numpy as np
from astrostate import read
from pv_transfer import save


def run(out):
    _, paths, *_ = read()
    ref = {}
    with gzip.open(next(p for p in paths if p.name.endswith('.fa.gz')), 'rt') as f:
        for line in f:
            if line.startswith('>') and 'transcript_biotype:protein_coding ' in line:
                g = re.search(r'gene_symbol:(\S+)',line)
                if g:
                    ref[line[1:].split('.')[0]] = g[1].upper()
    rows = []
    for study, c, k in [('GSE158681','S_Ctrl_','S_KO_'),('GSE158682','CRTX_S_Ctrl_','CRTX_S_KO_'),
                        ('GSE158681','N_Ctrl_','N_KO_'),('GSE158681','WT_','KO_'),('GSE156243','cwt','cko')]:
        human = study == 'GSE156243'
        with gzip.open(next(p for p in paths if p.name.startswith(study)),'rt') as stream:
            tab = csv.reader(stream,delimiter='\t')
            start = 1 if human else 3
            header = next(tab)[start:]
            take = [i for i,n in enumerate(header) if n.startswith((c,k))]
            loss = np.array([header[i].startswith(k) for i in take])
            a = defaultdict(lambda:np.zeros(len(take)))
            for row in tab:
                g = row[0] if human else ref.get(row[0].split('.')[0])
                if g:
                    a[g] += np.array([float(row[i+start]) for i in take])
        if human:
            scale = np.sum(list(a.values()),axis=0)/1e6
            for v in a.values():
                v /= scale
        for g in 'GJD2 SARM1 NMNAT2 GAD1 GAD2 SLC32A1 PVALB KCNC1'.split():
            if g not in a:
                continue
            for denom in ['raw','GAD1 GAD2 SLC32A1','KCNC1','SYN1 SNAP25 SYT1 MAP2']:
                def fold(keep):
                    x = a[g][keep]
                    use = loss[keep]
                    if denom!='raw':
                        refs = np.array([a[t][keep] for t in denom.split()])
                        if refs.min()<=0:
                            return None
                        x = x/np.exp(np.log(refs).mean(axis=0))
                    if x.min()<=0:
                        return None
                    return np.exp(np.log(x[use]).mean()-np.log(x[~use]).mean())
                value = fold(np.ones(len(take),bool))
                if value is None:
                    if denom=='raw':
                        rows.append([study,c,g,denom,a[g][~loss].mean(),a[g][loss].mean(),'NA','NA','NA'])
                    continue
                omit = [fold(np.arange(len(take))!=i) for i in range(len(take))]
                rows.append([study,c,g,denom,a[g][~loss].mean(),a[g][loss].mean(),value,min(omit),max(omit)])
    save(out/'receiver_bulk.tsv','study reference_arm gene denominator ctrl_mean_raw loss_mean_raw fold omit_min omit_max',rows)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    run(p.parse_args().out)
