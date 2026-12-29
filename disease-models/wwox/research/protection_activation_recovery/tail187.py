"""An illustrative identifiability calculation. No empirical fitting or dosing."""
from math import exp
from pathlib import Path
import sys
from iso181 import write_table
def area(events,tau,start,end):
    return sum(a*tau*(exp(-max(0,start-s)/tau)-exp(-max(0,end-s)/tau)) for s,a in events if s<end)
def run(out):
    rows=[]
    for freq in (10,20,40,50,100):
        period=1000/freq
        for n in (1,5,25):
            last=(n-1)*period
            # A unit-amplitude event at each command. A longer decay alone,
            # larger locked release or a second asynchronous component have
            # the same integrated charge by construction. The alternative
            # locations of the delay also yield identical waveforms.
            tau0=6.5;tau1=8.7
            scale=tau1/tau0
            lock=[(i*period,1) for i in range(n)]
            for label,tau,events in [
                ('base',tau0,lock),('decay',tau1,lock),
                ('locked',tau0,[(s,scale) for s,a in lock]),
                ('late',tau0,lock+[(s+12,scale-1) for s,a in lock]),
                ('loss_late',tau0,[(s,.8) for s,a in lock]+[(s+12,scale-.8) for s,a in lock])]:
                total=area(events,tau,0,float('inf'))
                assert abs(total-n*(tau0 if label=='base' else tau1))<1e-8
                early=area(events,tau,0,5)
                late=area(events,tau,last+5,float('inf'))
                post=area(events,tau,last+period,float('inf'))
                residual=sum(a*exp(-(last+period-s)/tau) for s,a in events if s<last+period)
                rows.append([freq,n,label,*[round(x,6) for x in (total,early,late,post,residual)]])
    write_table(out/'tail187.tsv','Hz commands model total first5 after_last5 after_one_period residual_before_next',rows)
if __name__=='__main__':run(Path(sys.argv[1]))
