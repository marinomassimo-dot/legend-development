"""Public mouse mosaic. From repository root, python3 mature284.py UCSC_CACHE OUT.
Reuses input reader and guide convention from statecell.py. Panel chosen before new contrasts.
"""
import gzip, hashlib, json, sys, zlib
from pathlib import Path
import numpy as np
from interaction249 import dump
from statecell import animals, get

HERE=Path(__file__).parent
def load(cache,manifest='mature284.sha256',select=None):
    genes=[]
    cache.mkdir(parents=True,exist_ok=True)
    for row in (HERE/manifest).read_text().splitlines():
        h,n=row.split()
        if n.endswith('.bin'):genes.append(n[:-4])
        p=cache/n
        if not p.exists():
            if n.endswith('.bin'):
                get(cache,n,'exprMatrix.bin',json.loads((cache/'index.json').read_text())[n[:-4]])
            elif n.endswith('.gz'):get(cache,n,'metaFields/'+n[:-3]+'.bin.gz')
            elif n=='media-3.xlsx':get(cache,n,'https://pmc-oa-opendata.s3.amazonaws.com/PMC13108593.1/media-3.xlsx')
            elif n=='index.json':get(cache,n,'exprMatrix.json')
            else:get(cache,n,n)
        assert hashlib.sha256(p.read_bytes()).hexdigest()==h,n
    fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    def names(k):return [z for z,n in fields[k]['valCounts']]
    def raw(k):return np.frombuffer(gzip.decompress((cache/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
    def match(k,val):return raw(k)==names(k).index(val)
    sub='predicted_subclass'
    pv=match(sub,'052 Pvalb Gaba');sst=match(sub,'053 Sst Gaba')
    ct=match('region_level2','Isocortex')&~np.isin(raw('gene_target'),[names('gene_target').index(z) for z in ['Unassigned','Multiple']])
    keep=ct&(pv|sst) if select is None else select(ct,pv,sst,raw,match)
    info=animals(cache/'media-3.xlsx')
    def column(k):return raw(k)[keep]
    d=column('numRNAUMIs').astype(float)
    mice=column('source')
    lit=np.array([info[name][0]for name in names('source')])[mice]
    tg=column('gene_target')
    gg=names('gene_target')
    X={}
    for gene in genes:
        b=zlib.decompress((cache/(gene+'.bin')).read_bytes())
        pos=2+int.from_bytes(b[:2],'little')
        assert b[2:pos].decode()==gene
        v=np.expm1(np.frombuffer(b,'<f4',offset=pos)[keep].astype(float))*d/10000
        assert np.min(v)>=0 and np.abs(v-np.rint(v)).max()<.001
        X[gene]=np.rint(v)
    return X,d,mice,lit,tg,gg,pv[keep],column

def band(a,n):return np.searchsorted(np.quantile(a,np.arange(1,n)/n),a)
def weighted(y,mask,tg,ctrl,strata):
    # one observation per guide-labelled nucleus. A control can only be used within the same stratum.
    refs=[mask&(tg==c)for c in ctrl]
    count=np.stack([np.bincount(strata[k],minlength=strata.max()+1)for k in refs])
    ix=np.flatnonzero(mask&(count[:,strata]>0).all(0)&~np.isin(tg,ctrl))
    h,inv,n=np.unique(np.column_stack([tg[ix],strata[ix]]),axis=0,return_inverse=True,return_counts=True)
    z=np.minimum(n,np.min(count[:,h[:,1]],axis=0))/n
    w=z[inv.ravel()]
    cs=[]
    for k in refs:
        a=np.zeros((strata.max()+1,y.shape[1]))
        np.add.at(a,strata[k],y[k])
        cs.append(a[strata[ix]]/count[len(cs),strata[ix],None])
    return ix,w,np.stack([y[ix],*cs],1)

def contrast(y,tg,gg,i,w,v,lit,genes,tag,targets):
    out=[]
    for t in targets:
        b=tg[i]==gg.index(t)
        if not b.any():continue
        L=np.unique(lit[i[b]])
        u=np.stack([(w[b,None,None]*(lit[i[b]]==l)[:,None,None]*v[b]).sum(0) for l in L])
        M=u.sum(0)
        left=M-u
        for j,c in [(1,'N'),(2,'S')]:
            for q,g in enumerate(genes):
                if M[j,q]<=0:continue
                h=left[:,j,q]>0
                drops=left[h,0,q]/left[h,j,q]
                out.append([tag,t,g,c,w[b].sum(),len(L),int(y[i[b],q].sum()),M[0,q]/w[b].sum(),M[j,q]/w[b].sum(),M[0,q]/M[j,q],min(drops,default=np.nan),max(drops,default=np.nan)])
    return out

def main(cache,out):
    X,d,mice,lit,tg,gg,pv,col=load(cache)
    genes=list(X); raw=np.column_stack(list(X.values()))
    cpm=raw*1e6/d[:,None]
    ctrls=[gg.index(k)for k in ['Non_target','Safe_target']]
    targets=['Wwox','Ppargc1a','Mef2c','Esrrg','Esrra','Klf9','Erbb4','Kcnc1','Syt2','Cplx1','Mecp2']
    stats=[];detail=[];bytype={}
    for name,mask in [('PV',pv),('SST',~pv)]:
        for adjust in ['depth','genes','guide','state','state2','pair'] if name=='PV' else ['depth','pair']:
            use=mask.copy()
            if adjust!='depth':use&=np.isin(tg,[*ctrls,gg.index('Wwox')])
            def ranks(a,n):
                z=np.zeros(len(tg),int);z[use]=band(a[use],n);return z
            keys=[mice,col('batch'),ranks(d,5)]
            if adjust=='genes':keys.append(ranks(col('num_genes'),2))
            if adjust=='guide':keys.append(ranks(col('guideUMIs'),3))
            if adjust=='state':keys.extend([ranks(X['Pvalb']/d,2),ranks(X['Lhx6']/d,2)])
            if adjust=='state2':keys.extend([ranks(X['Pvalb']/d,3),ranks(X['Gad1']/d,3)])
            _,idx=np.unique(np.column_stack(keys),axis=0,return_inverse=True)
            i,w,v=weighted(cpm,use,tg,ctrls,idx.ravel())
            detail.extend(contrast(raw,tg,gg,i,w,v,lit,genes,name+'_'+adjust,targets))
            if adjust=='pair':bytype[name]=(i,w,v)
            if adjust=='depth' and name=='PV':
                # Common depth boundaries for every guide group, including Wwox.
                wt=np.bincount(tg[i],w,minlength=len(gg))
                for gene in ['Klf5','Klf6','Klf9','Syt2','Cplx1','Pvalb','Nefh','Wwox']:
                    q=genes.index(gene)
                    vals=np.array([np.bincount(tg[i],w*v[:,j,q],minlength=len(gg))for j in range(3)])
                    for j,k in [(1,'N'),(2,'S')]:
                        ok=(wt>0)&(vals[j]>0)
                        a=gg.index('Wwox')
                        for lo,hi in [(.5,2),(.8,1.25),(.9,1/.9)]:
                            good=ok&(wt>=lo*wt[a])&(wt<=hi*wt[a])&(np.arange(len(gg))!=a)
                            z=vals[0,good]/vals[j,good]
                            ratio=vals[0,a]/vals[j,a]
                            stats.append([gene,k,lo,hi,wt[a],ratio,len(z),int((z<=ratio).sum()),*np.quantile(z,[.025,.5,.975])])
    paired=[]
    for g in ['Klf5','Klf6','Klf9','Wwox']:
        q=genes.index(g)
        for field,label in [(mice,'mouse'),(lit,'litter')]:
            sums=[]
            for arr in bytype.values():
                i,w,v=arr
                s=np.zeros((max(field)+1,4))
                np.add.at(s,field[i],np.column_stack([w,w[:,None]*v[:,:,q]]))
                sums.append(s)
            h=np.array(sums)
            z=h[:,h[:,:,0].min(0)>0]
            m=z[:,:,0].min(0)
            a=(m[None,:,None]*z[:,:,1:]/z[:,:,[0]]).sum(1)
            for j,k in [(1,'N'),(2,'S')]:
                r=a[:,0]/a[:,j]
                paired.append([g,label,k,len(m),m.sum(),*r,r[0]/r[1]])
    dump(out/'dose284.tsv','subset perturbation gene reference weight litters raw_umi mean_guide mean_reference ratio omit_min omit_max',detail)
    dump(out/'guides284.tsv','gene reference lo hi weight ratio others at_or_below q025 median q975',stats)
    dump(out/'same284.tsv','gene block reference count weight PV SST relative',paired)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
