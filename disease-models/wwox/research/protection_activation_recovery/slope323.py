"""Public Allen r2.1 mouse reference. Same inputs as definition311.py, OUT existing scratch directory."""
from definition311 import classify,allocation,select,balanced,Path,np,sys,dump
from receptor308 import baseline,coverage,csv,HERE
from scipy.stats import spearmanr
def go(q,p,out):
    r=classify(q,p,out)
    rows=[]
    for stem in ('clocks311','grid311'):
        assert (out/(stem+'.tsv')).read_bytes()==(HERE/(stem+'.tsv')).read_bytes()
    refs={(t['recipe'],t['clock']):t for t in csv.DictReader(open(HERE/'definition311.tsv'),delimiter='\t')
          if t['path']=='pvalb_E'and t['complete']=='1'and t['overlap']=='0'}
    seen=[]
    for m in ['base','amp']:
        h={}
        for k,sub in r.items():
            if k[0]!='pvalb_E'or set(sub)!={250,4000}:continue
            val=allocation(sub[250],sub[4000],m)
            if val is not None:h[k]=val
        bag=select(h,1);units=sorted(bag)
        a=np.stack([balanced(*bag[k])for k in units])
        for j,c in enumerate(('slope','onset','peak')):
            sig=m,c;u=refs[sig]
            for label,x in [('late_ms',np.median(a[:,j])),('amplitude_mV',np.median(a[:,9])),
                            ('faster',sum(a[:,j]<0)),('larger',sum(a[:,9]>0))]:
                baseline(label,x,float(u[label]),axes=[('connections',len(a))],reference_axes=[('connections',int(u['connections']))],
                         settings=sig,reference_settings=sig,atol=1.1e-7)
            seen.append(sig)
        ids=[k[1] for k in units];usable=np.isfinite(a[:,13])
        for group in ('connection','slice'):
            b=a[usable]
            good=np.asarray(ids)[usable];s=np.unique(good)
            if group=='slice':b=np.stack([b[good==i].mean(0) for i in s]);good=s
            def summary(v):
                up=v[:,13];time=v[:,0];late=v[:,9];first=v[:,11]
                return [len(v),np.median(up),np.median(late),sum(up>0),sum((up>0)&(late>0)),sum((up>0)&(first>0)),
                        sum((up>0)&(late>0)&(first>0)),sum((up>0)&(time<0)),sum((up>0)&(time<0)&(late>0)),
                        spearmanr(up,late).statistic]
            z=summary(b);omit=[summary(b[good!=i])[-1]for i in s]
            rows.append([m,group,len(units),len(s),*z,min(omit),max(omit)])
    assert coverage('definition311',refs,seen,required=['late_ms','amplitude_mV','faster','larger'],available=u)['status']=='complete'
    dump(out/'slope323.tsv','match unit eligible_pairs slices n median_upstroke_change median_late_mV up up_late up_first up_first_late up_earlier up_earlier_late rho_late min_drop_slice max_drop_slice',rows)
if __name__=='__main__':go(*map(Path,sys.argv[1:]))
