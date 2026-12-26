"""Stress-test the IDH1 signal. No estimates of enzymatic activity or enzyme direction."""
import argparse
import csv
import gzip
import json
from pathlib import Path
import tempfile
import zlib
import numpy as np
from mosaic import animals
from pv_transfer import save
from idh1_screen import verify, PINS
import redox_fork

GENES=[s.split()[1][:-4] for s in PINS.read_text().splitlines() if s.endswith('.bin')]
MAIN=['Idh1','Pgd','Me1']


def extract(directory):
    verify(directory)
    fields = {v['name']:v for v in json.loads((directory/'dataset.json').read_text())['metaFields']}
    def meta(name):
        return np.frombuffer(gzip.decompress((directory/(name+'.gz')).read_bytes()),fields[name]['arrType'].lower())
    def labels(name):
        return [s for s,n in fields[name]['valCounts']]
    def matches(name,s):
        return meta(name)==labels(name).index(s)
    tag=meta('gene_target')
    ids=[labels('gene_target').index(g) for g in ('Wwox','Non_target','Safe_target')]
    keep = (matches('region_level2','HIP') & matches('neuron_type','Glut') & np.isin(tag,ids))
    a=np.argmax(tag[keep,None]==np.array(ids),axis=1)
    assert (a==0).sum()==117
    attrs={k:meta(k)[keep] for k in ('numRNAUMIs','num_genes','guideUMIs','num_guides','pct_mt',
                                        'source','batch','predicted_group','predicted_subclass')}
    d=attrs['numRNAUMIs'].astype(float)
    info=animals(directory/'media-3.xlsx')
    attrs['lit']=np.array([info[name][0] for name in labels('source')])[attrs['source']]
    cols=[]
    for gene in GENES:
        data=zlib.decompress((directory/(gene+'.bin')).read_bytes())
        pos=2+int.from_bytes(data[:2],'little')
        assert data[2:pos].decode()==gene
        raw=np.expm1(np.frombuffer(data,'<f4',offset=pos)[keep].astype(float))*d/1e4
        assert np.min(raw)>=0 and np.max(np.abs(raw-np.rint(raw)))<.001
        cols.append(np.rint(raw))
    return a,attrs,d,np.column_stack(cols)


def weights(a,m,d,n,extra):
    def split(x):
        return np.searchsorted(np.quantile(x,np.arange(1,n)/n),x)
    cols=[m[k] for k in ('source','batch','predicted_group','predicted_subclass')]
    cols.append(split(d))
    if extra:
        cols.append(split(m[extra]))
    k=np.unique(np.column_stack(cols),axis=0,return_inverse=True)[1].ravel()
    counts=np.bincount(k*3+a,minlength=3*(k.max()+1)).reshape(-1,3)
    w=counts.min(1)[k]/counts[k,a]
    assert np.allclose(np.bincount(a,weights=w),w[a==0].sum())
    return k,counts,w


