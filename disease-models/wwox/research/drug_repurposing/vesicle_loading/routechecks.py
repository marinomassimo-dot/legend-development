"""Supply comparisons by gate. Equal-weight log fold index, not flux or limiting step."""
from resources import *
from match import *
from collections import defaultdict
def gather(folder):
 s=Screen(folder/'mosaic/routes.npz')
 inh=np.load(folder/'mosaic/routes.npz')['inh']
 s.sites.update(ex=s.cx&~inh,all=s.cx&inh,hipEx=~s.cx&~inh,hip=~s.cx&inh)
 cgroups={};bycell=[]
 for site in ('PV','SST','all','ex','hipEx'):
    for state in (0,1):
        s.strata(site,5,state)
        ix,w=s.matched('Wwox')
        a,n=s.by_litter(ix,w)
        keep=n[0]>0
        means=a[:,keep]/n[:,keep,None]
        l=np.arange(keep.sum())
        for g in resources+['Wwox','sv','v0','v1','Atp6v0b','Atp6v1e1']:
            def stats(z):
                v=means[:,z,s.ks.index(g)].mean(1)
                return v[0]/v[1:].mean() if v[1:].mean()>0 else np.nan
            r=stats(l)
            loo=[stats(l!=j) for j in l]
            bycell.append([site,state,g,len(ix[0]),sum(w[0]),len(set(s.cat[ix[0],0])),len(l),r,min(loo),max(loo)])
            if not state:cgroups.setdefault('guide_'+site,{})[g]=r
 save('resource_cells.tsv','site state gene kept support mice litters fold omit_min omit_max',bycell)
 return cgroups

paths={'Gln':'Slc38a1 Gls','Pyr':'Slc16a7 Mpc1 Mpc2','PCr':'Slc6a8 Ckb Ckmt1','B6':'Pdxk Pnpo','glucose':'Slc2a3 Hk1 Pgk1 Pkm'}
def write(folder):
 rows=[]
 cgroups=gather(folder)
 v=defaultdict(dict)
 for r in csv.DictReader(open('routes_measurements.tsv'),delimiter='\t'):
    v[r['region'],r['gene']][r['library']]=float(r['value'])
 for (reg,g),m in v.items():
    if min(m.values())<=0:continue
    def gm(loss):return np.exp(np.mean([np.log(x) for k,x in m.items() if ('ko' in k.lower())==loss]))
    cgroups.setdefault(reg,{})[g]=gm(True)/gm(False)
 for r in csv.DictReader(open('pooled.tsv'),delimiter='\t'):
    if r['ratio']!='NA':
        cgroups.setdefault('nuc_'+r['gate']+'_'+r['method'],{})[r['gene'].capitalize()]=float(r['ratio'])
 for name,c in cgroups.items():
    for path,li in paths.items():
        f=li.split()
        a=np.array([c.get(g,np.nan) for g in f])
        z=np.exp(np.mean(np.log(a))) if min(a)>0 else np.nan
        rows.append([name,path,','.join(f),','.join('%.3f'%v for v in a),z])
 save('route_index.tsv','profile path genes fold_by_gene geometric_mean',rows)
if __name__=='__main__':write(Path(sys.argv[1]))
