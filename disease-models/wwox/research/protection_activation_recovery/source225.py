"""Identify the source vulnerability of a held-out marker sum.
From repo root: python3 source225.py PUBLIC_CACHE OUT
"""
import gzip,json
from refine224 import *
from repeated216 import tagsets,design,REGIONS
from gated217 import rho
import core207 as ix
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
targets='Sncg Col14a1 Gpr6 Pde11a Crispld1 Mia Drd2 Ppp1r1b Adora2a Rgs9 Lamp5 Slc32a1 Sst Pvalb Slc6a1 Vip Gabra5 Reln Wwox Gad2 Gad1'.upper().split()
panel={group:[r['gene']for r in read('top224.tsv')if r['target']==group and int(r['rank'])<=5]for group in ['Other','Lamp5']}
d2=['DRD2','PPP1R1B','ADORA2A','RGS9']
def compare(out):
    labs,table=counts()
    tags=tagsets(labs)[0]
    mut=labels(['CTX_'+s for s in tags])[0]
    fr=[];scores=[];assoc=[];fit=[]
    for reg in REGIONS[:3]:
        idx=design(labs,tags,[reg])[0]
        x={k:v[idx] for k,v in table.items()}
        pos=np.log2(np.stack([v for v in x.values()if v.min()>0]))
        scale=2**np.median(pos-pos.mean(1,keepdims=True),0)
        z={g:x[g]for g in targets}
        if np.all([min(x[g])>0 for g in d2]):z['D2panel']=np.exp(np.mean([np.log(x[g])for g in d2],axis=0))
        for key,gs in panel.items():
            total=sum(x[g.upper()]for g in gs)
            z[key]=total
            for g in gs:
                if min(total)>0:
                    pct=x[g.upper()]/total
                    fr.append([reg,key,g,pct[~mut].mean(),pct[mut].mean(),min(pct),max(pct)])
            z[key+'-without-Gpr6']=total-x['GPR6']
        for k,v in z.items():
            if min(v)<=0:continue
            for h,ref in [('scale',scale),('Slc32a1',x['SLC32A1']),('Sst',x['SST']),('D2panel',z.get('D2panel'))]:
                if ref is None or min(ref)<=0:continue
                scores.append([reg,k,h,*test(np.log2(v/ref),tags)])
            b=z['GPR6']/scale
            for m,name in [(mut,'P47T'),(~mut,'WT'),(mut|~mut,'both')]:
                assoc.append([reg,k,name,rho(b[m],(v/scale)[m])])
        if reg!='CTX':continue
        for key,gs in panel.items():
            for drop in ['none',*gs]:
                names=[g for g in gs if g!=drop]
                mark=sum(x[g.upper()]for g in names)
                measure=test(np.log2(mark/x['SLC32A1']),tags)[0]
                for area,lo in product(['VISp','ALM'],[.05,0]):
                    cc=['Pvalb','Sst','Vip','Other']
                    mat=np.array([[float(r[g])for g in ['Gad2','Gad1','Slc6a1','Slc32a1','Pvalb','Sst','Kcnc1']]for r in read('profiles223.tsv')if r['area']==area and r['mode']=='reads'and r['subclass']in cc])
                    extra=np.array([sum(float(r['cpm'])for r in read('marker224.tsv') if r['area']==area and r['cell']==cell and r['target']==key and r['gene']in names)for cell in cc])
                    ref=np.column_stack([mat,extra])/mat[:,3,None]
                    yy=np.r_[endpoints()['P47T',-1],measure]
                    r=refine(ref,yy,list(range(5)),.1,lo)
                    fit.append([key,drop,area,lo,measure,*r])
    save(out,'shares','region marker_set gene WT P47T smallest largest',fr)
    save(out,'series','region gene ref fold low high male female sexfold extreme assignments',scores)
    save(out,'rho','region gene group rank_Gpr6',assoc)
    save(out,'omission','panel gene_out area floor observed outcome checked depth ko_pv ko_sst ko_vip ko_other wt_pv wt_sst wt_vip wt_other gad gat pv kv new',fit)
def mosaic(cache,out):
    old=ix.statecell.inputs
    def inputs(path):
        old(path)
        ix.check(path,'extra225.sha256')
        names={z.upper():z for z in 'Sncg Col14a1 Gpr6 Pde11a Crispld1 Mia Drd2 Ppp1r1b Adora2a Rgs9 Lamp5 Slc32a1 Sst Pvalb Slc6a1 Vip Gabra5 Reln Wwox Gad2 Gad1'.split()}
        return [names[k] for k in targets]
    try:
        ix.statecell.inputs=inputs
        _,_,a,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=ix.statecell.load_arms(cache)
    finally:ix.statecell.inputs=old

    fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    def label(k):return [g for g,n in fields[k]['valCounts']]
    def m(k):return np.frombuffer(gzip.decompress((cache/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
    use=np.isin(m('gene_target'),[label('gene_target').index(g)for g in ['Wwox','Non_target','Safe_target']])
    reg=np.array(label('region_level2'))[m('region_level2')[use]]
    sub=np.array(label('predicted_subclass'))[m('predicted_subclass')[use]]
    assert np.array_equal(reg=='Isocortex',ctx)
    masks={'CTX':ctx,'HIP':hip,'STRd':reg=='STRd','STRv':reg=='STRv','GABA':ctx&inh,'Glut':ctx&exc,'NonNeuron':ctx&nn}
    for key in ['Lamp5','Sst','Sncg','Pvalb','Vip']:
        masks[key]=inh&ctx&np.array([key in s.split()for s in sub])
    masks['Other']=ctx&inh&~(masks['Pvalb']|masks['Sst']|masks['Vip'])
    r=[];u=[];ix.genes=targets;ix.pairs=[]
    for cl,mask in masks.items():
        for k in (1,2):
            z=mask&(a==k)
            if not z.any():continue
            for j,g in enumerate(targets):
                r.append([cl,k,g,z.sum(),(x[z,j]>0).sum(),x[z,j].sum(),1e6*x[z,j].sum()/d[z].sum(),1e6*(x[z,j]/d[z]).mean()])
            matched=ix.match(a,d,cat,mask,k,5)
            if len(set(lit[p[0]]for p,q in matched))<2:continue
            rows=[(p,q,min(len(p),len(q)))for p,q in matched]
            v,b,h,raw,w,l,n=ix.summarize(rows,x,d,lit)
            for i,g in enumerate(targets):
                t=h[:,i];f=t[np.isfinite(t)]
                u.append([cl,k,g,l,w,n,*[z[i]for z in raw],v[i],b[i],len(f),min(f,default=np.nan),max(f,default=np.nan)])
    save(out,'source','region_class control gene n positive umi pooled_CPM mean_CPM',r)
    save(out,'direct','region_class control gene litters weight targets wwox_umi control_umi fold pooled n_omit low high',u)
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    compare(out);mosaic(cache,out)
