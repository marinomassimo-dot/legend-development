"""Independent mouse visual and motor cortex cell contrasts, no WWOX perturbation.
Run python3 cell183.py CACHE OUT after stream183.py. NumPy only.
"""
import numpy as np
from pathlib import Path
import gzip,csv,sys,hashlib
from collections import defaultdict, Counter
from itertools import product
from local182 import channels
from iso181 import write_table
from visual182 import introns
from move182 import fit,moves,parse

root=Path(__file__).parent
areas=('VISp','ALM')
groups=('EX','IN','Pvalb','Sst','Vip','Lamp5')
def columns(cache):
    def read(name,sep='\t'):
        with gzip.open(next(cache.glob(name)),'rt') as f:yield from csv.DictReader(f,delimiter=sep)
    link={r['rail_id']:r['external_id'] for r in read('sra.sra*.gz')}
    order=[link[r['rail_id']] for r in read('*.ID.gz')]
    meta={r['SRA_Run']:r for r in read('GSE*complete*.gz',',')}
    assert len(set(order))==len(order)==28613 and len(meta)==28706 and set(order)<=set(meta)
    assert all(meta[r['SRA_Run']]['GEO_Sample']==r['GEO_Sample'] for r in read('GSE*accession*.gz') if r['SRA_Run'] in meta)
    return [meta[k] for k in order]

def panel(cache):
    with open(cache/'panel183.tsv') as f:
        return {int(r['row']):r for r in csv.DictReader(f,delimiter='\t') if int(r['row'])}

def readcounts(cache,meta):
    cols={k:np.zeros(len(meta),np.int64) for k in introns}
    ix={i:r['target'] for i,r in panel(cache).items() if r['target']!='-'}
    assert set(ix.values())==set(introns)-{'Srr_U_right171'}
    h=hashlib.sha256()
    with gzip.open(cache/'subset183.tsv.gz','rb') as f:
        for l in f:
            h.update(l)
            i,_,v=l.partition(b'\t')
            k=ix.get(int(i))
            if k is None:continue
            j,n=map(int,v.split())
            cols[k][j-1]+=n
    assert h.hexdigest()=='74bfb7364931602401aae2471905c1955140a5aa4ffed5ef73ae37eae78ec1c3'
    return cols

def match(meta):
    data=defaultdict(list)
    for i,r in enumerate(meta):
        area=r['dissected_region'];cell=r['cell_class'];sub=r['cell_subclass']
        if area not in areas or cell not in ('Glutamatergic','GABAergic') or r['sequencing_qc_pass_fail']!='Pass':continue
        parent='EX' if cell=='Glutamatergic' else 'IN'
        data[area,parent].append(i)
        if sub in groups[2:]:
            assert parent=='IN'
            data[area,sub].append(i)
    return {k:np.array(v) for k,v in data.items()}

def split(d):
    yield from channels(d)
    e=d.copy()
    for k,j in (('right_short','extra_in'),('skip_short','extra_out')):
        e['Grin1_C1_'+k]=d['Grin1_C1_'+k]+d['Grin1_'+j]
    for k,edge,a,b in channels(e):
        if k=='C1':yield 'C1_extra',edge,a,b

def sizes(meta,ix,a,b):
    s=defaultdict(lambda:[0.,0.])
    for i in ix:
        key=meta[i]['donor_id']
        assert key
        s[key][0]+=a[i];s[key][1]+=b[i]
    return s

def props(s,cut=1):
    return {k:100*a/(a+b) for k,(a,b) in s.items() if a+b>=cut}

def rounded(t):return [round(float(z),5) if np.isfinite(z) else 'NA' for z in t]
def summarize(meta,count,out):
    tbl=[];pairs=[];points={}
    mi=match(meta)
    rng=np.random.default_rng(20261229)
    for k,edge,a,b in split(count):
        for area in areas:
            ex=sizes(meta,mi[area,'EX'],a,b)
            for cell in groups:
                ix=mi[area,cell]
                d=sizes(meta,ix,a,b)
                good=ix[(a[ix]+b[ix])>0]
                cellmean=np.mean(100*a[good]/(a[good]+b[good])) if len(good) else np.nan
                pooled=100*a[ix].sum()/(a[ix]+b[ix]).sum() if len(good) else np.nan
                for cut in (1,10,30):
                    pv=props(d,cut);ev=props(ex,cut)
                    if not pv:continue
                    donor=np.mean(list(pv.values()))
                    for weight,val in [('pooled',pooled),('donor',donor),('cell',cellmean)]:
                        points[area,k,edge,cell,cut,weight]=val
                    tbl.append([area,k,edge,cell,len(ix),len(good),len(d),cut,len(pv),a[ix].sum(),b[ix].sum(),*rounded((pooled,cellmean,donor))])
                    shared=sorted(set(pv)&set(ev))
                    if not shared or cell=='EX':continue
                    delta=np.array([pv[v]-ev[v] for v in shared])
                    diffs=rng.choice(delta,(4000,len(delta)),replace=True).mean(1)
                    lo,hi=np.percentile(diffs,[2.5,97.5]) if len(delta)>=5 else (np.nan,np.nan)
                    pairs.append([area,k,edge,cell,cut,len(delta),int(sum(delta>0)),int(sum(delta<0)),*rounded((delta.mean(),np.median(delta),lo,hi))])
    write_table(out/'cell183.tsv','area target edge class cells informative donors min_mass usable inc skip pooled_pct cell_pct donor_pct',tbl)
    write_table(out/'pairs183.tsv','area target edge class min_mass pairs higher lower mean_diff median_diff boot_low boot_high',pairs)
    return points

def calibration(points,out):
    res=[]
    for region in ('HPC','CTX'):
        p={r['feature']:r for r in parse(root/'iso181.tsv') if r['region']==region and r['deletion']=='S' and r['weighting']=='TPM'}
        ctrl,ko=(100*np.array([float(p[k][arm]) for k in ('N1','C1')]) for arm in ('ctrl','loss'))
        shift=ko-ctrl
        for area,edge,term,mode in product(areas,('mean','left','right'),('C1','C1_extra'),('pooled','cell','donor1','donor10','donor30')):
            cut=int(mode[5:]) if mode.startswith('donor') else 1
            weighting='donor' if mode.startswith('donor') else mode
            def pos(g):
                return np.array([points.get((area,k,edge,g,cut,weighting),np.nan) for k in ('N1',term)])
            v=pos('IN')-pos('EX')
            if not np.all(np.isfinite(v)) or abs(v[0])<1e-8:continue
            diff=v[1]*shift[0]/v[0]
            opts=[pos(g) for g in ('EX','Pvalb','Sst','Vip','Lamp5')]
            opts=[x for x in opts if np.all(np.isfinite(x))]
            if len(opts)<3:continue
            res.append([region,area,edge,term,mode,len(opts),fit(opts,ctrl),fit(opts,ko),*rounded([diff,shift[1]-diff,100*moves(opts,shift)])])
    write_table(out/'calibration183.tsv','p17 reference edge terminal weight sources fits_ctrl fits_loss C1_pred_pp residual_pp min_transfer_pp',res)

if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:3])
    meta=columns(cache)
    data=readcounts(cache,meta)
    calibration(summarize(meta,data,out),out)
