"""Descriptive cargo sorting screen, independent study families retained separately."""
from iso import *
import mixture as mx
import organoids as org
from nuclear_balance import gate
from match import Screen
import zlib
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'axonal_reserve_20261225'))
from fetch import get

sets={'AP3B':'Ap3m2 Ap3b2','AP3A':'Ap3m1 Ap3b1','AP3shared':'Ap3d1 Ap3s1 Ap3s2','AP2':'Ap2m1 Ap2b1 Ap2a1 Ap2s1',
      'SV':'Syp Sv2a Vamp2 Syn1','GAD':'Gad1 Gad2','aux':'Dnajc6 Hspa8','clathrin':'Cltc Clta Cltb',
      'other':'Wwox Slc32a1 Syt1 Syt2 Snap25 Gak Synj1 Lrrk2 Atp6v0d1 Atp6v1a Atp6v0a1 Atp6v1g2'}
genes=' '.join(sets.values()).split()
def score(v):
    x=dict(v)
    for k,t in sets.items():
        if k!='other':x[k]=sum(v[g] for g in t.split())
    pairs={k+'_'+h:(x[k]/x[h] if np.all(x[h]>0) else np.full_like(x[k],np.nan,dtype=float))
           for k in ('AP3B','Ap3m2','Ap3b2','AP2','Ap2m1','Slc32a1','Dnajc6','Synj1','Atp6v0a1')
           for h in ('SV','GAD','AP3A','clathrin')}
    x.update(pairs)
    return x
def prep(prev,cache):
    p=prev/'mosaic'
    index=json.loads((p/'index.json').read_text())
    out=cache/'mosaic'
    out.mkdir(exist_ok=True)
    for g in genes:
        target=p if (p/(g+'.bin')).is_file() else out
        get(target,g+'.bin','exprMatrix.bin',index[g])
def main(root,prev,cache):
    prep(prev,cache)
    mx.marks={'panel':' '.join(genes)}
    def saveas(p,h,d):save(p.replace('mixture','cargo'),h,d)
    mx.save=saveas
    mx.extract(root)
    rows=[]
    def add(group,data,idx):
        for k,v in score(data).items():
            rows.append([group,k,len(idx[0]),len(idx[1]),*omit(v,idx)[:5]])
    raw=mx.read('cargo_markers.tsv')
    names1=mx.read('a1_tpm.tsv')
    for group in ['Syn_H','Syn_C','Nestin_H','global_H']:
        names=[r['sample'] for r in names1 if r['group']==group and r['category']=='total']
        idx=([i for i,n in enumerate(names) if 'Ctrl' in n or n.startswith('WT')],[i for i,n in enumerate(names) if 'KO' in n])
        v=defaultdict(lambda:np.zeros(len(names)))
        for r in raw:
            if r['sample'] in names:v[r['gene']][names.index(r['sample'])]=float(r['TPM'])
        assert set(v)==set(genes),set(genes)-set(v)
        add(group,v,idx)
    org.wanted={g.upper() for g in genes}
    runs,y,total=org.mapping(root)
    add('organoid',{g:y[g.upper()]*1e6/total for g in genes},([0,1],[2,3,4,5]))
    save('cargo_bulk.tsv','site feature n0 n1 ctrl_mean loss_mean fold omit_min omit_max',rows)
    p47(root)
    pools(prev)
    guides(prev,cache)
def p47(root):
    path=root/'deepening_downloads/gse215425'
    with gzip.open(next(path.glob('GSE215425_processed*.gz')),'rt')as f:raw=list(csv.reader(f,delimiter='\t'))
    names=raw[0][2:];matrix=np.array([r[2:] for r in raw[1:]],float)
    symbols=[r[1] for r in raw[1:]]
    rows=[]
    for region in ('HPC','PFC','CTX','CB'):
        use=np.array([n.startswith(region+'_') for n in names])
        y=np.array(['P47T/P47T' in n for n in names])[use]
        suffix=[n.split('_')[-1] for n in np.array(names)[use]]
        m=np.array([u[0]=='M' for u in suffix])
        a=matrix[:,use];l=np.log2(a[a.min(1)>0])
        offset=np.median(l-l.mean(1,keepdims=True),axis=0)
        assert all(symbols.count(g)==1 for g in genes)
        for k,v in score({g:a[symbols.index(g)]/2**offset for g in genes}).items():
            if min(v)<=0 or not np.isfinite(v).all():continue
            def effect(j):
                inc=(np.arange(len(v))!=j)
                sets=[(np.log2(v[inc&y&s]),np.log2(v[inc&~y&s]))for s in (m,~m)]
                if any(min(len(b),len(c))==0 for b,c in sets): return np.nan
                return 2**np.mean([b.mean()-c.mean() for b,c in sets])
            loo=np.array([effect(j)for j in range(len(v))])
            rows.append([region,k,sum(~y),sum(y),effect(-1),np.nanmin(loo),np.nanmax(loo),np.isfinite(loo).sum()])
    save('cargo_p47.tsv','site feature n0 n1 fold omit_min omit_max valid',rows)
