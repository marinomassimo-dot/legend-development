"""Re-derive disjoint populations from the public vectors. Calibrate bins before selecting guide groups."""
import ion, numpy as np, gzip,json,zlib
from tools_vt import *
from mosaic import animals
markers={'PV':'Pvalb Kcnc1 Kcnc2','E':'Snap25 Syt1 Stxbp1','I':'Gad1 Gad2','nonPV':'Gad1 Gad2'}
panels={'GSH':'Gss Gclc Gclm Gsr Gpx1','ves':'Syp Sv2a Vamp2 Syn1'}
terms='Wwox Atp6v0c Atp6v1a Atp6v0a1 Atp6v0d1 Hcn1 Hcn2 Pde4b Pde4d Slc9a9 Syp Atp6v1b2 Gclc Gclm Gsr Gss Gpx1 GSH ves'.split()
targets=ion.targets
def band(a,n):return np.searchsorted(np.quantile(a,np.arange(1,n)/n),a)
def loadall(p,r,m,d):
    src={q['file']:q['sha256']for q in tsv('ion_sources.tsv')}
    def get(f):
        h=next(t/f for t in (p,r,m) if (t/f).exists())
        assert sha(h)==src[f]
        return h
    meta=json.loads(get('dataset.json').read_text())
    idx=json.loads(get('index.json').read_text())
    info={q['name']:q for q in meta['metaFields']}
    def vec(k):
        x=np.frombuffer(gzip.decompress(get(k+'.gz').read_bytes()),info[k]['arrType'].lower())
        assert len(x)==meta['sampleCount'];return x
    def names(k):return [a for a,n in info[k]['valCounts']]
    tag=vec('gene_target');region=vec('region_level2');nt=vec('neuron_type')
    lab=names('gene_target')
    vr=names('region_level2');vsub=names('predicted_subclass')
    assert lab[2:4]==['Non_target','Safe_target']
    sub=vec('predicted_subclass')
    pv=sub==vsub.index('052 Pvalb Gaba')
    inh=nt==names('neuron_type').index('GABA')
    exc=nt==names('neuron_type').index('Glut')
    srcid=vec('source')
    b=vec('batch');group=vec('predicted_group')
    reg=animals(get('media-3.xlsx'))
    fam=np.array([reg[s][0]for s in names('source')])[srcid]
    age=np.array([reg[s][2]for s in names('source')])[srcid]
    dep=vec('numRNAUMIs');gu=vec('guideUMIs')
    assert int(gu[tag>=2].min())>=3
    ng=vec('num_genes');mt=vec('pct_mt')
    def cpm(g):
        f=get(g+'.bin')
        assert idx[g][1]==f.stat().st_size
        v=zlib.decompress(f.read_bytes());j=2+int.from_bytes(v[:2],'little')
        assert v[2:j].decode()==g
        xx=np.frombuffer(v,dtype='<f4',offset=j)
        assert xx.shape==tag.shape
        y=np.expm1(xx.astype(float))*dep/10000
        assert np.min(y)>=0 and np.abs(y-np.rint(y)).max()<.001
        return np.rint(y)*1e6/dep
    known=(tag>=2)&(region!=vr.index(''))
    active=np.isin(tag,[2,3,*map(lab.index,targets)])
    allstates={};counts=[];cuts=[]
    groups={}
    for s,sel in [('PV',inh&pv),('I',inh),('nonPV',inh&~pv),('E',exc)]:
        marks=markers[s]
        if marks not in allstates:allstates[marks]=sum(np.log1p(cpm(g)/10)for g in marks.split())
        for part,chosen in [('discovery',region==vr.index('Isocortex')),('external',region!=vr.index('Isocortex'))]:
            ix=np.flatnonzero(sel&known&chosen)
            k=active[ix];ii=ix[k]
            x=dict(i=ii,t=tag[ii],names=lab,region=region[ii],areas=vr,sub=sub[ii],subnames=vsub,m=srcid[ii],l=fam[ii],age=age[ii],batch=b[ii],group=group[ii],dep=dep[ii])
            for q,v,n in [('depth',dep,5),('depth2',dep,2),('guide',gu,3),('state',allstates[marks],3),('mt',mt,2),('det',ng/dep,2)]:
                v0=v[ix];x[q]=band(v0,n)[k]
                for i,u in enumerate(np.quantile(v0,np.arange(1,n)/n)):cuts.append([part,s,q,len(ix),i+1,u])
            groups[part,s]=x
            for g in ['Non_target','Safe_target',*targets]:
                a=ii[tag[ii]==lab.index(g)]
                counts.append([part,s,g,len(ix),len(a),len(set(srcid[a])),len(set(fam[a])),len(set(region[a]))])
    del allstates
    lower=sorted(set(terms)-set(panels)|set(' '.join(panels.values()).split()))
    for g in lower:
        raw=cpm(g)
        for key,x in groups.items():x[g]=raw[x['i']]
    t=d/'cross';t.mkdir(exist_ok=True)
    for (pt,s),x in groups.items():
        for k,expr in panels.items():x[k]=sum(x[g]for g in expr.split())
        np.savez(t/(pt+s+'.npz'),**x)
    write('slice_counts','part site guide all_profiles eligible mice litters regions',counts)
    write('slice_bins','part site measure n cut_index boundary',cuts)
if __name__=='__main__':loadall(*map(Path,sys.argv[1:]))
