"""Preserve original matched profiles while partitioning the guide contrast."""
from gverify import verify,weights,expand,match,np,save,Path,sys
import split


def run(cache,aux,out):
    a,arms,depth,src,lit,cat,ctx,exc,inh,pv,sst,th,gu=weights(cache)
    a.update(expand(cache,'assembly.sha256',depth))
    a.update(expand(cache,'vpack.sha256',depth))
    ids,_,_,_=verify(cache,aux,arms,depth,src,gu,arms==0)
    names='Gria1 Gria2 Gria3 Gria4 Gad1 Gad2 Slc32a1 Syp Sv2a Vamp2 Syn1 Wwox'.split()
    def metrics(x):
        d=dict(zip(names,x))
        d['other']=sum(x[:3])
        d['AMPA']=sum(x[:4])
        d['Gad']=sum(x[4:6])
        d['SV']=sum(x[7:11])
        for k,r in [('Gria4','other'),('Gria4','Gad'),('Gria4','SV'),('other','SV'),('other','Gad'),('Slc32a1','Gad')]:
            d[k+'/'+r]=d[k]/d[r] if d[r]>0 else np.nan
        return d
    rows=[]
    for label,sel in [('PV',ctx&inh&pv),('SST',ctx&inh&sst)]:
        ix,w,st=match(sel,5,arms,depth,cat)
        arm=arms[ix]
        for group in [src[ix],lit[ix]]:
            for u in np.unique(group):
                take=group==u
                w[take]/=w[take&(arm==0)].sum()
        z=np.stack([a[g][ix]*1.e6/depth[ix] for g in names],axis=1)
        supp=sum(len(set(ids[ix][st==i])-{0})==4 for i in np.unique(st))
        tgt=arm==0
        for mode,data in [('CPM',z),('detected',(z>0).astype(float))]:
            ref=np.stack([np.mean([data[(st==u)&(arm==j)].mean(0) for j in (1,2)],axis=0)
                          for u in st[tgt]])
            assert np.allclose(np.average(ref,weights=w[tgt],axis=0),
                 np.mean([np.average(data[arm==j],weights=w[arm==j],axis=0) for j in (1,2)],axis=0))
            for tag,q in [('all',tgt[tgt])]+[('id'+str(j),ids[ix][tgt]==j) for j in range(1,5)]:
                wt=w[tgt][q]
                gm,cm=[metrics(np.average(matrix[q],weights=wt,axis=0)) for matrix in (data[tgt],ref)]
                for k,v in gm.items():
                    r=v/cm[k] if cm[k]>0 else np.nan
                    rows.append([label,mode,tag,k,q.sum(),wt.sum(),supp,v,cm[k],r if np.isfinite(r) else 'NA'])
    save(out/'fixed.tsv','group unit id metric n weight common_strata guide reference fold',rows)


def transfer(root,out):
    genes='Gria1 Gria2 Gria3 Gria4'.split()
    rows=[]
    for ac,ko,x in split.read(root,genes):
        for pc in (True,False):
            m={gene:sum(y for g,k,y in x.values() if gene==g and (not pc or k=='protein_coding'))
               for gene in genes}
            m['other']=sum(m[g] for g in genes[:3])
            m['Gria4/other']=m['Gria4']/m['other']
            for g,y in m.items():
                assert (y>0).all()
                def fold(q):
                    v=np.log2(y)
                    return 2**(v[ko&q].mean()-v[~ko&q].mean())
                om=[fold(np.arange(len(y))!=i) for i in range(len(y))]
                rows.append([ac,pc,g,fold(y>0),min(om),max(om)])
    save(out/'fixed_bulk.tsv','gse complete_only metric fold low high',rows)


if __name__=='__main__':
    cache,aux,out=map(Path,sys.argv[1:])
    run(cache,aux,out)
    transfer(Path.cwd(),out)
