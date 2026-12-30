"""Illustrations conditional on event-level population moments, not fitted observations."""
import math,csv,itertools
from pathlib import Path
src=Path(__file__).parent
x,s,y,t,f,g=57.3,31.,27.5,19.4,10.3,8.4
def stats(x,s,y,t,f,g):
    c=(s/x)**2
    d=(t/y)**2
    p=g/f
    any_cut=c*(1+d)/(d*(1+c))
    low_cut=c/d
    min_sd=x*math.sqrt(p*d/(1+(1-p)*d))
    return p,any_cut,low_cut,min_sd,p/any_cut
def two(mu,sd,q):
    return mu-sd*math.sqrt((1-q)/q),mu+sd*math.sqrt(q/(1-q))
def check(w,v,m,sd):
    assert math.isclose(sum(w),1)
    assert math.isclose(sum(a*b for a,b in zip(w,v)),m)
    assert math.isclose(sum(a*(b-m)**2 for a,b in zip(w,v)),sd**2)
def run():
    base=(x,s,y,t,f,g)
    with (src/'moment_bounds.tsv').open('w') as stream:
        put=csv.writer(stream,delimiter='\t',lineterminator='\n').writerow
        put(['assumptions','retention','arbitrary_max','lower_tail_max','reference_sd_required','preselection_rate_ratio_min'])
        put(['point',*stats(*base)])
        allstats=list(zip(*(stats(*(a+b for a,b in zip(base,v))) for v in itertools.product((-.05,.05),repeat=6))))
        put(['rounded_min',*map(min,allstats)])
        put(['rounded_max',*map(max,allstats)])
        assert min(allstats[0])>max(allstats[1])
    q=.6
    pre=two(x,s,q)
    check([q,1-q],pre,x,s)
    with (src/'moment_examples.tsv').open('w') as stream:
        put=csv.writer(stream,delimiter='\t',lineterminator='\n').writerow
        put('constructed_model rate input_low input_high lost_fraction detected_low detected_high low_fraction_detected'.split())
        for rate in [g,f,1.2*f]:
            p=g/rate
            r=(q-1+p)/p
            a,b=two(y,t,r)
            assert 4<a<pre[0] and 4<b<pre[1] and math.isclose(p*rate,g)
            check([r,1-r],[a,b],y,t)
            put(['illustration',rate,*pre,1-p,a,b,r])
if __name__=='__main__':run()
