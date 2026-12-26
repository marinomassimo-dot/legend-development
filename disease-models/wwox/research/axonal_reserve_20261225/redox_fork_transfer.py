"""Bulk tissue transfer and cross-check of the exploratory RNA ratios."""
import argparse
import csv
import gzip
import hashlib
import importlib.util
from pathlib import Path
import re
import numpy as np
from downstream import READER
from pv_transfer import save
import transition

PANEL = 'Pgd Ldha Ldhb G6pdx Gpd2 Gsr'.split()


def contrasts(cache, out):
    spec = importlib.util.spec_from_file_location('public_reader', READER)
    r = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r)
    paths = r.check_inputs()
    ref = {}
    with gzip.open(next(p for p in paths if p.name.endswith('.fa.gz')), 'rt') as src:
        for line in src:
            if line.startswith('>') and re.search(r'transcript_biotype:protein_coding\b',line):
                g = re.search(r'gene_symbol:(\S+)',line)
                if g and g[1] in PANEL:
                    ref[line[1:].split('.')[0]] = g[1]
    result = []

    def add(source,values,loss):
        for top in ['Pgd','G6pdx','Gpd2','Gsr']:
            for base in ['Ldha','Ldhb']:
                result.append([source,top,base,(~loss).sum(),loss.sum(),
                               *r.ratios(values[top]/values[base],~loss,loss)])

    for code,labels in [('GSE158681',['S_Ctrl_','S_KO_']), ('GSE158682',['CRTX_S_Ctrl_','CRTX_S_KO_'])]:
        with gzip.open(next(p for p in paths if p.name.startswith(code)),'rt') as f:
            table = csv.reader(f, delimiter='\t')
            names = next(table)[3:]
            keep = [i for i,n in enumerate(names) if n.startswith(tuple(labels))]
            loss = np.array([names[i].startswith(labels[1]) for i in keep])
            assert len(keep)==(5 if code=='GSE158681' else 7) and loss.sum()==3
            vals = {g:np.zeros(len(keep)) for g in PANEL}
            for row in table:
                g = ref.get(row[0].split('.')[0])
                if g:
                    vals[g] += np.array([float(row[3+i]) for i in keep])
            assert min(y.min() for y in vals.values())>0
            add(code, vals, loss)
    for row in Path(__file__).with_name('transition.sha256').read_text().splitlines():
        if 'GSE215425' in row:
            sha,name = row.split()
            assert hashlib.sha256((cache/name).read_bytes()).hexdigest()==sha
    old = transition.PANEL
    try:
        transition.PANEL = PANEL
        for model,x,loss,lookup,sex in transition.read(cache,'GSE215425',{}):
            add('P47T-'+model,{g:x[lookup[g]] for g in PANEL},loss)
    finally:
        transition.PANEL = old
    save(out/'redox_fork_transfer.tsv','source top denominator control_n loss_n fold omit_low omit_high',result)


if __name__=='__main__':
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('directory',type=Path)
    args.add_argument('out',type=Path)
    a = args.parse_args()
    contrasts(a.directory,a.out)
