"""Audit whether the PGD contrast survives changing its reference. Public aggregates only."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import tempfile

import numpy as np
from fetch import get
from pv_transfer import save
import redox_fork
import specificity

HERE = Path(__file__).resolve().parent
PINS = HERE / 'pgd.sha256'
EXTRA = [line.split()[1][:-4] for line in PINS.read_text().splitlines()]
CORE = ['Pgd','G6pdx','Ldha','Ldhb','Gsr',*EXTRA]
REF = ['G6pdx','Ldha','Ldhb','Pgls','Tkt','Taldo1','Idh1','Me1','Gsr']


def fit(directory, out):
    index = json.loads((directory/'index.json').read_text())
    for pin in ('redox_fork.sha256', PINS.name):
        for line in (HERE/pin).read_text().splitlines():
            sha,name = line.split()
            if not (directory/name).exists():
                get(directory, name, 'exprMatrix.bin', index[name[:-4]])
            assert hashlib.sha256((directory/name).read_bytes()).hexdigest()==sha
    profiles = {}
    def record(label,weight,nlit,values):
        if nlit == 8:
            profiles[label] = values
    prior = specificity.TARGETS
    other = specificity.PROBES
    candidates = ['Wwox','Nfe2l2']
    try:
        specificity.PROBES = candidates
        specificity.TARGETS = CORE + ['Wwox']
        regional = [r for r in specificity.screen(directory,record) if r[1] in candidates]
    finally:
        specificity.TARGETS = prior
        specificity.PROBES = other
    assert len(profiles)==841
    save(out/'pgd_region.tsv',
         'region guide assigned weight litters Pgd_umi G6pdx_umi Pgd_NT G6pdx_NT Pgd_safe G6pdx_safe ratio_NT ratio_safe self_NT self_safe',regional)
    if 'Nfe2l2' in profiles:
        rows = []
        for g,values in ((g,profiles[g]) for g in candidates):
            s = values.sum(1)
            omit = s[:,None,:] - values[:,values[0,:,-1]>0,:]
            for j,name in enumerate(CORE+['Wwox']):
                with np.errstate(divide='ignore',invalid='ignore'):
                    f = s[0,j]/s[1:,j]
                    fo = omit[0,:,j]/omit[1:,:,j]
                valid = np.all(np.isfinite(fo)&(fo>0))
                rows.append([g,name,s[0,-1],*s[:,j],*([*f,*fo.min(1),*fo.max(1)] if valid else ['NA']*6)])
        save(out/'pgd_guides.tsv','target gene weight weighted_sum NT_sum safe_sum fold_NT fold_safe NT_min safe_min NT_max safe_max',rows)
    a = np.stack([profiles.pop('Wwox'), *profiles.values()])
    assert np.allclose(a[0,:,:,-1].sum(1),100)
    mask = a[0,0,:,-1]>0
    assert mask.sum()==8
    full = a.sum(2,keepdims=True)
    data = np.concatenate([full, full-a[:,:,mask,:]],axis=2)
    result=[]
    for mode,k in [('cell',0),('pooled',len(CORE)+1),('detection',len(CORE)+1+3)]:
        def gene(g):
            return data[...,k+CORE.index(g)]
        for top,ref in ([(g,'unit') for g in CORE] + [('Pgd',g) for g in REF] if mode=='cell'
                        else [('Pgd','G6pdx'), ('Pgd','Ldha')]):
            num = gene(top)
            den = data[...,-1] if ref=='unit' else gene(ref)
            with np.errstate(divide='ignore',invalid='ignore'):
                x=num/den
                f=x[:,0:1]/x[:,1:]
            z=f[1:,:,0]
            valid=np.all(np.isfinite(z)&(z>0),axis=1)
            ok=np.all(np.isfinite(f[0])&(f[0]>0))
            metrics=[*f[0,:,0],*f[0,:,1:].min(1),*f[0,:,1:].max(1),
                     int(((z<=f[0,:,0]).all(1)&valid).sum()),int(valid.sum())] if ok else ['NA']*8
            result.append([mode,top,ref,*x[0,:,0],*metrics])
    save(out/'pgd_mosaic.tsv','mode top ref guide NT safe fold_NT fold_safe NT_min safe_min NT_max safe_max at_or_below_both eligible',result)


def transfer(out):
    def read(path):
        with path.open() as stream:
            return list(csv.DictReader(stream,delimiter='\t'))
    panel = [g.upper().replace('G6PDX','G6PD') for g in CORE[:CORE.index('Nfe2l2')]]
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        old=redox_fork.PANEL
        try:
            redox_fork.PANEL=panel
            redox_fork.line(tmp)
            redox_fork.mouse(tmp)
        finally:
            redox_fork.PANEL=old
        human={r['gene']:np.array([float(r[k]) for k in ('KO1','KO2','KO3','KO4','WT1','WT2')])
               for r in read(tmp/'redox_fork_line.tsv') if r['denominator']=='CPM'}
        for ref in REF:
            g=ref.upper().replace('G6PDX','G6PD')
            z=human[g]
            if z.min()<=0:
                continue
            x=np.log(human['PGD']/z)
            vals=[np.exp(x[:4][np.arange(4)!=i].mean() - x[4:][np.arange(4,6)!=i].mean()) for i in range(-1,6)]
            rows.append(['GSE156243','bulk',g,vals[0],min(vals[1:]),max(vals[1:]),'NA','NA'])
        ns=read(tmp/'redox_fork_mouse.tsv')
        for mode in ('pattern','strict','state'):
            group={r['gene']:r for r in ns if r['class']=='exc' and r['mode']==mode}
            for ref in REF:
                g=ref.upper()
                a,b=group['PGD'],group[g]
                rows.append(['GSE158684',mode,g,float(a['fold'])/float(b['fold']),'NA','NA',
                             b['ctrl_UMI_support'],b['ko_UMI_support']])
    bulk=read(HERE/'redox_fork_transfer.tsv')
    for r in bulk:
        if r['top']=='Pgd' and r['denominator']=='Ldha':
            q,=[t for t in bulk if t['top']=='G6pdx' and t['denominator']=='Ldha' and t['source']==r['source']]
            if 'NA' not in (r['fold'],q['fold']):
                rows.append([r['source'],'bulk','G6PDX',float(r['fold'])/float(q['fold']),'NA','NA','NA','NA'])
    save(out/'pgd_transfer.tsv','study gate reference PGD_relative_fold omit_min omit_max reference_UMI_ctrl reference_UMI_loss',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mosaic',type=Path)
    p.add_argument('out',type=Path)
    args=p.parse_args()
    fit(args.mosaic,args.out)
    transfer(args.out)
