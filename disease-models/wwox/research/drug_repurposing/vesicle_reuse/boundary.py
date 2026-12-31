"""Audit why a nonpositive estimate may still cross a strict zero guard."""
from paired_summary import *
def process_boundary(work,stage,trials,seed):
    rows=read('contrast_'+stage+'.tsv')
    out=[]
    for i,params in enumerate(grid(stage)):
        r=read(work/'runs'/f'{stage}_{trials}_{seed}_{i}.tsv')
        for k in (0,1):
            d=rows[2*i+k];assert int(d['clock'])==k
            a=dict(zip('pool rate gap bg lag sep'.split(),params));a.update(clock=k,held=d['held'],eligible=d['eligible'])
            z=[t for t in r if t['cls']=='1' and int(t['clock'])==k and int(t['bin'])<8]
            upper=lambda t:float(t['delta'])+3*float(t['se'])
            worst=max(z,key=upper)
            assert abs(upper(worst)-float(d['EtrainsHi']))<1e-8
            a.update(maxMean=max(float(t['delta'])for t in z),minUpper=min(upper(t)for t in z),peakMean=worst['delta'],peakSE=worst['se'],peakWindow=worst['bin'],peakSeries=worst['series'],action=worst['action'],upper=upper(worst),nPositive=sum(float(t['delta'])>0 for t in z))
            out.append(a)
    save('boundary_'+stage+'.tsv',out)
if __name__=='__main__':process_boundary(Path(sys.argv[1]),sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))
