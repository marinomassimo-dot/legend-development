"""Public mouse signals, same inputs as vessel384. CACHE OUT.
Post hoc indexing reconstruction and only known 7-vessel 6-animal sensitivity."""
from vessel384 import *
from itertools import combinations
def check(c,o):
    log=[]
    q=read(c,'dDD_wh')
    for dur,end in [(1,7),(4,9)]:
        def mat(key):
            v=q['D'+str(dur)+key]
            return ((v.T if dur==1 else v)-1)*100
        x,y=mat('bef'),mat('aft')
        for rate in [5,5.0756]:
            lo=round(5*rate)-1
            hi=round(end*rate)
            a=x[:,lo:hi].mean(1);b=y[:,lo:hi].mean(1)
            log.append([dur,rate,lo+1,hi,len(a),a.mean(),a.std(),b.mean(),b.std(),(b-a).mean(),sum(b<a),*bounds(a,b)])
    save(o,'indexing','duration hz start1 stop1 n before sd0 after sd1 delta file_smaller min_smaller max_smaller',log)
    v=read(c,'dDD_optostim')['ves_depth'][7,1]
    assert v.shape==(7,200)
    rows=[]
    for hz in [5,5.0756]:
        t=np.arange(v.shape[1])/hz-9
        for split in [3.4,4.4,5.4,6.4]:
            for skip in [.4,.8,1.2]:
                def mean(a,b):return v[:,(t>=a)&(t<b)].mean(-1)
                a=mean(skip,split);b=mean(split,18.4)
                def metrics(a,b):return [a.mean(),b.mean(),int(sum((a<0)&(b>0))),int(sum(b>a))]
                def group(v,i,j):return np.r_[np.delete(v,[i,j]),(v[i]+v[j])/2]
                w=np.array([metrics(group(a,i,j),group(b,i,j))for i,j in combinations(range(7),2)])
                rows.append([hz,skip,split,*metrics(a,b),*w.min(0),*w.max(0)])
    save(o,'reversal','hz skip split early late crossing increased min_early min_late min_cross min_increased max_early max_late max_cross max_increased',rows)
if __name__=='__main__':check(*map(Path,sys.argv[1:]))
