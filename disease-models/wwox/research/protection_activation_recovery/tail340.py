"""Kinetic sensitivity illustration, no WWOX parameter fit. Run tail340.py OUT."""
import sys,math,csv
from pathlib import Path
def run(folder):
    ctrl=29.35;alt=22.64;amplitude=1.24;factor=25.4/20.2
    periods=(20,40,50,100,200)
    rows=[]
    for f,s in [(10,40),(15,45),(20,50)]:
        def components(tau):
            v=(tau-f)/(s-f)
            assert 0<v<1 and abs((1-v)*f+v*s-tau)<1e-10
            return [(1-v,f),(v,s)]
        for label,mean,gain,mult in [('reference',ctrl,1,1),('short',alt,amplitude,1),
                                     ('scaled',alt,amplitude,factor),('fewer',ctrl,.75,1),('fewer_scaled',ctrl,.75,factor)]:
            parts=components(mean)
            def value(t):return gain*sum(y*math.exp(-t/(tau*mult))for y,tau in parts)
            def tail(t):return gain*sum(y*tau*mult*math.exp(-t/(tau*mult))for y,tau in parts)
            assert abs(tail(0)-gain*mean*mult)<1e-9
            for period in periods:
                leftover=sum(value(i*period)for i in range(1,8))
                closed=gain*sum(y*sum(math.exp(-i*period/(tau*mult))for i in range(1,8))for y,tau in parts)
                assert abs(leftover-closed)<1e-9
                rows.append([f,s,label,period,parts[1][0],value(0),tail(0),tail(40),value(period),leftover])
    with open(folder/'tail340.tsv','w')as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow('fast slow setting interval slow_share peak area tail40 before_second before_eighth'.split())
        for row in rows:w.writerow([format(v,'.8g')if isinstance(v,float)else v for v in row])
if __name__=='__main__':run(Path(sys.argv[1]))