def pools(prev):
    m=np.load(prev/'nuclear.npz')
    z,d,names,arm=(m[k]for k in ('z','d','names','arm'));names=list(names)
    a=np.stack([z[names.index(g.upper())] for g in genes])
    rows=[]
    for q,w in gate(z,d,names,arm):
        v=score(dict(zip(genes,a@(w*1e6/d[:,None]))))
        for k,(b,c) in v.items():
            n=[a[genes.index(k),w[:,i]>0].sum()for i in [0,1]]if k in genes else ['-','-']
            rows.append([*q,k,*n,b,c,c/b if b else np.nan])
    save('cargo_pools.tsv','site depth match n0 n1 support feature ctrl_UMI loss_UMI ctrl loss fold',rows)
def guides(prev,cache):
    # Use the same public guide assignments and strata as vesicle_loading/uncoat.py.
    p=prev/'mosaic'
    s=Screen(p/'routes.npz');c=np.load(p/'routes.npz')
    meta={i['name']:i for i in json.loads((p/'dataset.json').read_text())['metaFields']}
    def load(k):return np.frombuffer(gzip.decompress((p/(k+'.gz')).read_bytes()),meta[k]['arrType'].lower())
    def member(k,t):return np.isin(load(k),[[a for a,n in meta[k]['valCounts']].index(g) for g in t.split()])
    keep=member('gene_target','Wwox Non_target Safe_target')&member('region_level2','Isocortex HIP')&member('neuron_type','GABA Glut')
    assert np.array_equal(load('gene_target')[keep],s.tag) and np.array_equal(load('numRNAUMIs')[keep],s.dep)
    values=[];source=[]
    for g in genes:
        f=p/(g+'.bin')
        if not f.exists():f=cache/'mosaic'/(g+'.bin')
        source.append([g,digest(f)])
        b=zlib.decompress(f.read_bytes());pos=2+int.from_bytes(b[:2],'little')
        assert b[2:pos].decode()==g
        v=np.expm1(np.frombuffer(b,dtype='<f4',offset=pos)[keep].astype(float))*s.dep/10000
        assert np.max(abs(v-np.rint(v)))<.001
        values.append(np.rint(v))
    save('cargo_guide_inputs.tsv','feature sha256',source)
    s.cols=np.column_stack(values)*1e6/s.dep[:,None]
    inh=c['inh']
    s.sites.update(ex=s.cx&~inh,all=s.cx&inh,hipEx=~s.cx&~inh,hip=~s.cx&inh)
    rows=[]
    for site in s.sites:
        for state in ([0,1] if site=='PV' else [0]):
            s.strata(site,5,state)
            idx,w=s.matched('Wwox')
            a,n=s.by_litter(idx,w)
            present=n[0]>0
            assert np.allclose(n,n[:1])
            z=a[:,present]/n[:,present,None]
            def metrics(pp):return score(dict(zip(genes,pp.mean(1).T)))
            obs=metrics(z)
            drop=[metrics(np.delete(z,i,axis=1)) for i in range(z.shape[1])]
            for key,vals in obs.items():
                for j,ct in enumerate(['non','safe'],1):
                    def div(v):return v[0]/v[j] if v[j]>0 else np.nan
                    loo=[div(r[key]) for r in drop]
                    rows.append([site,state,key,ct,len(idx[0]),sum(w[0]),len(set(s.cat[idx[0],0])),z.shape[1],div(vals),np.min(loo),np.max(loo)])
    save('cargo_guide.tsv','site state feature control retained support mice litters fold omit_min omit_max',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
