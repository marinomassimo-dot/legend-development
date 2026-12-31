"""Simultaneous current contrasts. Indices A→X, B→X, A→Y, B→Y.
Time in ms. First response of the second train has its own measured time origin.
"""
from crossrun import *
from slots import dump
from collections import Counter
def paired(row):
 folder=root/'crossed';name=row['ext_id']
 g=[]
 for col in ('postid','post2'):
    rec={}
    with np.load(folder/(name+'.'+str(row[col])+'.npz')) as f:
        for i,m in enumerate(f['meta']):
            s,d,c,rate,gap,own,other,on,h,ph,t=m
            if t not in (-55,-70) or abs(ph-t)>5 or not np.isfinite(ph):continue
            rec[int(s),int(d)]=(m,f['a'][i].astype('d'),f['b'][i].astype('d'))
    g.append(rec)
 for s in sorted(set(k[0] for k in g[0])):
    z=[v.get((s,row[k]))for v in g for k in ('preid','pre2')]
    if not all(z):continue
    m,a,b=map(np.array,zip(*z));t=m[0,-1]
    if not (m[:,-1]==t).all():continue
    assert np.array_equal(m[:2,[0,1,3,4,7]],m[2:,[0,1,3,4,7]])
    yield dict(ext_id=name,pair=row['pair_id'],sweep=s,hold=int(t),gap=round(float(m[0,4]),3),order=int(m[0,7]<m[1,7])),a,b
def mean(a,k,l):return a[...,int(round((100+k)*5)):int(round((100+l)*5))].mean(axis=-1)
def marks(a,b):
 z={}
 for name,v,k in [('first',a,0),('eighth',a,350),('probe',b,0),('pseudo',a,-40)]:
    z[name]=mean(v,k+2,k+8)-mean(v,k-15,k-2)
 for tag,x,y in [('late',410,550),('short',410,470),('end',490,550)]:
    z[tag]=mean(a,x,y)-mean(a,-80,-20)
 return z
def contrasts(x):
 return [*x,x[0]-x[1],x[0]-x[2],x[2]-x[3],x[0]-x[1]-x[2]+x[3]]
names=['AX','BX','AY','BY','driver','target','control','cross']
def run(folder):
 tables=[];scores=[];flow=[]
 for i,r in selected():
    q=root/'crossed'/(r['ext_id']+'.json')
    if not q.exists():continue
    z=json.loads(q.read_text())
    row=dict(index=i,pair=r['pair_id'],ext_id=r['ext_id'],independent=r['independent'],shared=int((Path(os.environ['SYNDB'])/'current'/(r['ext_id']+'.npz')).exists()),status=z.get('skip') or z.get('error') or 'pass',sha256=z.get('sha256',''),both55=0,both70=0)
    flow.append(row)
    if 'audit' not in z:continue
    assert z['multipart8'] and z['ext_id']==r['ext_id']
    if row['shared']:assert z['sha256']==json.loads((Path(os.environ['SYNDB'])/'current'/q.name).read_text())['sha256']
    pool={}
    for m,a,b in paired(r):
        row['both'+str(-m['hold'])]+=1
        for key,x in marks(a,b).items():
            pool.setdefault((m['hold'],key),[]).append(x)
    for (hold,key),vals in pool.items():
        scores.append(dict(index=i,pair=r['pair_id'],independent=r['independent'],hold=hold,window=key,sweeps=len(vals),**dict(zip(names,np.round(contrasts(np.mean(vals,axis=0)),6)))))
 dump(folder/'cross_flow.tsv',flow)
 dump(folder/'currents.tsv',scores)
if __name__=='__main__':run(Path(sys.argv[1]))
