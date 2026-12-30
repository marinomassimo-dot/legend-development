"""Public uncoating and coat markers. Same gating and row identity as VL16."""
from common import *
import sys,json,zlib,gzip
from nuclear_balance import gate
from match import Screen
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'axonal_reserve_20261225'))
from fetch import get
cache=Path(sys.argv[1])
p=cache/'mosaic'
index=json.loads((p/'index.json').read_text())
genes='Dnajc6 Hspa8 Cltc Ap2m1 Gak Synj1 Sh3gl2 Dnm1 Slc9a9 Syp Sv2a'.split()
for g in genes:get(p,g+'.bin','exprMatrix.bin',index[g])
save('uncoat_inputs.tsv','feature sha256',[(g,digest(p/(g+'.bin'))) for g in genes])
def score(a):
    x=dict(zip(genes,a))
    coat=x['Cltc']+x['Ap2m1']
    aux=x['Dnajc6']+x['Hspa8']
    return np.r_[a,aux/coat,x['Dnajc6']/coat,x['Hspa8']/coat,x['Dnajc6']/(x['Syp']+x['Sv2a'])]
keys=genes+['joint','auxilin','hsc70','auxilin_SV']
m=np.load(cache/'nuclear.npz')
z,d,names,arm=(m[k] for k in ('z','d','names','arm'));names=names.tolist()
block=np.array([z[names.index(g.upper())] for g in genes])
rows=[]
for info,w in gate(z,d,names,arm):
    if info[1]!=2000:continue
    sums=block@(w*1e6/d[:,None])
    v=np.stack([score(a) for a in sums.T])
    for j,k in enumerate(keys):
        raw=[block[j,w[:,i]>0].sum() for i in (0,1)] if k in genes else ['-','-']
        rows.append([*info,k,*raw,*v[:,j],v[1,j]/v[0,j] if v[0,j]>0 else np.nan])
save('uncoat_pools.tsv','site depth match reference loss support feature ref_umi loss_umi ref_value loss_value fold',rows)
s=Screen(p/'routes.npz');c=np.load(p/'routes.npz')
meta={i['name']:i for i in json.loads((p/'dataset.json').read_text())['metaFields']}
def load(k):return np.frombuffer(gzip.decompress((p/(k+'.gz')).read_bytes()),meta[k]['arrType'].lower())
def labels(k):return [a for a,n in meta[k]['valCounts']]
keep=np.isin(load('gene_target'),[labels('gene_target').index(g) for g in ['Wwox','Non_target','Safe_target']])&np.isin(load('region_level2'),[labels('region_level2').index(k) for k in ('Isocortex','HIP')])&np.isin(load('neuron_type'),[labels('neuron_type').index(k) for k in ('GABA','Glut')])
assert np.array_equal(load('gene_target')[keep],s.tag) and np.array_equal(load('numRNAUMIs')[keep],s.dep)
values=[]
for g in genes:
    b=zlib.decompress((p/(g+'.bin')).read_bytes());pos=2+int.from_bytes(b[:2],'little')
    assert b[2:pos].decode()==g
    v=np.expm1(np.frombuffer(b,dtype='<f4',offset=pos)[keep].astype(float))*s.dep/10000
    assert np.max(abs(v-np.rint(v)))<.001
    values.append(np.rint(v))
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
    z=a[:,present]/n[:,present,None]
    def metrics(pp):return np.stack([score(q) for q in pp.mean(1)])
    obs=metrics(z)
    drop=np.stack([metrics(np.delete(z,i,axis=1)) for i in range(z.shape[1])])
    for j,key in enumerate(keys):
        for k,ct in enumerate(['non','safe'],1):
            fold=obs[0,j]/obs[k,j];loo=drop[:,0,j]/drop[:,k,j]
            rows.append([site,state,key,ct,len(idx[0]),sum(w[0]),len(set(s.cat[idx[0],0])),z.shape[1],fold,loo.min(),loo.max()])
save('uncoat_guide.tsv','site state feature control retained support mice litters fold omit_min omit_max',rows)
