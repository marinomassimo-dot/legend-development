"""Public RNA sensitivity checks. Run from the replay cache with age input and output directories."""
import argparse
import csv
import gzip
import hashlib
import importlib.util
from pathlib import Path
import tempfile

import numpy as np
from downstream import READER
from pv_transfer import load, save
import h9
import stage

PANEL = ('GPD1 GPD2 GPD1L LDHA LDHB G6PD PGD GSR GCLC GCLM GSS IDH1 ME1 '
         'PFKFB3 SLC16A7 RFK FLAD1 SLC25A32 GPX4 NQO1 SLC7A11').split()
REF = {'mito': 'SDHA VDAC1 TOMM20 NDUFS1', 'syn': 'SYN1 SNAP25 SYT1 MAP2'}


def line(out):
    with READER.with_name('inputs.tsv').open() as f:
        record, = [x for x in csv.DictReader(f, delimiter='\t') if 'Salmon' in x['input']]
    path = Path(record['input'])
    assert hashlib.sha256(path.read_bytes()).hexdigest() == record['sha256']
    with gzip.open(path, 'rt') as f:
        source = csv.reader(f, delimiter='\t')
        assert next(source)[1:] == ['cko1','cko2','cko3','cko4','cwt1','cwt2']
        data = {}
        for row in source:
            assert row[0] not in data
            data[row[0]] = np.array(row[1:], float)
    refs = {'CPM': sum(data.values()) / 1e6, 'GPD1': data['GPD1'], 'LDHA': data['LDHA'], 'LDHB': data['LDHB']}
    for name, genes in REF.items():
        refs[name] = np.exp(np.mean([np.log(data[g]) for g in genes.split()], axis=0))
        refs.update({g: data[g] for g in genes.split()})
    rows = []
    for gene in PANEL:
        for name, ref in refs.items():
            if gene==name:
                continue
            z = data[gene] / ref
            if z.min() > 0:
                x = np.log(z)
                folds = [np.exp(x[:4][np.arange(4)!=i].mean() - x[4:][np.arange(4,6)!=i].mean())
                         for i in range(-1,6)]
                summary = [folds[0], min(folds[1:]), max(folds[1:])]
            else:
                summary = ['NA']*3
            rows.append([gene, name, *z, *summary])
    save(out/'redox_fork_line.tsv', 'gene denominator KO1 KO2 KO3 KO4 WT1 WT2 fold omit_min omit_max', rows)


def mouse(out):
    spec = importlib.util.spec_from_file_location('public_reader', READER)
    r = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r)
    paths = r.check_inputs()
    panel = ['G6PDX' if g=='G6PD' else g for g in PANEL]
    genes = sorted(set(panel + (' '.join(r.CLASSES.values())+' '+r.STATE).split()))
    d0,a = load(paths, 'ctrl', genes)
    d1,b = load(paths, 'ko', genes)
    dep,v = np.r_[d0,d1], np.vstack([a,b])
    ko = np.arange(len(dep)) >= len(d0)

    def hits(names):
        return v[:,[genes.index(g) for g in names.split()]] > 0

    marks = {g:hits(s) for g,s in r.CLASSES.items()}
    co = np.sum([a.sum(1)>=2 for a in marks.values()], axis=0)
    # Keep unmatched profiles. Fix class proportions, then separately swap class means.
    parts = {label:(co==1)&(flags.sum(1)>=2) for label,flags in marks.items()}
    parts['remaining'] = co!=1
    assert (sum(a.astype(int) for a in parts.values())==1).all()
    comp = []
    pooled = []
    for threshold in (1,500):
        shares,means = [],[]
        for group in (~ko,ko):
            use = group & (dep>=threshold)
            for label,mask in [('all',use),*parts.items()]:
                sub = use & mask
                pg,ld = v[sub][:,[genes.index(g) for g in ['PGD','LDHA']]].sum(0)
                pooled.append([threshold,label,int(group is ko),sub.sum(),int(pg),int(ld),
                               pg/ld if ld else 'NA'])
            shares.append([(use&mask).sum()/use.sum() for mask in parts.values()])
            means.append([np.mean(v[use&mask][:,[genes.index(g) for g in ['PGD','LDHA']]] *
                                  (1e6/dep[use&mask,None]),axis=0) for mask in parts.values()])
        for i,j in [(0,0),(1,0),(0,1),(1,1)]:
            x,y = np.array(shares[i]) @ np.array(means[j])
            comp.append([threshold,i,j,*shares[i],x,y,x/y])
    save(out/'redox_fork_mix.tsv',
         'min_depth ko_shares ko_means exc inh astro oligo remaining PGD_CPM LDHA_CPM quotient',comp)
    save(out/'redox_fork_totals.tsv','min_depth group ko n PGD LDHA quotient',pooled)
    rows = []
    for label, flags in marks.items():
        for mode in (['pattern','strict','state'] if label=='exc' else ['pattern']):
            s = (dep>=500) & (co==1) & (flags.sum(1)>=(3 if mode=='strict' else 2))
            arm = ko[s].astype(int)
            bins = np.searchsorted(np.quantile(dep[s],np.arange(1,11)/10),dep[s],side='right')
            keys = [bins,*flags[s].T]
            if mode=='state':
                keys += [hits('DCX SOX11')[s].any(1),*hits('CALB1 PROX1 WFS1 GRIK4')[s].T]
            _,k = np.unique(np.column_stack(keys),axis=0,return_inverse=True)
            sizes = np.bincount(k.ravel()*2+arm,minlength=2*(k.max()+1)).reshape(-1,2)
            shared = sizes.min(1)
            w = shared[k.ravel()]/sizes[k.ravel(),arm]
            assert shared.sum() and np.allclose(np.bincount(arm,weights=w),shared.sum())
            for g in panel:
                y = v[s,genes.index(g)]
                z = np.bincount(arm,weights=w*y*1e6/dep[s])/shared.sum()
                totals = np.bincount(arm,weights=y*(w>0)).astype(int)
                rows.append([label,mode,g,*np.bincount(arm),shared.sum(),*totals,*z,
                             z[1]/z[0] if z[0] else 'NA'])
    save(out/'redox_fork_mouse.tsv',
         'class mode gene ctrl_n ko_n weight ctrl_UMI_support ko_UMI_support ctrl_CPM ko_CPM fold', rows)


def ages(inputs,out):
    old = stage.GENES,h9.GENES
    try:
        stage.GENES = h9.GENES = sorted(set(stage.GENES+PANEL))
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            stage.contrast(inputs,folder,h9.read,'age.tsv')
            with (folder/'age.tsv').open() as f:
                data = {(w['gate'],w['method'],w['gene'],int(w['library'])):w
                        for w in csv.DictReader(f,delimiter='\t')}
    finally:
        stage.GENES,h9.GENES = old
    rows = []
    for gate in ('GAD','VGLUT'):
        for method in ('raw','depth','identity','extended'):
            for gene in PANEL:
                a = [data[gate,method,gene,i] for i in range(1,5)]
                z = np.array([float(w['per_10000']) for w in a])
                rows.append([gate,method,gene,*[w['support'] for w in a],*z,
                             sum(z[:2])/sum(z[2:]) if sum(z[2:]) else 'NA'])
    save(out/'redox_fork_age.tsv',
         'gate method gene n1 n2 n3 n4 month1_a month1_b month5_a month5_b early_over_late',rows)


if __name__ == '__main__':
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('inputs',type=Path)
    args.add_argument('out',type=Path)
    a = args.parse_args()
    line(a.out)
    mouse(a.out)
    ages(a.inputs,a.out)
