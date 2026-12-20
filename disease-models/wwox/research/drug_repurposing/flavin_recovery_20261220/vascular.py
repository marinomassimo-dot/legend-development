"""Diagnostic sensitivities for the Alpl contrast. Aggregate public data only."""
import csv
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np
from handling import wwox, nuclei

EC = 'Cdh5 Pecam1 Cldn5 Flt1 Kdr Esam Erg Robo4'.split()
PANELS = {'endothelial':EC, 'transport':'Slco1a4 Mfsd2a Slc2a1 Abcb1a'.split(),
          'arterial':'Gja5 Bmx Efnb2 Vegfc'.split(), 'venous':'Nr2f2 Slc38a5'.split()}


def bulk(root):
    src = root / 'deepening_downloads/gse215425'
    p47 = src / 'GSE215425_processed_data.csv.gz'
    assert sha256(p47.read_bytes()).hexdigest() == 'd654f6bdd2a4ac5b3e24741f16962503a711575c72aa92a2c729a7a0cf04c18c'
    print('model','weighting','ref_n','ko_n','panel','n_markers','alpl','panel_mean','relative',
          'omit_min','omit_max','single_min','single_max','direct_relative','below_markers',sep='\t')
    for name,mode,raw,(ctrl,ko),sex in wwox(root,src):
        if mode not in ('original','equal_sex'):
            continue
        def mu(which,items,omit):
            ix = [k for k in items if k!=omit]
            if mode != 'equal_sex':
                return np.mean(which[ix])
            groups = [[k for k in ix if sex[k]==value] for value in ('M','F')]
            return np.mean([np.mean(which[g]) for g in groups]) if all(groups) else np.nan
        def effect(vec,omit=None):
            return mu(vec,ko,omit) - mu(vec,ctrl,omit)

        target = raw['ALPL']
        for key,panel in PANELS.items():
            if key=='transport' and name=='organoid':
                continue  # Two mouse symbols lack direct human matches.
            ref = np.array([raw[g.upper()] for g in panel])
            x = np.log2(1+target)
            med = np.log2(1+ref).mean(axis=0)
            directed = [effect(x-np.log2(1+v)) for v in ref]
            drop = [effect(x-med,i) for i in ctrl+ko]
            support = ctrl+ko
            direct = 'NA'
            if (ref[:,support]>0).all() and (target[support]>0).all():
                v = np.zeros_like(target)
                v[support] = np.log2(target[support])-np.log2(ref[:,support]).mean(axis=0)
                direct = f'{effect(v):.5f}'
            vals = effect(x),effect(med),effect(x-med),np.nanmin(drop),np.nanmax(drop),min(directed),max(directed)
            print(name,mode,len(ctrl),len(ko),key,len(panel),*(f'{v:.5f}' for v in vals),direct,
                  sum(v < 0 for v in directed),sep='\t')


def pooled(root):
    nuclei.EXCLUDE.update(EC+['Alpl'])
    print('group','criterion','population','n','umi_total','alpl_umi','positive','agg_cpm','mean_cpm',sep='\t')
    for group in ('ctrl','ko'):
        _,(depth,g,*_) = nuclei.load(root,group)
        count = np.sum([g[t]>0 for t in EC],axis=0)
        for k in [1,2,3,4]:
            for pos,select in [('positive',count>=k),('remaining',count<k)]:
                sel = select & (depth>=500)
                n = int(sel.sum())
                alpl = g['Alpl'][sel]
                all_umi = depth[sel]
                print(group,k,pos,n,int(all_umi.sum()),int(alpl.sum()),int((alpl>0).sum()),
                      f'{1e6*alpl.sum()/all_umi.sum():.3f}' if n else 'NA',
                      f'{1e6*np.mean(alpl/all_umi):.3f}' if n else 'NA',sep='\t')


if __name__ == '__main__':
    {'bulk':bulk,'nuclei':pooled}[sys.argv[1]](Path(sys.argv[2]))
