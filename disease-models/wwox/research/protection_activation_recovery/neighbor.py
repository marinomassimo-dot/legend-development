"""Separate pentraxin components and candidate sending and receiving populations."""
from families import weights,expand,match,np,save,Path,sys,guide_meta,balance,avg
import split

GENES='Nptx1 Nptx2 Nptxr Slc12a5 Slc12a2 Kcnj6 Slc4a10 Slc4a8 Gabbr1 Gabbr2 Fos Egr1 Arc Camk2a Pvalb Slc17a6 Slc17a7 Syt1 Snap25 Syn1 Cplx1 Cplx2 Unc13a Rims1 Rims2'.split()


def panel(cache):
    a,arms,depth,src,lit,cat,ctx,exc,inh,pv,sst,th,gu=weights(cache)
    a.update(expand(cache,'neighbor.sha256',depth))
    labels=guide_meta(cache)[0]
    sub=np.isin(cat[:,3],[i for i,(l,_) in enumerate(labels['predicted_subclass']['valCounts'])
            if l.startswith('093 RT-ZI')])
    return a,arms,depth,src,lit,cat,{'CTX_exc':ctx&exc,'TH_exc':th&exc,
        'SST':ctx&inh&sst,'PV':ctx&inh&pv,'RTZI':th&inh&sub},gu


def build(x):
    v={k:x[k] for k in GENES}
    v['NPTX']=v['Nptx1']+v['Nptx2']+v['Nptxr']
    v['IEG']=v['Fos']+v['Egr1']+v['Arc']
    v['syn']=v['Syt1']+v['Snap25']+v['Syn1']
    return v


def mosaic(cache,out):
    a,arms,depth,src,lit,cat,groups,gu=panel(cache)
    m=build(a)
    m['Wwox']=a['Wwox']
    rows=[]
    for group,sel in groups.items():
        ix,w,_=match(sel,5,arms,depth,cat)
        arm=arms[ix]
        balance(ix,w,arm,src,lit)
        z=np.stack([m[k][ix] for k in m],1)
        data=z*1e6/depth[ix,None]
        def stat(valid):
            means=avg(np.flatnonzero(valid),w[valid],data,arm[valid])
            return dict(zip(m,means.T))
        values=stat(arm>=0)
        om=[stat(lit[ix]!=u) for u in np.unique(lit[ix])]
        for j,k in enumerate(m):
            a0=values[k]
            shifts=[u[k][0]/u[k][-1] for u in om if u[k][-1]>0]
            rr=a0[0]/a0[-1] if a0[-1]>0 else None
            rows.append([group,k,*np.bincount(arm),len(set(src[ix])),len(set(lit[ix])),
                         *[sum(z[arm==q,j]) for q in range(3)],a0[0],a0[-1],rr if rr is not None else 'NA',
                         rr*values['syn'][-1]/values['syn'][0] if rr is not None else 'NA',
                         min(shifts,default='NA'),max(shifts,default='NA')])
    save(out/'neighbor.tsv','group gene n n_non n_safe mice litters umi_w umi_non umi_safe guide ctrl fold vs_syn low high',rows)


def transfer(root,out):
    rows=[]
    for ac,ko,x in split.read(root,GENES):
        for pc in (True,False):
            m=build({gene:sum(y for g,k,y in x.values() if gene==g and (not pc or k=='protein_coding'))
                       for gene in GENES})
            for g,y in m.items():
                if np.any(y<=0):continue
                def fold(y,q):
                    v=np.log2(y)
                    return 2**(v[ko&q].mean()-v[~ko&q].mean())
                om=[fold(y,np.arange(len(y))!=i) for i in range(len(y))]
                rows.append([ac,pc,g,fold(y,y>0),fold(y/m['syn'],y>0),min(om),max(om)])
    save(out/'neighbor_bulk.tsv','gse complete_only metric fold vs_syn low high',rows)


if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    mosaic(cache,out)
    transfer(Path.cwd(),out)
