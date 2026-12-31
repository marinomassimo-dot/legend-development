"""Descriptive event sensitivity by recording, not independent event counts."""
from quad import *
from waves import calls,noise,seg,pulse,score
def recordings(inc_pilot=True):
 for j,row in selected():
    if not inc_pilot and not row['independent']:continue
    q=root/'crossed'/(row['ext_id']+'.json')
    if not q.exists():continue
    d=json.loads(q.read_text())
    if not d.get('multipart8') or 'audit' not in d:continue
    items=list(paired(row))
    h={t:[it for it in items if it[0]['hold']==t]for t in (-55,-70)}
    for t,recs in h.items():
        n=len(recs)
        if not n:continue
        info=dict(pair=row['pair_id'],hold=t,n=n,primary=int(row['independent'] and min(map(len,h.values()))>=3),first_A=sum(v[0]['order']for v in recs))
        yield info,np.array([a for m,a,b in recs]),np.array([b for m,a,b in recs])
def estimate(a,b,decay):
 s=score(a,decay);p=score(b,decay)
 # pool pre-command time over both drivers and sweeps, separately per recipient
 scale=noise(s.transpose(1,0,2).reshape(2,-1,s.shape[-1])).repeat(2)
 return s,p,scale
def windows(a,b):
 return dict(base=a[...,seg(-80,-20)],gap=a[...,seg(410,470)],far=a[...,seg(490,550)],first=a[...,seg(.4,6)],last=a[...,seg(350.4,356)],recover=b[...,seg(.4,6)])
def run(folder):
 u=[];scale=[]
 for meta,a,b in recordings():
    for k in (5,10,20):
        s,p,sd=estimate(a,b,k)
        scale.append(dict(**meta,k=k,X=round(sd[0],6),Y=round(sd[2],6)))
        for sign in (1,-1):
            c=calls(sign*s);cp=calls(sign*p)
            for w,z in windows(c,cp).items():
                for h in (3,4,5):
                    y=(z>sd[None,:,None]*h).sum(axis=-1)
                    if w in ('first','last','recover'):y=np.minimum(y,1)
                    vals=y.sum(axis=0)
                    u.append(dict(**meta,k=k,sign=sign,h=h,window=w,**dict(zip(names,contrasts(vals)))))
 dump(folder/'detections.tsv',u);dump(folder/'noise.tsv',scale)
if __name__=='__main__':run(Path(sys.argv[1]))
