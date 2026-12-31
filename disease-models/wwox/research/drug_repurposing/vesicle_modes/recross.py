"""Finite-window high-to-low-to-high events, including zero recrossings."""
from movie import *
def cross(x,h,low=1.5):
    rows,t=x.shape;on=np.zeros(rows,bool)
    st=np.arange(rows);start=np.zeros(rows,int)-1
    cnt=np.zeros(rows,int);hits=cnt.copy()
    lag=np.zeros((rows,t),int)
    for k,j in enumerate(x.T):
        enter=(j>=h)&~on
        leave=(j<=low)&on
        closing=enter&(start>=0)
        lag[st[closing],start[closing]]=k-start[closing]
        lag[leave,k]=t+1
        start[leave]=k
        on[enter]=True;on[leave]=False
        hits+=enter;cnt+=leave
    assert np.all(lag.sum(1)>=cnt)
    return hits,cnt,lag
def resolve(a,h):
    n,cnt,d=a
    win=d.shape[1];left=(d>0)&(np.arange(win)<win-h)
    first=d[np.arange(len(d)),np.argmax(left,1)]
    ok=left.any(1)
    back=ok&(first>0)&(first<=h)
    return ok,back
def assess(a):
    rows=[];paired=[]
    for rule,sel in pick(a).items():
        for mode in ['local','static','raw']:
            v=norm(a,mode)[sel]
            for corr in [0,1]:
                y=nd.uniform_filter1d(v-corr*np.median(v,axis=0),5,axis=1)
                for hi in [3,4,5]:
                    for lab,l,r in [('baseline',44,97),('ATP',104,296),('post',304,496),('late',404,596)]:
                        if lab=='baseline'and np.sum(sel)==0:continue
                        data=cross(y[:,l:r],hi)
                        if lab=='ATP':prev=data
                        n,m,w=data
                        for h in (10,20,40):
                            good,hit=resolve(data,h)
                            complete=w[(w>0)&(w<=w.shape[1])]
                            rows.append([rule,mode,corr,hi,lab,len(n),h*3,(n>0).sum(),(m>0).sum(),m.sum(),len(complete),(w>w.shape[1]).sum(),np.median(complete)*3 if len(complete)else None,good.sum(),hit.sum(),hit.sum()/good.sum()if good.sum()else None,(n>1).sum()])
                            if lab not in ('post','late'):continue
                            old,ok=resolve(prev,h);both=old&good
                            paired.append([rule,mode,corr,hi,lab,h*3,(prev[0]>0).sum(),(n>0).sum(),((n>0)&(prev[0]>0)).sum(),old.sum(),good.sum(),both.sum(),(ok&both).sum(),(hit&both).sum(),(ok&hit).sum(),(ok&~hit&both).sum(),(~ok&hit&both).sum()])
    write('recross','gate mode correct high period sites horizon_s any_high any_decline starts completed truncated median_completed_s eligible first_return frac repeated',rows)
    write('recross_paired','gate mode correct high second horizon_s active1 active2 active_both eligible1 eligible2 eligible_both return1 return2 return_both lose gain',paired)
if __name__=='__main__':assess(get(Path(sys.argv[1])))