def audit(directory,out):
    a,m,d,x=extract(directory)
    y=x*(1e4/d[:,None])
    result=[]
    influence=[]
    pairs=[]
    for n,extra in [(1,None),(3,None),(5,None),(10,None),(20,None),
                    (5,'num_genes'),(5,'pct_mt'),(5,'guideUMIs'),(5,'num_guides')]:
        k,counts,w=weights(a,m,d,n,extra)
        mode=extra or 'depth'
        main=n==5 and not extra
        if main:
            assert np.isclose(w[a==0].sum(),100)
        def totals(b):
            return np.array([b[a==j].sum(0) for j in range(3)])
        def ratio(q):
            return np.divide(q[0],q[1:],out=np.full_like(q[1:],np.nan,dtype=float),where=q[1:]!=0)
        def num(t):
            return [z if np.isfinite(z) else 'NA' for z in t]
        covered=(w>0)
        guide=(a==0)&covered
        stats=[n,mode,int(round(w[guide].sum())),int(guide.sum()),len(set(m['source'][guide])),len(set(m['lit'][guide]))]
        for j,g in enumerate(GENES):
            if not main and g not in MAIN:
                continue
            b=y[:,j]*w
            amounts=totals(b)
            rx=totals(x[:,j]*w)
            pos=totals((x[:,j]>0)*w)
            result.append([*stats,g,int(x[guide,j].sum()),int((x[guide,j]>0).sum()),
                           *amounts,*num(ratio(amounts)),*num(ratio(rx)),*num(ratio(pos))])
            if not main:
                continue
            for group in ('source','lit'):
                z=np.unique(m[group][covered],return_inverse=True)[1].ravel()*3+a[covered]
                sums=np.bincount(z,weights=b[covered]).reshape(-1,3)
                weights_=np.bincount(z,weights=w[covered]).reshape(-1,3)
                vals=sums/weights_
                assert np.allclose(sums.sum(0),amounts)
                omitted=ratio((amounts-sums).T)
                influence.append([g,group,len(vals),int((vals[:,0]>0).sum()),*num(ratio(vals.mean(0))),
                                  *num(omitted.min(1)),*num(omitted.max(1)),
                                  *list((vals[:,0:1]>vals[:,1:]).sum(0)),*list((vals[:,0:1]<vals[:,1:]).sum(0))])
            # Remove one guide nucleus, reweight its stratum, keep depth boundaries fixed.
            c=counts[k[guide]]
            min0=c.min(1)
            min1=np.minimum(min0,c[:,0]-1)
            sums=np.bincount(k*3+a,weights=y[:,j],minlength=3*len(counts)).reshape(-1,3)[k[guide]]
            new=sums.copy()
            new[:,0]-=y[guide,j]
            c1=c.copy()
            c1[:,0]=np.maximum(c1[:,0]-1,1)
            o=ratio((amounts-min0[:,None]*sums/c+min1[:,None]*new/c1).T)
            influence.append([g,'guide_nucleus',len(new),int((x[guide,j]>0).sum()),'NA','NA',
                              *num(o.min(1)),*num(o.max(1)),*['NA']*4])
        if main:
            for g in ('Pgd','Me1','Aco1','Slc25a1','Idh2','Nadk','Wwox'):
                u=x[:,GENES.index('Idh1')]>0
                v=x[:,GENES.index(g)]>0
                for j,arm in enumerate(['guide','non_target','safe_target']):
                    h=(a==j)&covered
                    pairs.append([g,arm,h.sum(),u[h].sum(),v[h].sum(),(u[h]&v[h]).sum(),
                                  w[h]@u[h],w[h]@v[h],w[h]@(u[h]&v[h])])
    save(out/'idh1_sensitivity.tsv',
         'bins matching weight guide_n mice litters gene raw_umi detected_n sum_guide sum_NT sum_safe fold_NT fold_safe raw_NT raw_safe det_NT det_safe',result)
    save(out/'idh1_influence.tsv',
         'gene unit n guide_positive equal_NT equal_safe omit_min_NT omit_min_safe omit_max_NT omit_max_safe higher_NT higher_safe lower_NT lower_safe',influence)
    save(out/'idh1_overlap.tsv','partner arm n Idh1 partner_n both weighted_Idh1 weighted_partner weighted_both',pairs)


def transfer(out):
    def rows(path):
        with path.open() as stream:
            return list(csv.DictReader(stream,delimiter='\t'))
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        old=redox_fork.PANEL
        try:
            redox_fork.PANEL=[g.upper() for g in GENES]+['LDHA']
            redox_fork.line(tmp)
            redox_fork.PANEL.remove('NNT')  # No unique NNT feature in the P17 matrices.
            redox_fork.mouse(tmp)
        finally:
            redox_fork.PANEL=old
        vals=[]
        for r in rows(tmp/'redox_fork_line.tsv'):
            if r['denominator'] in ('CPM','syn','mito'):
                vals.append(['GSE156243','bulk',r['denominator'],r['gene'],r['fold'],r['omit_min'],r['omit_max'],'NA','NA'])
        for r in rows(tmp/'redox_fork_mouse.tsv'):
            vals.append(['GSE158684',r['class'],r['mode'],r['gene'],r['fold'],'NA','NA',
                         r['ctrl_UMI_support'],r['ko_UMI_support']])
    save(out/'idh1_transfer.tsv','study cell reference gene fold omit_min omit_max ctrl_umi ko_umi',vals)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mosaic',type=Path)
    p.add_argument('out',type=Path)
    args=p.parse_args()
    audit(args.mosaic,args.out)
    transfer(args.out)
