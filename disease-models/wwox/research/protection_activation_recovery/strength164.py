"""Directional versus two-sided comparisons. Aggregate t values and counts only."""
import math,sys
from pathlib import Path
from statecell import save

def bilateral(t,df):
    # For even df, integrating the central probability after z=t/sqrt(t^2+df)
    # gives an integral of (1-z^2)^(df/2 - 1) with a polynomial primitive.
    assert df>0 and df%2==0
    m=df//2-1
    def integral(z):
        return sum((-1)**j*math.comb(m,j)*z**(2*j+1)/(2*j+1) for j in range(m+1))
    return 1-integral(abs(t)/math.sqrt(df+t*t))/integral(1.)
def exact(k,l,n):
    total=k+l
    def prob(j):return math.comb(n,j)*math.comb(n,total-j)/math.comb(2*n,total)
    return sum(prob(x) for x in range(max(0,total-n),min(n,total)+1) if prob(x)<=prob(k)+1e-14)
assert abs(bilateral(2.1447866879,14)-.05)<1.e-7
rows=[]
for outcome,t in [('complex_attention',1.78),('creatine_pool',1.83)]:
    q=bilateral(t,14)
    rows.append([25632150,outcome,'paired_t_df14',t,'-',q/2,q])
for outcome,k,l in [('seizure_incidence',2,6),('normal_background',6,4)]:
    rows.append([39644170,outcome,'fisher_7_per_arm',k,l,'-',exact(k,l,7)])
save(Path(sys.argv[1])/'strength164.tsv','pmid measure comparison t_or_first_count second_count directional_p two_sided_p',rows)
