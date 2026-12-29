"""Cross-plateau stress test and glucose deprivation recovery in two public series.
python3 timed198.py CACHE OUTPUT. Run after plp198.py.
"""
from plp198 import *
def main(d,out):
    r=dict(tables(d))
    result=[];tests=[]
    for n in ('D','E','F','G','H'):
        x=r['Fig3-'+n]
        for cap,atp in zip('BDF','CEG'):
            assert x[5][cap]=='CAP'and x[5][atp]=='ATP'
            g=x[4][cap]
            a,b=[get(r,'Fig3-'+n,k)for k in (cap,atp)]
            assert len(a)==len(b)
            m=b.mean()-a.mean()
            q=interval(a,b)
            result.append([n,g,len(a),a.mean(),b.mean(),m,min(q),max(q)])
    save(out,'reperfusion','panel condition n CAP ATP ATP_less_CAP min_pair max_pair',result)
    data=dict(tables(d,'plp198.sha256'))
    traces={}
    for n in ('4A','4E'):
        for label,t,y,err,count in curves(data,n):
            traces[n,label]=(t,y)
    # Sensitivity to terminal gain, threshold, interpolation and isolated high observations.
    def onset(t,w,f,m,secs,align):
        x=w.mean(0)
        if align=='plateau':
            b=x[(t>=29.75)&(t<=30.25)].mean()
            x=(x-b)/(x[t>=55].mean()-b)
        a=t>=30
        s,q=t[a]-30,x[a]
        for j in np.flatnonzero(q>=f):
            z=np.searchsorted(s,s[j]+secs/60)
            if z>=len(q):break
            if np.all(q[j:z+1]>=f):return s[j]
        return np.nan
    for label in ('control','null'):
        for norm in ('baseline','plateau'):
            for sec in (0,30,60,120):
                for f in (.2,.3,.4,.5,.6,.7,.8):
                    ranges=[]
                    for n in ('4A','4E'):
                        t,y=traces[n,label]
                        ranges.append([onset(t,np.delete(y,j,axis=0)if j>=0 else y,f,n,sec,norm) for j in range(-1,len(y))])
                    a,b=ranges
                    diffs=np.subtract.outer(a[1:],b[1:])
                    tests.append([label,norm,sec,f,a[0],b[0],a[0]-b[0],np.nanmin(diffs)if np.any(np.isfinite(diffs))else np.nan,
                                  np.nanmax(diffs)if np.any(np.isfinite(diffs))else np.nan,np.sum(diffs<0),np.sum(diffs>0),np.sum(~np.isfinite(diffs)),diffs.size])
    save(out,'threshold','model scale seconds fraction ATP CAP lag min max negative positive censored omissions',tests)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
