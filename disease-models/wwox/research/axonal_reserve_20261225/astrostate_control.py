"""Specificity against screened features, lineage sensitivity and ambient RNA check."""
from astrostate import *
from collections import Counter
import hashlib
from urllib.request import urlopen


def barcode(cache,tag,n):
    sha={'ctrl':'0b8947b9c2f75f72dea4036d19785fee12afb2e379fd104253aa6d64b8debc5c',
         'ko':'35b690f43e68ba38a7f3e8b97e8abcd25834192c85aada1762b1f82687061746'}
    f=cache/('GSE158684_'+tag+'_filtered_barcodes.tsv.gz')
    if not f.exists():
        with urlopen('https://ftp.ncbi.nlm.nih.gov/geo/series/GSE158nnn/GSE158684/suppl/'+f.name,timeout=60) as r:
            body=r.read(300001)
            assert len(body)<=300000 and hashlib.sha256(body).hexdigest()==sha[tag]
            f.write_bytes(body)
    assert hashlib.sha256(f.read_bytes()).hexdigest()==sha[tag]
    with gzip.open(f,'rt')as h:
        b=[s.strip() for s in h]
    assert len(b)==len(set(b))==n and set(x.split('-')[-1] for x in b)=={'1'}


def specificity(paths,d,x,arm,out,cache,ds):
    rows=[]
    profiles={}
    for tag in ['ctrl','ko']:
        group=arm==int(tag=='ko')
        barcode(cache,tag,group.sum())
        with gzip.open(next(p for p in paths if '_'+tag+'_filtered_features' in p.name),'rt') as f:
            names=[s.split('\t')[1].strip().upper() for s in f]
        if tag=='ctrl':
            prior=names
        else:assert names==prior
        with gzip.open(next(p for p in paths if '_'+tag+'_filtered_matrix' in p.name),'rt') as f:
            ng,n,nz=map(int,next(t for t in f if not t.startswith('%')).split())
            g,c,u=np.fromstring(f.read(),dtype=np.int32,sep=' ').reshape(-1,3).T
        assert n==group.sum() and len(g)==nz and ng==len(names)
        g,c=g-1,c-1
        assert np.array_equal(np.bincount(c,weights=u),d[group])
        profiles[tag]={}
        for label,a,y,w in ds:
            if label not in ('exact','state','alternate','strict','no_eaat2'):continue
            local=np.zeros(len(d))
            local[a]=w
            weight=local[group][c]
            on=weight>0
            mean=np.bincount(g[on],weights=u[on]*weight[on]*1e6/d[group][c[on]],minlength=ng)/local[group].sum()
            total=np.bincount(g[on],weights=u[on],minlength=ng)
            profiles[tag][label]=(mean,total)
    for label,(base,total) in profiles['ctrl'].items():
        ko,_=profiles['ko'][label]
        ratio=np.divide(ko,base,out=np.zeros_like(base),where=base>0)
        for t in ['WWOX','SLC7A11','NFE2L2','ATP1A2','GCLC','GCLM','PGD','SLC1A2','SLC1A3','GJA1','GFAP']:
            i=names.index(t)
            cmp=(abs(np.arange(len(names))-i)>0)&(base>=base[i]/2)&(base<=base[i]*2)&(total>=10)
            assert base[i]>0
            z=ratio[cmp]
            rows.append([label,t,base[i],ko[i],ratio[i],len(z),int(sum(z<=ratio[i])),int(sum(z>=ratio[i])),np.median(z)])
    save(out/'astrostate_background.tsv','gate gene ctrl_cpm ko_cpm ratio others n_as_low n_as_high median',rows)


def lineage(paths,r,d,x,arm,out):
    groups={'exc':'SLC17A7 CAMK2A SATB2 RBFOX3','inh':'GAD1 GAD2 SLC32A1',
            'astro':'AQP4 ALDH1L1 SLC1A3 GLUL','oligo':'SOX10 OLIG2 MOG PLP1',
            'opc':'PDGFRA CSPG4 OLIG1 OLIG2','vascular':'CLDN5 PECAM1 VWF FLT1',
            'immune':'P2RY12 CX3CR1 HEXB TYROBP'}
    neural='SNAP25 SYT1 SLC17A7 CAMK2A RBFOX3 GAD1 GAD2 SYN1'.split()
    tested='WWOX SLC7A11 SLC1A2 NFE2L2 GCLC GCLM ATP1A2 GFAP SLC1A3'.split()
    genes=sorted(set((' '.join(groups.values())).split()+neural+tested+ALT))
    a,s=load(paths,'ctrl',genes)
    b,t=load(paths,'ko',genes)
    assert np.array_equal(np.r_[a,b],d)
    u={g:v for g,v in zip(genes,np.vstack([s,t]).T)}
    score=lambda gs:sum((u[g]>0).astype(int) for g in gs)
    masks={key:score(gs.split())>=2 for key,gs in groups.items()}
    co=sum(m.astype(int) for m in masks.values())
    sel={k:m&(co==1) for k,m in masks.items()}
    astro=sel['astro']
    sel['dual_astro']=astro&(score(ALT)>=2)
    for i in [0,1,2]:sel['astro_max_neural_'+str(i)]=astro&(score(neural)<=i)
    sel['all']=np.ones(len(d),bool)
    rows=[]
    for key,msk in sel.items():
        for g in tested:
            cells=[(arm==a)&msk&(d>=500) for a in range(2)]
            if min(map(sum,cells))==0:continue
            z=[np.mean(1e6*u[g][c]/d[c]) for c in cells]
            rows.append([key,g,*[int(c.sum()) for c in cells],*[int(u[g][c].sum()) for c in cells],
                         *[int(sum(u[g][c]>0)) for c in cells],*z,z[1]/z[0] if z[0] else 'NA'])
    save(out/'astrostate_lineage.tsv','class gene n0 n1 umi0 umi1 detected0 detected1 mean0 mean1 ratio',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('cache',type=Path)
    p.add_argument('out',type=Path)
    args=p.parse_args()
    args.cache.mkdir(exist_ok=True,parents=True)
    r,paths,d,x,arm=read()
    specificity(paths,d,x,arm,args.out,args.cache,list(designs(r,d,x,arm)))
    lineage(paths,r,d,x,arm,args.out)
