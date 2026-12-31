"""Equal units per acquisition, equal preparation or mouse weights. No independent trial inference."""
from spikes import *
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter='\t'))
def summary(x):
 a=np.array(x,dtype='d')
 assert np.isfinite(a).all() and len(a)
 return dict(n=len(a),up=int((a>1e-10).sum()),tie=int((abs(a)<=1e-10).sum()),q25=round(float(np.quantile(a,.25)),7),median=round(float(np.median(a)),7),q75=round(float(np.quantile(a,.75)),7),mean=round(float(np.mean(a)),7))
def measures(x):
 y=dict(x)
 for k,l in [('R','O'),('O','BO'),('R','BR'),('R','BO'),('BR','BO'),('G','N'),('BG','BN'),('PO','PR'),('G','BG'),('N','BN')]:y[k+'-'+l]=x[k]-x[l]
 y['after_adj']=y['G-N']-y['BG-BN']
 y['RO_adj']=y['R-O']-y['BR-BO']
 return y
def run(rows):
 a=defaultdict(dict);u=[]
 for r in rows:
    a[r['first'],r['area'],r['file'],r['block']][r['slot']]=r
 items=defaultdict(list);pens=defaultdict(list)
 for (first,area,folder,b),d in a.items():
    if b!='active':continue
    targets=a[first,area,folder,'replay']
    for metric in ['p','mean','latency']:
        def fetch(d):
            return measures({k:float(v[metric]) if metric=='latency' else int(v['hits' if metric=='p' else 'spikes'])/int(v['slots'])for k,v in d.items()})
        if any(not v[metric]for kind in (d,targets)for v in kind.values()):continue
        w=fetch(d);s=fetch(targets)
        diff={k:w[k]-s[k] for k in w}
        for b2,m in [('active',w),('replay',s),('change',diff)]:
            for k,x in m.items():items[first,area,metric,b2,k].append(x)
        if metric=='p':
            for label,x in [('active_gain',1),('replay_gain',-1)]:
                q={k:x*v for k,v in diff.items()}
                h=q['R-O']>1e-10;f=q['R']< -1e-10
                pens[first,area,label].append([h,f,h and f,q['R-BO']>1e-10,h and f and q['R-BO']>1e-10,h and f and q['R-O']>=.01 and q['R']<=-.01,h and q['R-BO']< -1e-10])
 out=[]
 for (first,area,k),v in pens.items():
    out.append(dict(first=first,area=area,condition=k,n=len(v),**dict(zip(('gain','loss','both','offgain','both_offgain','both_1pp','gain_offloss'),np.sum(v,axis=0)))))
 return [dict(first=f,area=g,metric=m,block=b,slot=k,**summary(v))for (f,g,m,b,k),v in items.items()],out
if __name__=='__main__':
 p=Path(sys.argv[1]);s,d=run(read(p/'trials.tsv'))
 dump(p/'description.tsv',s);dump(p/'paradox.tsv',d)
