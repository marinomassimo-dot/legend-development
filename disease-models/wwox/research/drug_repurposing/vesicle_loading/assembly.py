"""Public assembly-factor panel in tissue, same P17 gates and later matched cortical profiles."""
import gzip,json,zlib,sys
from common import *
from match import Screen
from nuclear_balance import gate
import panels
from collections import Counter,defaultdict
new='Dmxl1 Dmxl2 Wdr7 Rogdi Vma21 Tmem199 Ccdc115'.split()
targets=new+' Atp6ap1 Atp6ap2 Atp6v0a1 Atp6v0b Atp6v0c Syp Slc32a1'.split()
def screen(base):
    sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'axonal_reserve_20261225'))
    from fetch import get
    p=base/'mosaic'
    idx=json.loads((p/'index.json').read_text())
    for g in new:get(p,g+'.bin','exprMatrix.bin',idx[g])
    # Reuse verified metadata and matched cell indices from extract.py.
    import runpy
    args=sys.argv[:];sys.argv=['extract.py',str(p),'--classes','--assembly']
    runpy.run_path('extract.py')
    sys.argv=args
    s=Screen(p/'assembly.npz')
    z=np.load(p/'assembly.npz')
    for g in new:s.c[g]=z[g]
    s.c['noSyp']=s.c['sv']-s.c['Syp']
    s.ks=list(s.c);s.cols=np.array([s.c[k] for k in s.ks]).T*1e6/s.dep[:,None]
    inh=z['inh'];s.sites.update(all=s.cx&inh,ex=s.cx&~inh)
    rows=[]
    for site in ('PV','SST','all','ex'):
        for state in [0,1] if site in ('PV','SST') else [0]:
            s.strata(site,5,state)
            ix,weight=s.matched('Wwox')
            a,n=s.by_litter(ix,weight)
            keep=n[0]>0
            x=a[:,keep,:]/n[:,keep,None]
            for g in targets+['sv','noSyp','Wwox']:
                v=x[:,:,s.ks.index(g)]
                ratio=lambda t:t[0].mean()/t[1:].mean() if t[1:].mean()>0 else np.nan
                loo=[ratio(np.delete(v,i,axis=1)) for i in range(v.shape[1])]
                rows.append([site,state,g,len(ix[0]),len(set(s.cat[ix[0],0])),v.shape[1],ratio(v),min(loo),max(loo)])
    save('assembly_cells.tsv','site state gene kept mice litters fold omit_min omit_max',rows)
def pooled(base):
    data=np.load(base/'nuclear.npz')
    z,d,names,arm=(data[k] for k in ('z','d','names','arm'));names=list(names)
    rows=[]
    for info,w in gate(z,d,names,arm):
        for g in targets:
            if names.count(g.upper())!=1:continue
            u=z[names.index(g.upper())]
            val=(u/d*1e6)@w
            rows.append([*info,g,*[u[col>0].sum() for col in w.T],*val,val[1]/val[0] if val[0] else np.nan])
    save('assembly_nuclei.tsv','gate cutoff method control loss support gene ctrl_umi loss_umi ctrl_level loss_level ratio',rows)
def bulk(root):
    import runpy
    sys.argv=['tissue.py',str(root),'--assembly']
    runpy.run_path('tissue.py')
    index=defaultdict(dict);rows=[]
    for r in csv.DictReader(open('assembly_measurements.tsv'),delimiter='\t'):
        index[r['region'],r['library']][r['gene']]=float(r['value'])
    for reg in sorted({i[0] for i in index}):
        rows1=[(title,v) for (region,title),v in index.items() if region==reg]
        y=np.array(['KO' in t.upper() for t,v in rows1])
        for g in targets:
            if g not in rows1[0][1]:continue
            for ref in ('unit','sv','noSyp'):
                v=np.array([v[g]/(1 if ref=='unit' else v['sv']-v['Syp'] if ref=='noSyp' else v['sv']) for t,v in rows1])
                fold=lambda x,k:x[k].mean()/x[~k].mean() if x[~k].mean()>0 else np.nan
                loo=[fold(np.delete(v,i),np.delete(y,i)) for i in range(len(v))]
                rows.append([reg,g,ref,sum(~y),sum(y),fold(v,y),min(loo),max(loo)])
    save('assembly_bulk.tsv','region gene ref n_ctrl n_loss fold omit_min omit_max',rows)
if __name__=='__main__':
    cache=Path(sys.argv[1]);root=Path(sys.argv[2])
    pooled(cache)
    bulk(root)
    screen(cache)
