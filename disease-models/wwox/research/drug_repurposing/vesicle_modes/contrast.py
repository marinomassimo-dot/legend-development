"""Reproduce the isocortex calculation independently. Retain the same operator for held-out profiles."""
from external import *
from collections import defaultdict
comparisons={'Atp6v0c':['Wwox','Atp6v0c','ves'],'Hcn2':['Pde4b','Hcn2','Pde4d'],'Slc9a9':['GSH','Slc9a9'],'Wwox':['Wwox','Atp6v0c','Atp6v0d1','Hcn2','Pde4b','GSH','ves']}
for g in 'Atp6v0a1 Atp6v1a Atp6v1b2 Hcn1 Syp'.split():comparisons[g]=[g,'Wwox','Pde4b']
def read(d,part,s):
    with np.load(d/'cross'/(part+s+'.npz'))as f:x=dict(f)
    return x
def bins(x,mode):
    keys=['region','m','batch','group','sub','depth' if mode!='coarse' else 'depth2']
    if mode not in ('depth','state'):keys+=['guide']
    if mode=='state':keys+=['state']
    if mode=='strict':keys+=['mt','det']
    xx=np.stack([x[q]for q in keys],axis=1)
    return xx
def matched(x,mode,g):
    names=x['names'].tolist()
    a=x['t'];b=names.index(g)
    ct=bins(x,mode)
    units=defaultdict(lambda:[[],[],[]])
    for i in np.flatnonzero(a==b):units[tuple(ct[i])][0].append(i)
    for i in np.flatnonzero(a<4):
        k=tuple(ct[i])
        if k in units:units[k][int(a[i])-1].append(i)
    viable=defaultdict(list)
    for k,j in units.items():
        w=min(map(len,j))
        if w:viable[(int(k[0]),int(k[1]),int(x['l'][j[0][0]]),int(x['age'][j[0][0]]))].append((w,[np.array(y)for y in j]))
    return viable
def aggregate(x,v,features):
    out={}
    a=np.stack([x[f]for f in features],axis=1)
    for key,rows in v.items():
        w=sum(u for u,j in rows)
        z=sum(u*np.stack([a[t].mean(axis=0)for t in j])for u,j in rows)/w
        out[key]=(w,z)
    return out
def neat(y):return [float(t)if np.isfinite(t)else None for t in y]
def score(d):
    rows=[];units=[];fold=[];cross=[];audit=[]
    orig=load('ion_anchor.tsv','site guide feature')
    for part in ('discovery','external'):
        data={s:read(d,part,s)for s in ('PV','E','I','nonPV')}
        modes=['guide'] if part=='discovery' else ['guide','state','coarse','strict','depth']
        E=data['E']
        for mode in modes:
            for g,obs in comparisons.items():
                ee=aggregate(E,matched(E,mode,g),obs)
                for s in ('PV','I','nonPV'):
                    x=data[s];ii=aggregate(x,matched(x,mode,g),obs)
                    for group in ('solo','paired'):
                        ids=sorted(ii.keys() if group=='solo' else ii.keys()&ee.keys())
                        if not ids:continue
                        reg,ms,lit,age=np.array(ids).T
                        w=np.array([ii[t][0]if group=='solo' else min(ii[t][0],ee[t][0])for t in ids])
                        arm=np.array([[ii[k][1],ee[k][1] if group=='paired'else ii[k][1]*np.nan]for k in ids])
                        if mode=='guide'and group=='paired'and part=='discovery':
                            value=np.average(arm,weights=w,axis=0)
                            for c,y in enumerate(obs):
                                q=orig[s,g,y]if (s,g,y) in orig else load('ion_target.tsv','mode site guide')['guide',s,g]
                                b0=np.array([float(q[k])for k in ('I','I_NT','I_ST','E','E_NT','E_ST')])
                                err=np.max(abs(b0-value[:,:,c].ravel()));audit.append([g,s,y,err]);assert err<1e-5
                        def balance(id):
                            return w/np.bincount(id,weights=w)[id]
                        if mode=='guide'and part=='external'and g in ('Atp6v0c','Hcn2','Slc9a9','Wwox'):
                            for j,k in enumerate(ids):
                                for c,y in enumerate(obs):
                                    units.append([s,group,g,y,x['areas'][k[0]],*k[1:],w[j],*neat(arm[j,:,:,c].ravel())])
                        opts=[('mass',w),('mouse',balance(ms)),('litter',balance(lit)),('region',balance(reg))]
                        if mode=='guide'and part=='external':
                            opts+=[('area_'+x['areas'][a],w*(reg==a))for a in np.unique(reg)]
                            opts+=[('age_'+str(a),w*(age==a))for a in np.unique(age)]
                        for k,h in opts:
                            a=h>0
                            key=[part,mode,s,group,g,k,len(set(reg[a])),len(set(ms[a])),len(set(lit[a])),w[a].sum()]
                            avg=np.average(arm,axis=0,weights=h)
                            with np.errstate(divide='ignore',invalid='ignore'):
                                ratios=avg[:,0]/avg[:,1:].mean(1)
                                r=ratios[0]/ratios[1]
                            for c,y in enumerate(obs):
                                if part=='discovery' and k!='mass':continue
                                rows.append([*key,y,*neat(avg[:,:,c].ravel()),*neat([*ratios[:,c],r[c]])])
            print(part,mode,len(rows),flush=True)
    write('cross','part mode site group guide weight areas mice litters support outcome I I_NT I_ST E E_NT E_ST I_fold E_fold ratio',rows)
    write('cross_units','site group guide outcome area mouse litter age support I I_NT I_ST E E_NT E_ST',units)
    write('cross_audit','guide site outcome max_abs_cpm',audit)
if __name__=='__main__':score(Path(sys.argv[1]))
