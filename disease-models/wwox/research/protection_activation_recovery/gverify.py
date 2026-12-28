"""Audit public marker contrasts by categorical guide identity. Aggregate results only."""
from supply import weights, expand, guide_meta, match, np, save, Path, sys
import duckdb
import gzip,hashlib


def verify(cache,aux,arms,depth,src,gu,subset):
    for name,digest in [('mouse.parquet','8f02384faf99051ef0e78942b7228e4b16c96572e6baa468443b29956ce1916f'),
                        ('ids.gz','95eb0e66d3409dfc405bf1caf36c73b6ab0ab4780f02577e5c4b63e5154ba98a')]:
        with open(aux/name,'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==digest
    labels=guide_meta(cache)[0]
    f=labels['gene_target']
    tags=np.frombuffer(gzip.decompress((cache/'gene_target.gz').read_bytes()),f['arrType'].lower())
    use=np.flatnonzero(np.isin(tags,[i for i,(tag,_) in enumerate(f['valCounts'])
                                    if tag in ('Wwox','Non_target','Safe_target')]))
    assert len(arms)==len(use)
    ids=dict(zip(use[subset],np.flatnonzero(subset)))
    names={}
    with gzip.open(aux/'ids.gz','rt') as f:
        for i,k in enumerate(f):
            if i in ids:names[k.strip()]=ids[i]
    assert len(names)==len(ids)
    with duckdb.connect(config={'threads':2,'memory_limit':'640MB'}) as db:
        db.execute('create temp table chosen(cell_id varchar)')
        db.executemany('insert into chosen values (?)',[(k,) for k in names])
        data=db.execute("""SELECT cell_id,source,num_rna_umi,guide_umis,guide_call,passes_qc,
                 predicted_subclass_probability,predicted_supertype,gene_target
                 FROM read_parquet(?) inner join chosen using(cell_id)""",[str(aux/'mouse.parquet')]).fetchall()
    assert len(set(t[0] for t in data))==len(data)==len(names)
    codes={g:i+1 for i,g in enumerate(sorted(set(t[4] for t in data if t[-1]=='Wwox')))}
    assert len(codes)==4
    gids=np.zeros(len(arms),dtype=int)
    qual=np.zeros(len(arms))
    passes=np.zeros(len(arms),bool)
    sup={}
    from collections import Counter
    counts=Counter((arms[names[t[0]]],t[-1]) for t in data)
    print('Arm correspondence',len(counts),counts.most_common(7))
    for key,name,d,g,call,qc,p,typ,tag in data:
        u=names[key]
        assert name==labels['source']['valCounts'][src[u]][0] and d==depth[u] and g==gu[u]
        assert (tag==('Wwox','Non_target')[arms[u]] if arms[u]<2 else tag.startswith('Safe_target_'))
        gids[u]=codes.get(call,0)
        qual[u]=p
        passes[u]=qc
        sup[u]=typ
    assert np.array_equal(gids>0,arms==0)
    print('Joined',len(names),'Wwox',sum(arms==0),'QC excluded by arm',np.bincount(arms[subset&~passes]))
    return gids,qual,sup,passes


def run(cache,aux,out):
    a,arms,depth,src,lit,cat,ctx,exc,inh,pv,sst,th,gu=weights(cache)
    a.update(expand(cache,'vpack.sha256',depth))
    a.update(expand(cache,'assembly.sha256',depth))
    codes=[i for i,(l,_) in enumerate(guide_meta(cache)[0]['predicted_subclass']['valCounts'])
            if l.startswith('093 RT-ZI')]
    subset=(arms==0)|(th&inh&np.isin(cat[:,3],codes))|(ctx&inh&(pv|sst))
    gids,qual,sup,passes=verify(cache,aux,arms,depth,src,gu,subset)
    rows=[]
    for label,sel in [('RTZI',th&inh&np.isin(cat[:,3],codes)),('PV',ctx&inh&pv),('SST',ctx&inh&sst)]:
        for tag,test in [('all',sel),('qc',passes),('high',passes&(qual>=.8))]+[
                (mode+str(j),gids==j if mode=='only' else gids!=j)
                for mode in ('only','omit') for j in range(1,5)]:
            use=sel&test if tag in ('qc','high') else sel&((arms>0)|test)
            ix,w,_=match(use,5,arms,depth,cat)
            if not len(ix):continue
            arm=arms[ix]
            for group in [src[ix],lit[ix]]:
                for u in np.unique(group):
                    jj=group==u
                    w[jj]/=w[jj&(arm==0)].sum()
                    assert np.allclose(np.bincount(arm[jj],weights=w[jj]),1)
            def mean(x):
                z=x[ix]*1e6/depth[ix]
                m=np.array([np.average(z[q],weights=w[q]) for j in range(3) for q in [arm==j]])
                return np.array([m[0],m[1:].mean()])
            m={k:mean(a[k]) for k in ('Slc32a1','Pvalb','Wwox','Gria4')}
            m['Slc32a1/Gad']=m['Slc32a1']/mean(a['Gad1']+a['Gad2'])
            m['other']=mean(sum(a['Gria'+str(j)] for j in (1,2,3)))
            m['Gria4/other']=m['Gria4']/m['other']
            s=ix[arm==0]
            for k,(g,c) in m.items():
                rows.append([label,tag,k,len(s),len(set(src[s])),len(set(lit[s])),
                             len(set(sup[i] for i in s)),g,c,g/c if c else 'NA'])
    save(out/'gverify.tsv','group sensitivity gene n mice litters supertypes guide control fold',rows)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))

