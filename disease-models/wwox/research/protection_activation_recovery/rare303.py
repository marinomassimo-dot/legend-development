"""Public Grin2d sensitivity. Run rare303.py UCSC_CACHE OUT with features of class302."""
from mature284 import load,band,weighted,dump,Path,np,sys
import json
def run(cache,out):
    info={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    sub='predicted_subclass'
    def code(k):return np.array([int(v[:3]) if v[:3].isdigit() else -1 for v,n in info[k]['valCounts']])
    def select(ct,pv,sst,raw,match):
        return ct&np.isin(code(sub)[raw(sub)],[4,5,6,7,22,30,52,53])
    x,d,mice,lit,tg,gg,pv,col=load(cache,'class302.sha256',select)
    types=code(sub)[col(sub)]
    ctrl=[gg.index(a)for a in ('Non_target','Safe_target')]
    target=gg.index('Wwox')
    y=x['Grin2d']
    responses=np.column_stack([y*1e6/d,(y>0).astype(float),(y>=2).astype(float),np.minimum(y,1)*1e6/d])
    feature=['cpm','detect','atleast2','cap1']
    rows=[];paired=[];top=[];ref={}
    for group,mask in [('Glut',types<52),('bothI',types>=52)]:
        def quant(a,n):
            z=np.zeros(len(tg),int)
            for c in np.unique(types[mask]):
                b=types==c;z[b]=band(a[b],n)
            return z
        def codes(keys):
            return np.unique(np.column_stack(keys),axis=0,return_inverse=True)[1].ravel()
        use=mask&np.isin(tg,[*ctrl,target])
        keys=[mice,types,col('batch'),quant(d,5),quant(col('guideUMIs'),3)]
        data=[]
        for mode,extra in [('standard',[]),('genes',[quant(col('num_genes'),2)]),('cross',[x['Gad1']>0,x['Pvalb']>0])]:
            i,w,v=weighted(responses,use,tg,ctrl,codes(keys+extra))
            mat=np.zeros((len(tg),1+3*len(feature)))
            mat[i]=np.c_[w,v.reshape(len(w),-1)]
            data.append(mat)
            if mode=='standard':
                val=v[:,0,0]*w
                active=val>0
                t=np.bincount(mice[i],val)
                top.append([group,len(i),w.sum(),int(y[i].sum()),active.sum(),sum(y[i]>=2),sum(t>0),len(set(lit[i[active]])),val.max()/sum(val),t.max()/sum(val)])
        z=np.stack([m[use]for m in data])
        keep=z[:,:,0].min(axis=0)>0
        for mode,j,fixed in [('standard',0,False),('fixed',0,True),('genes',1,True),('cross',2,True)]:
            a=z[j,:,0]>0 if not fixed else keep
            w=z[j,a,0] if not fixed else z[:,a,0].min(axis=0)
            v=z[j,a,1:].reshape(-1,3,len(feature))
            b=np.zeros((int(mice.max())+1,1+3*len(feature)))
            np.add.at(b,mice[use][a],np.c_[w,w[:,None]*v.reshape(len(w),-1)])
            ref[group,mode]=b
            for q,key in enumerate(feature):
                m=(v[:,:,q]*w[:,None]).sum(0)/w.sum()
                rows.append([group,mode,key,len(w),w.sum(),*m,*[m[0]/c if c>0 else np.nan for c in m[1:]]])
    lookup=dict(zip(mice,lit))
    for mode in ('standard','fixed','genes','cross'):
        s=np.stack([ref[k,mode]for k in ('Glut','bothI')])
        ids=np.where(s[:,:,0].min(0)>0)[0]
        L=np.array([lookup[t]for t in ids])
        h=(s[:,ids,1:]/s[:,ids,:1]).reshape(2,len(ids),3,len(feature))
        for k,name in enumerate(feature):
            for j,lab in [(1,'N'),(2,'S')]:
                def ratio(sel):
                    m=h[:,:,:,k][:,sel,:].sum(1)
                    assert m.shape==(2,3)
                    if m[:,j].min()<=0 or m[1,0]<=0:return np.nan
                    v=m[:,0]/m[:,j]
                    return v[0]/v[1]
                vals=[ratio(L!=l)for l in np.unique(L)]
                if mode=="standard" and name=="cpm":
                    assert np.isclose(ratio(np.ones(len(ids),bool)),[0,1.3120316,1.3164377][j])
                paired.append([mode,name,lab,len(ids),len(np.unique(L)),ratio(np.ones(len(ids),bool)),min(vals),max(vals)])
    dump(out/'detector303.tsv','group mode metric n weight W N S W_N W_S',rows)
    dump(out/'contrast303.tsv','mode metric control animals litters quotient min max',paired)
    dump(out/'tail303.tsv','group n weight raw_umi detected multi animals litters top_cell top_animal',top)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
