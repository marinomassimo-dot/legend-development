"""Public group comparisons only. python3 -B lags319.py SOURCE_XLSX OUT using cycle 253 workbook."""
from arrival253 import workbook,PIN,np,hashlib,Path,sys
from interaction249 import dump
from sharing306 import baseline,coverage
import csv
def compare(path,out):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==PIN
    wb=dict(workbook(path))
    ref={row['contrast']:row for row in csv.DictReader(open(Path(__file__).with_name('arrival253.tsv')),delimiter='\t')
         if row['contrast'].startswith(('F3e_93','S2d_IPSC93'))}
    seen=[];sequences={};deltas={};rows=[]
    for panel,page,n,cols in [('F3e_93','Figure 3e',7,'CDEF'),('S2d_IPSC93','Figure S2',6,'BCDE')]:
        assert np.array_equal([wb[page]['A'+str(k)]for k in range(6,n+6)],np.arange(1,n+1))
        z=np.array([[wb[page][c+str(i)]for c in cols]for i in range(6,n+6)],float)
        for label,x in [('first',z[:,:2]),('late',z[:,2:]),('late_minus_first',z[:,2:]-z[:,:2])]:
            key=panel+'_'+label;u=ref[key];seen.append(key)
            for name,val in zip(('before','after','paired_diff'),[*x.mean(0),np.diff(x,axis=1).mean()]):
                baseline(name,val,float(u[name]),axes=[('records',n)],reference_axes=[('records',int(u['recordings']))],settings=key,reference_settings=u['contrast'],atol=6e-8)
        d=z[:,[1,3]]-z[:,[0,2]]
        assert (d>0).all()
        sequences[panel]=z
        deltas[panel]=d
        for slack in [0,.001,.0025,.005,.01,.02]:
            # Artificial stress: each of the four times can shift by +/-slack ms. Not an error model.
            lo=(d[:,1]-2*slack)/(d[:,0]+2*slack)
            hi=(d[:,1]+2*slack)/(d[:,0]-2*slack)
            rows.append([panel,n,slack,min(lo),max(hi),sum(lo>4),sum(hi<4)])
    assert coverage('arrival253',ref,seen,required=['before','after','paired_diff'],available=next(iter(ref.values())))['status']=='complete'
    dump(out/'ratio319.tsv','panel records slack_ms min_ratio max_ratio certainly_above4 certainly_below4',rows)
    rows=[]
    for panel,d in deltas.items():
        for i in range(-1,len(d)):
            z=d if i==-1 else np.delete(d,i,0)
            rows.append([panel,'all' if i<0 else i+1,*z.mean(0),z[:,1].mean()/z[:,0].mean(),np.median(z[:,1]/z[:,0])])
    dump(out/'omit319.tsv','panel omitted first late ratio_of_means median_of_ratios',rows)
    rows=[]
    for u in [0,.001,.0025,.005,.010,.020]:
        d1,d2=deltas.values()
        # If both panels have the same gain from early to late slowing, a history-independent
        # multiplicative scale factor may differ between recordings or between targets.
        def interval(x):
            return ((x[:,1]-2*u)/(x[:,0]+2*u),(x[:,1]+2*u)/(x[:,0]-2*u))
        low,high=interval(d1);s1,s2=interval(d2)
        overlap=(s1[:,None]<=high[None,:]+1e-10)&(s2[:,None]>=low[None,:]-1e-10)
        rows.append([u,overlap.size,overlap.sum(),overlap.any(1).sum(),max(high),min(s1)])
    dump(out/'overlap319.tsv','slack_ms comparisons possible synaptic_examples max_axonal min_synaptic',rows)
    # Sensitivity to scoring deadline after the presynaptic half-rise. No failure imputation.
    z=sequences['S2d_IPSC93']
    rows=[]
    for cut in np.arange(10,26)*.1:
        counts=(z<=cut+1e-9).sum(0)
        rows.append([cut,*counts,counts[3]-counts[2]-(counts[1]-counts[0])])
    dump(out/'cuts319.tsv','deadline_ms first_C first_Z late_C late_Z interaction_count',rows)
if __name__=='__main__':compare(*map(Path,sys.argv[1:]))
