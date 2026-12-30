"""One pool assignment across both polarity acquisitions. No independent confirmation inferred."""
from ion_search import *
from peaks import cor
from assign import supplement
from collections import Counter

def run(d,cache,doc):
    sam=sample(d)
    terms=load('ion_controls.tsv','mode tag')
    a,b=([r for r in terms.values()if r['mode']==m] for m in ['neg','pos'])
    def match(u,v):
        mass=float(u['mz'])
        return abs(float(v['mz'])-mass-2*H)<=5.e-6*mass and abs(float(u['apex'])-float(v['apex']))<=10
    pairs=[(u,v) for u in a for v in b if match(u,v)]
    s,t=(Counter(p[j]['tag'] for p in pairs)for j in range(2))
    nx=len(pairs)
    pairs=[(u,v)for u,v in pairs if s[u['tag']]==t[v['tag']]==1]
    files=sorted(k for k in mapping(d,'neg') if 'Exp'in k)
    labs=[sam[n] for n in files]
    cells=[groups(labs,'KD',g) for g in ('LacZ','AB42')]
    piv=[];raw=[]
    for j,m in enumerate(['neg','pos']):
        with np.load(cache/(m+'.npz'))as q:
            tags=list(q['tags'])
        ids=[tags.index(p[j]['tag']) for p in pairs]
        x=[]
        for n in files:
            with np.load(cache/(m+'_'+n+'.npz')) as q:x.append(q['area'][ids])
        v=np.log2(np.array(x))
        assert np.isfinite(v).all()
        raw.append(v)
        piv.append([rearrangements(v,c) for c in cells])
    target,=[i for i,(u,v) in enumerate(pairs) if abs(float(u['mz'])-306.07653)<.001 and abs(float(u['apex'])-710)<8]
    summary=[];scores=[];pub=[]
    for scale in ['magnitude','pooled_SD','rank']:
        effects=[]
        for sample_set in raw:
            e=[]
            for g,c in enumerate(cells):
                ix=np.concatenate(c)
                data=sample_set.copy()
                if scale=='pooled_SD':
                    data[ix]=data[ix]/np.std(data[ix],axis=0,ddof=1)
                if scale=='rank':
                    assert all(len(set(col))==10 for col in data[ix].T)
                    data[ix]=np.argsort(np.argsort(data[ix],axis=0),axis=0)
                e.append(rearrangements(data,c))
            effects.append(e)
        x,y=effects
        lo=np.minimum(np.minimum(x[0][:,None],x[1][None,:]),np.minimum(y[0][:,None],y[1][None,:]))
        hi=np.maximum(np.maximum(x[0][:,None],x[1][None,:]),np.maximum(y[0][:,None],y[1][None,:]))
        z=np.maximum(0,np.maximum(lo,-hi))
        score=z[0,0,target]
        assert score>0 and z.shape==(252,252,len(pairs))
        count=lambda q:int((q>=score-1.e-10).sum())
        summary.append([scale,nx,len(pairs),int((z[0,0]>1e-10).sum()),score,count(z[0,0]),count(z[:,:,target]),count(z.max(2))])
        for i,(u,v) in enumerate(pairs):
            scores.append([scale,u['tag'],v['tag'],u['mz'],v['mz'],u['apex'],v['apex'],cor(raw[0][:,i],raw[1][:,i]),x[0][0,i],x[1][0,i],y[0][0,i],y[1][0,i],z[0,0,i]])
    for r in supplement(doc,5):
        for i,(u,v) in enumerate(pairs):
            for entry in (u,v):
                mz=float(entry['mz'])
                if abs(float(r['B'])/mz-1)<5.e-6 and abs(float(r['C'])-float(entry['apex']))<5:
                    pub.append([i,entry['mode'],entry['tag'],r['A'],r['B'],r['C'],r.get('F','absent'),r['S'],r['R']])
    write('mode_calibration','scoring pairs unique same_direction anchor_score at_least_anchor single63504 max63504',summary)
    write('mode_ranks','scoring neg pos mz_neg mz_pos apex_neg apex_pos spearman neg_LacZ neg_AB42 pos_LacZ pos_AB42 score',scores)
    write('mode_reported','pair mode tag table4_peak mz rt standard log2_LacZ log2_AB42',pub)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
