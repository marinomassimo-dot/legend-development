"""When can paired ratio and paired difference have opposite signs?
Use the same cache and output path as trains281.py. No positivity cull on primary.
"""
from trains281 import *
def main(q,out):
    d=defaultdict(Counter)
    for a,t in trains(q):
        if not a['main']:continue
        for hz in [20,50]:
            ok=keep(t,hz,250,2,2)
            if ok.sum()<3:continue
            u,v=t['mv'][ok,:2].T
            assert np.all(u!=0)
            r=v/u
            s=v-u
            b=t['noise'][ok,:2]
            assert np.isfinite(b).all()
            m=med(s)
            alt=med(s-(b[:,1]-b[:,0])*(1000 if a['sign']=='ex'else -1000))
            c=Counter(pairs=1,rev=int((med(r)-1)*m<0),neg=int(min(u)<0),odd=int(len(u)%2),odd_positive=int(min(u)>0 and len(u)%2),
                      baseline_flip=int(m*alt<0),ratio1=int(med(r)>1),gain=int(m>0))
            if c['rev']:
                if min(u)<0:c['rev_neg']=1
                else:c['rev_pos_even']=int(len(u)%2==0)
            for k in ('all',a['label']):
                d[hz,k].update(c)
    keys='pairs rev neg odd odd_positive rev_neg rev_pos_even baseline_flip ratio1 gain'.split()
    rows=[]
    for key,c in sorted(d.items()):
        assert c['rev']==c['rev_neg']+c['rev_pos_even']
        rows.append(list(key)+[c[s]for s in keys])
    dump(out/'reversal281.tsv','hz projection '+' '.join(keys),rows)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
