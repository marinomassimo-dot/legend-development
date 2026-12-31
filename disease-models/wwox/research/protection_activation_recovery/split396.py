"""Public Allen r2.1 crossed quality flags. CACHE OUT. Never substitute excitatory QC for inhibitory QC."""
from selection395 import *
from time287 import events
def run(q,out):
    log=[]
    for a,v in events(q,True):
        if not (a['pre']=='pvalb'and a['cb']=='ex'and a['sign']=='in'and a['qc_pass']and not(a['has_electrical']or a['has_polysynapse'])):continue
        if not len(v['k']):continue
        t=matrix(v)
        if t['mv'].shape[1]!=13:continue
        keep=[selected(t,h)[1]for h in (20,100)]
        if not all(m.any()for m in keep):continue
        flags=matrix(dict(v,mv=v['eq']))['mv']
        for hz,m in zip([20,100],keep):
            for name,j in [('restart',[8]),('follow',[9,10,11])]:
                valid=t['one'][m][:,j]==1
                iq=t['fit'][m][:,j]==1
                eq=flags[m][:,j]==1
                base=1e3*t['v'][m][:,j]
                dt=1e3*np.diff(t['time'][m,:12],axis=1)[:,np.array(j)-1]
                for ok in (True,False):
                    use=valid&(iq==ok)
                    log.append([hz,name,ok,sum(use.ravel()),sum((use&eq).ravel()),sum((use&((base< -60)|(base> -50))).ravel()),sum((use&(dt<8)).ravel()),sum((use&np.isfinite(dt)).ravel())])
    rows=[]
    for k in sorted(set(tuple(r[:3])for r in log)):
        rows.append([*k,*np.sum([r[3:]for r in log if tuple(r[:3])==k],0)])
    dump(out/'split396.tsv','hz window accepted timed excit_flag outside_recording_voltage_window prior_below_8ms finite_prior',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
