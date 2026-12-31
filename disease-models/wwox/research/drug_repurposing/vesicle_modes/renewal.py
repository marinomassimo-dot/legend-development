"""Descriptive renewal sensitivity. X is normalized cargo readiness, not release or measured pH.
For a period t, active X approaches 1 and inactive X approaches 0, potentially infinitely slowly.
Exact discrete recursion on empirical durations. Only the complete-event lists are known.
"""
from observed import *
from math import inf
modes={'reference':(1,1),'restart':(1,.6),'both':(.7,.6),'longer_ON':(1.4,1)}
origins=['new_OFF','random_OFF','new_ON','random_ON','fixed_mix','steady_mix']
def rv(a,w,scale,dx):
    t=a*scale/dx
    assert np.max(abs(t-np.rint(t)))<1e-8
    p=np.bincount(np.rint(t).astype(int),weights=w)
    p/=p.sum()
    s=np.maximum(0,1-p.cumsum())
    ex=np.dot(p,np.arange(len(p)))
    assert np.isclose(ex,s.sum())
    # Uniform within an interval in the long-run conditional state, rounded to the nearest grid step.
    q=(np.r_[0,s[:-1]]+s)/(2*ex)
    assert np.isclose(q.sum(),1)
    return p,q,ex
def comp(a,b,life,leak,dx,tmax):
    # Terminal mean of an affine state. Recurrences are checked at each origin.
    h=round(tmax/dx)
    P=[];S=[]
    for p in (a,b):
        p=np.pad(p,(0,max(0,h+1-len(p))))[:h+1]
        P.append(p)
        S.append(np.maximum(0,1-p.cumsum()))
    D=np.exp(-np.arange(h+1)[None,:]*dx/np.array([leak,life])[:,None])
    Q=(1-D)*np.arange(2)[:,None]
    A=np.array(S)*D
    B=np.array(S)*Q
    edge=[np.flatnonzero(p)for p in P]
    assert not P[0][0] and not P[1][0]
    for j in range(1,h+1):
        for m in range(2):
            ix=edge[m];k=ix[ix<=j]
            if not len(k):continue
            u=A[1-m,j-k]
            A[m,j]+=np.dot(P[m][k],D[m,k]*u)
            B[m,j]+=np.dot(P[m][k],Q[m,k]*u+B[1-m,j-k])
    assert np.min(B)>-1e-9 and np.max(A+B)<1.0000001
    return A,B,D,Q
def residual(A,B,D,Q,q,state):
    n=len(B[0])
    q=np.pad(q,(0,max(0,n-len(q))))[:n]
    return np.maximum(0,1-q.cumsum())*Q[state]+np.convolve(q*Q[state],A[1-state])[:n]+np.convolve(q,B[1-state])[:n]
def profiles(a,b,method,window,life,leak,dx=.1):
    w=lambda d:np.ones_like(d) if method=='raw' else np.maximum(0,(600-d)/(window-d))
    h=np.array([3,6,10,15,20,30,60,90,120])
    result={}
    for label,(on,off) in modes.items():
        p,q,mu=rv(b,w(b),off,dx)
        r,s,mv=rv(a,w(a),on,dx)
        A,B,D,Q=comp(p,r,life,leak,dx,120)
        ro=residual(A,B,D,Q,q,0)
        ra=residual(A,B,D,Q,s,1)
        if label=='reference':base=mv/(mu+mv)
        occ=mv/(mu+mv)
        vals=np.stack([B[0],ro,B[1],ra,base*ra+(1-base)*ro,occ*ra+(1-occ)*ro])
        assert vals.min()>-1e-10 and vals.max()<1.00000001
        if not np.isfinite(leak) and label=='restart':assert (vals[:5]>=baseline[:5]-1e-8).all()
        if label=='reference':baseline=vals
        result[label]=vals[:,np.rint(h/dx).astype(int)]
    return h,result
def run(path):
 data=list(extract(path));rows=[];allsets=[]
 for arm in cols:
    a,b=[row[5]for row in data if row[0]==arm and row[2]=='pre']
    win=900 if arm=='SidK' else 600
    for method in (['raw','window']if win==900 else ['raw']):
        for tag,i,e in [('optical',36.3,26.5),('fast_E',25,7)]:
            for leak in (inf,60,15):
                h,ii=profiles(a,b,method,win,i,leak)
                h,ee=profiles(a,b,method,win,e,leak)
                for k in list(modes)[1:]:
                    for j,origin in enumerate(origins):
                        for l,t in enumerate(h):
                            x,y=ii['reference'][j,l],ee['reference'][j,l]
                            u,v=ii[k][j,l],ee[k][j,l]
                            allsets.append([arm,method,tag,leak,k,origin,t,x,u,u-x,y,v,v-y])
                            if t==30 and tag=='optical' and not np.isfinite(leak) and k!='longer_ON':rows.append(allsets[-1])
 header='baseline method timing off_loss_tau_s scenario start seconds I_base I_model I_diff E_base E_model E_diff'
 write('renewal_30',header,rows)
 out=[]
 for label in list(modes)[1:]:
    for tag in ['optical','fast_E']:
        for leak in (inf,60,15):
            for origin in [*origins,'all']:
                s=[r for r in allsets if r[4]==label and r[2]==tag and r[3]==leak and r[1]=='raw' and (origin=='all' or origin==r[5])]
                x,y=np.array([r[9]for r in s]),np.array([r[12]for r in s])
                out.append([label,tag,leak,origin,len(x),sum(x>1e-9),sum(y>1e-9),sum((x>1e-9)&(y<=1e-9)),sum((x>=.02)&(y<=.005)),*np.quantile(x,[0,.5,1]),*np.quantile(y,[0,.5,1])])
 write('renewal_grid','scenario timing off_loss_tau_s start cases I_positive E_positive I_only I2_Ehalf I_min I_median I_max E_min E_median E_max',out)
if __name__=='__main__':run(Path(sys.argv[1]))
