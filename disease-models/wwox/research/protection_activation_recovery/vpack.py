"""Cross-context vesicle-marker check. Run from a directory containing files/."""
from cosk import match,save,np,Path,sys
from supply import weights,expand
from asc import load
from collections import defaultdict
import astrostate
import re,csv,gzip,hashlib

GENES='Slc32a1 Syp Sv2a Vamp2 Syn1 Gad1 Gad2 Pvalb Syt2 Syt1 Atp6v0a1 Atp6v1a Stx1a Snap25 Slc6a1'.split()
TARGETS=['Slc32a1','Pvalb','Syt2']
REF={'Gad':['Gad1','Gad2'],'SV':'Syp Sv2a Vamp2 Syn1'.split(),
     'pump':['Atp6v0a1','Atp6v1a'],'SNARE':['Stx1a','Snap25']}
GTF='files/coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz'
SHA='2d60a8dd1ce98c88dbd4419f40044ecd55f0faa644d2da233683f827641d4b6b'


def metrics(x):
    for g in TARGETS:
        yield g,x[g]
        for tag,group in REF.items():
            den=sum(x[t] for t in group)
            if np.all(den>0):yield g+'/'+tag,x[g]/den


def mosaic(cache,out):
    a,arms,depth,src,lit,cat,ctx,exc,inh,pv,sst,th,gu=weights(cache)
    a.update(expand(cache,'vpack.sha256',depth))
    from supply import guide_meta
    codes=[i for i,(l,_) in enumerate(guide_meta(cache)[0]['predicted_subclass']['valCounts'])
            if l.startswith('093 RT-ZI')]
    sub=np.isin(cat[:,3],codes)
    rows=[]
    for label,sel in [('RTZI',th&inh&sub),('TH_other',th&inh&~sub),
                      ('CTX_PV',ctx&inh&pv),('CTX_SST',ctx&inh&sst),
                      ('CTX_rest',ctx&inh&~pv&~sst)]:
        for mode,adj in [('standard',cat),('guide',np.column_stack([cat,gu>10]))]:
            ix,w,_=match(sel,5,arms,depth,adj)
            if not len(ix):continue
            arm=arms[ix]
            for group in [src[ix],lit[ix]]:
                for u in np.unique(group):
                    jj=group==u
                    w[jj]/=w[jj&(arm==0)].sum()
                    assert np.allclose(np.bincount(arm[jj],weights=w[jj]),1)
            def stats(keep):
                def mean(z):
                    m=np.array([np.average(z[q],weights=w[q]) for j in range(3)
                                for q in [keep&(arm==j)]])
                    return np.r_[m,m[1:].mean()]
                return dict(metrics({g:mean(a[g][ix]*1.e6/depth[ix]) for g in GENES}))
            m=stats(arm>=0)
            loo=[stats(lit[ix]!=u) for u in np.unique(lit[ix]) if len(set(lit[ix]))>1]
            for k,y in m.items():
                om=[z[k][0]/z[k][-1] for z in loo if k in z and z[k][-1]>0]
                rows.append([label,mode,k,*np.bincount(arm),len(set(src[ix])),len(set(lit[ix])),
                             *[y[0]/v if v else 'NA' for v in y[1:]],min(om,default='NA'),max(om,default='NA')])
    save(out/'vpack.tsv','group match metric n nc ns mice litters non_target safe_target pooled low high',rows)


def nuclei(out):
    rest='LHX6 SST VIP ERBB4 DLX1 DLX2 DLX5 DLX6'.split()
    astrostate.PANEL=list(set(astrostate.PANEL+rest+[g.upper() for g in GENES]))
    r,paths,d,x,arm=astrostate.read()
    count=lambda s:sum((x[k]>0).astype(int) for k in s.split())
    other=np.any([count(v)>=2 for k,v in r.CLASSES.items() if k!='inh'],axis=0)
    rows=[]
    for name,sel in [('GAD',count('GAD1 GAD2')==2),
                     ('DLX',count('DLX1 DLX2 DLX5 DLX6 ERBB4 LHX6 SST VIP')>=2),
                     ('original',count(r.CLASSES['inh'])>=2)]:
        keep=(d>=500)&~other&sel
        st=np.searchsorted(np.quantile(d[keep],np.arange(1,6)/6),d)
        for label in ('depth','state'):
            groups=defaultdict(lambda:[[],[]])
            for i in np.flatnonzero(keep):
                key=() if label=='depth' else tuple(x[k][i]>0 for k in ('LHX6','SST','VIP'))
                groups[st[i],key][arm[i]].append(i)
            common=[v for v in groups.values() if all(v)]
            w=[min(map(len,q)) for q in common]
            if not w:continue
            take=[np.concatenate([q[j] for q in common]) for j in range(2)]
            def mean(v):
                return np.array([np.average([v[q[j]].mean() for q in common],weights=w) for j in (0,1)])
            m={g:mean(x[g.upper()]*1e6/d) for g in GENES}
            for k,y in metrics(m):
                rows.append([name,label,k,*map(len,take),sum(w),
                             *[x[k.split('/')[0].upper()][i].sum() for i in take],
                             *y,y[1]/y[0] if y[0] else 'NA'])
    save(out/'vpack_nuc.tsv','gate match metric n_c n_k support umi_c umi_k ctrl ko fold',rows)
    return paths


def bulk(paths,out):
    with open(GTF,'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==SHA
    meta={}
    with gzip.open(GTF,'rt') as f:
        for line in f:
            if '\ttranscript\t' not in line:continue
            a=dict(re.findall(r'(\w+) "([^"]+)"',line))
            if a.get('gene_name') in GENES:
                meta[a['transcript_id']]=(a['gene_name'],a.get('transcript_biotype')=='protein_coding'
                                      and 'cds_start_NF' not in line and 'cds_end_NF' not in line)
    rows=[]
    for acc,prefix in [('158681',''),('158682','CRTX_')]:
        with gzip.open(next(p for p in paths if acc in p.name),'rt') as f:
            t=csv.reader(f,delimiter='\t')
            names=next(t)[3:]
            keep=[i for i,s in enumerate(names) if s.startswith((prefix+'S_Ctrl_',prefix+'S_KO_'))]
            ko=np.array([names[i].startswith(prefix+'S_KO_') for i in keep])
            assert ko.sum()==3 and (~ko).sum()==(2 if not prefix else 4)
            x=[defaultdict(lambda:np.zeros(len(keep))) for _ in range(2)]
            for row in t:
                g,pc=meta.get(row[0].split('.')[0],(None,False))
                if g is None:continue
                u=np.array(row[3:],float)[keep]
                x[0][g]+=u
                if pc:x[1][g]+=u
        for tag,m in zip(('all','complete'),x):
            assert all(g in m for g in GENES)
            for k,y in metrics(m):
                if min(y)<=0:continue
                def fold(q):
                    v=np.log2(y)
                    return 2**(v[ko&q].mean()-v[~ko&q].mean())
                om=[fold(np.arange(len(y))!=i) for i in range(len(y))]
                rows.append([acc,tag,k,fold(y>0),min(om),max(om)])
    save(out/'vpack_bulk.tsv','gse transcripts metric fold low high',rows)


if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    mosaic(cache,out)
    bulk(nuclei(out),out)

