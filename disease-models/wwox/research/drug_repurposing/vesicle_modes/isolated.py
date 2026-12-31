"""Public S3, Fig.5j summaries and event-time comparison in an isolated VGAT preparation."""
from tools_vt import *
from slice_check import read
from itertools import combinations
from scipy.stats import fisher_exact,ttest_ind
from collections import Counter
import numpy as np
def check(cache):
    src=[cache/f'assay{i}.xlsx' for i in [39828,52562,52563]]
    z=next(iter(read(src[2],[1])))[1]
    obs=[]; rows=[];tests=[];sample=[]; hist=[]
    for i,((tag,r),(sb,h))in enumerate(zip(read(src[0],range(1,5)),read(src[1],range(1,5)))):
        movies,preps,roi,count,early=[int(z[k+str(i+5)])for k in 'NOPQR']
        times=[t for k,t in r.items()if k[0]=='A'and isinstance(t,float)]
        n=20 if i<3 else 10
        a=np.array([[r[c+str(j)]for j in range(2,2+n)]for c in 'DEFGHIJKLM'])
        x=(a<8).sum(1)*100/n
        assert np.all(a>=7)and x.mean()==r['N'+str(n+4)]
        T=[h['B'+str(k)]for k in range(2,62)]
        at=[sum((j<=t<j+1)for t in times) for j in range(60)]
        assert T[7]==early==sum(t<8 for t in times)
        obs.append((count,early,roi,len(times),x))
        rows.append([tag,preps,movies,roi,count,early,len(times),sum(T),sum(at),sum(abs(b-a)for a,b in zip(T,at)),early/count,count/roi,early/roi])
        hist.append([tag,*[sum(7<=t<7+win for t in times)for win in (.5,1,1.5,2,3,5,10,20,30,50)]])
        residual=sum(len(Counter(r.tolist())-Counter(times)) for r in a)
        sample.append([tag,len(times),len(a),a.size,len(set(a.ravel())),len(set(times)),residual,x.mean(),x.std(ddof=1)/np.sqrt(len(x)),100*early/count,100*early/len(times)])
    for i,j in combinations(range(4),2):
        N,H,R,L,a=obs[i];n,h,r,l,b=obs[j]
        def p(f,u,g,v):return fisher_exact([[f,u-f],[g,v-g]]).pvalue
        tests.append([i,j,ttest_ind(a,b).pvalue,p(H,N,h,n),p(H,L,h,l),p(H,R,h,r),p(N,R,n,r)])
    write('isolated_raw','arm preps movies ROI events early time_rows histogram60 timing60 absoluteBinGap perEvent eventsPerROI earlyPerROI',rows)
    write('isolated_window','arm s05 s1 s15 s2 s3 s5 s10 s20 s30 s50',hist)
    write('isolated_draws','arm rawTimeCount subsets draws uniqueTimesInDraws uniqueTimesInSource unmatchedDistinctByDraw meanPercent SE directPercent allTimePct',sample)
    write('isolated_tails','a b t_subsets earlyAmongS3 earlyAmongTime earlyPerROI allPerROI',tests)
    names=['FusionSynchronizationAnalysis','FusionHistograms_DecayConstants','FusionAssay Data Summary']
    write('isolated_input','file member size sha256',[[t.name,k+'.xlsx',t.stat().st_size,sha(t)]for t,k in zip(src,names)])
if __name__=='__main__':check(Path(sys.argv[1]))
