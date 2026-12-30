"""Public aggregate contrast of two assays in Fig. 4, PMID 30874549. CACHE OUT. Python stdlib."""
from pathlib import Path
import math,sys,zipfile,xml.etree.ElementTree as ET
from statistics import mean,median,stdev
from late import source,delta
from isoforms import emit

def get(d):
    source(d)   # verify published digest
    with zipfile.ZipFile(d/'late.xlsx') as b:
        x=ET.fromstring(b.read('xl/worksheets/sheet3.xml'))
        return {c.get('r'):float(c.findtext('{*}v')) for c in x.findall('.//{*}c')
                if c.get('t') in (None,'n') and c.findtext('{*}v')}

def analyze(d,out):
    raw=get(d)
    events=[];stats=[];grid=[];calc=[]
    def record(label,units,v):
        assert len(v)==2
        for group,z in zip(('ref','KCC2'),v):
            assert all(math.isfinite(a) for a in z)
            events.append([label,units,group,len(z),mean(z),stdev(z)/math.sqrt(len(z)),median(z),min(z),max(z)])
        stats.append([label,units,*delta(*v)])
    train=[[[raw[c+str(k)] for c in 'CDEFGHIJKL'] for k in rng] for rng in (range(7,13),range(19,26))]
    assert all(abs(q[0]-100)<1e-8 for m in train for q in m)
    for i in range(10):
        record('pulse_'+str(i+1),'pct_first',[[q[i] for q in m]for m in train])
    for name,i,j in [('first3',0,3),('last3',7,10),('post_first',1,10)]:
        record(name,'pct_first',[[mean(q[i:j]) for q in m] for m in train])
    peak=[[raw[c+str(k)] for k in range(35,42)] for c in 'CE']
    tau=[[raw[c+str(k)] for k in range(120,127)] for c in 'CE']
    record('peak','pA',peak)
    record('tau','s',tau)
    for t in (0,10,20,30,40,50,60,90,120):
        r=98+t//10
        assert raw['B'+str(r)]==t+250
        rec=[[],[]]; q=[[],[]];own=[[],[]];common=[[],[]]
        for j,letters in enumerate(('CDEFGHI','NOPQRST')):
            for c in letters:
                if c+str(r) not in raw:continue
                y=-raw[c+str(r)]; start=-raw[c+'98']
                base=mean([-raw[c+str(k)] for k in range(82,91)]) # matched 90 s at baseline
                rec[j].append(y)
                if start>100:q[j].append((y-100)/(start-100))
                if start>base:own[j].append((y-base)/(start-base))
                if c+'110' in raw and start>100:common[j].append((y-100)/(start-100))
        record('probe_'+str(t),'pct_baseline',rec)
        for z,label in [(q,'initial'),(own,'own90'),(common,'complete120')]:
            if min(map(len,z))>1:record(label+'_'+str(t),'fraction_excess',z)
    # First-order single-pool check. Equal nonnegative pulse loads, instantaneous current a linear decreasing function of prior burden.
    # Previous pulses 100 ms apart. At pulse i, burden from earlier pulses only.
    def retained(tau,i=10):return sum(math.exp(-.1*k/tau) for k in range(1,i))
    for k in (2,3,5,8,9,10):
        a,b=[mean(q[k-1] for q in m) for m in train]
        dt=.1*(k-1)
        for metric,ref,aug in [('mean_tau',*map(mean,tau)),('median_tau',*map(median,tau)),('widest',max(tau[0]),min(tau[1]))]:
            ratio=retained(aug,k)/retained(ref,k)
            bound=math.exp(-dt*(1/aug-1/ref))
            assert 0<bound<=ratio+1e-12
            pred=100-(100-a)*ratio
            maximum=100-(100-a)*bound if a<=100 else None
            grid.append([k,metric,ref,aug,a,b,ratio,bound,pred,maximum])
    for t in (.1,.9,2,3,10,20,30,60):
        p=[mean([math.exp(-t/y) for y in z]) for z in tau]
        calc.append([t,*p,p[0]-p[1]])
    emit(out/'kinetic_window.tsv','pulse basis tau_ref tau_aug measured_ref measured_aug retained_ratio min_retained_ratio predicted_aug maximum_aug_under_assumptions',grid)
    emit(out/'kinetic_units.tsv','endpoint units group n avg sem median min max',events)
    emit(out/'kinetic_contrast.tsv','endpoint units KCC2_minus_ref omit_low omit_high tail_count assignments tail_fraction',stats)
    emit(out/'kinetic_time.tsv','seconds mean_residual_ref mean_residual_KCC2 delta',calc)
if __name__=='__main__':analyze(*map(Path,sys.argv[1:]))
