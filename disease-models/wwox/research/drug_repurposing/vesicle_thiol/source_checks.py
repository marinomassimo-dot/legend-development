"""Reconcile published F result with unequal variance. Keep excitatory events separate."""
from slice_check import read,Path,sha,np,sys,write
from math import gamma,pi,sqrt
from tools_vt import load
def two_tail(t,nu):
    # Transform the positive tail with theta=atan(t/sqrt(nu)).
    x,w=np.polynomial.legendre.leggauss(96)
    a=np.arctan(abs(t)/sqrt(nu));b=pi/2
    return (b-a)*gamma((nu+1)/2)/(sqrt(pi)*gamma(nu/2))*sum(w*np.cos(a+(b-a)*(x+1)/2)**(nu-1))
def run(path):
    assert sha(path)=='2735a0fc8f4cbd28300ebada134a409da4d22bb49fe9ffb47e61812a90145811'
    (_,wb),(_,fr),(_,am),(_,pp)=read(path,[11,18,19,20])
    assert abs(two_tail(1,1)-.5)<1e-12
    ans=[]
    for a,b in zip('CEGIKMOQS','DFHJLNPRT'):
        x,y=[np.array([wb[col+str(i)]for i in range(6,n+6)])for col,n in ((a,6),(b,5))]
        gap=x.mean()-y.mean()
        A=x.var(ddof=1)/6;B=y.var(ddof=1)/5
        df=(A+B)**2/(A*A/5+B*B/4)
        t=gap/sqrt(A+B);pooled=gap/sqrt((30*A+20*B)/9*(1/6+1/5))
        ans.append((wb[a+'4'],6,5,np.std(x,ddof=1),np.std(y,ddof=1),t,df,two_tail(t,df),pooled,two_tail(pooled,9)))
    write('shaft_test','gene ref_n test_n ref_sd test_sd Welch_t Welch_df Welch_p pooled_t pooled_p',ans)
    sensitivity=[];d=load('slice_groups.tsv','measure arm')
    for key in ('V1D','assembled'):
        for tr in ('upper','lower'):
            x,y=[d[key,k]for k in ('challenge',tr)]
            n,m=int(x['n']),int(y['n'])
            A=float(x['sd'])**2/n;B=float(y['sd'])**2/m
            df=(A+B)**2/(A*A/(n-1)+B*B/(m-1))
            delta=float(y['mean'])-float(x['mean'])
            t=delta/sqrt(A+B);p=two_tail(t,df)
            sensitivity.append([key,tr,n,m,delta,t,df,p,min(1,6*p),float(y['omit_min'])-float(x['omit_max'])])
    write('slice_unequal','measure arm n_challenge n_arm delta t df raw adjusted_six worst_joint_omission',sensitivity)
    out=[]
    def row(wb,i,start,n):
        cols=list('ABCDEFGHIJKLMNOPQRSTUVWXYZ')+['A'+k for k in 'ABCDEFG']
        return np.array([wb[t+str(i)]for t in cols[start-1:start-1+n]])
    for model,i,sa,sb,n in [('nonTg',5,4,12,8),('5xFAD',6,20,27,7)]:
        for unit,wb in [('frequency_Hz',fr),('amplitude_pA',am)]:
            x,y=[row(wb,i,start,6)for start in (4,10)]
            out.append((model,unit,None,len(x),x.mean(),y.mean(),y.mean()-x.mean(),None))
        for k in range(5,10):
            x,y=[row(pp,k,start,n)for start in (sa,sb)]
            out.append((model,'PPR',pp['C'+str(k)],len(x),x.mean(),y.mean(),y.mean()-x.mean(),x.mean()/y.mean()))
    write('shaft_events','group measure ms cells before after delta illustrative_P1_ratio_for_constant_P2',out)
if __name__=='__main__':run(Path(sys.argv[1]))
