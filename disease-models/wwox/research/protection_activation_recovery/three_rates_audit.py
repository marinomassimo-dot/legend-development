"""Audit stimulus widths independently of response quality. See three_rates.md.
Use CACHE MEDIUM OUT. Pass --ranges instead of MEDIUM to read needed public pages.
"""
from collections import defaultdict
from three_rates import collect, group, RATES, Path, sys, np, write, stats, aggregate, count
from three_rates_pages import retrieve


def audit(cache,path,out,stim_path=None):
    links = collect(cache)
    p = group(links,'timed')
    stim,resp = set(),set()
    for row in p.values():
        for t in row:
            stim.update(map(int,t['stim'].ravel()))
            resp.update(map(int,t['pr'][np.isfinite(t['pr'])]))
    commands = group(links,'commands')
    # A cached subset of pages can be supplied separately for the extra commands.
    allstim = {int(y) for row in commands.values() for t in row for y in t['stim'].ravel()}
    if stim_path is not None:
        s,r = retrieve(path,stim,resp)
        s,_ = retrieve(stim_path,allstim,set())
    else:
        s,r = retrieve(path,allstim,resp)
    audit_rows = defaultdict(list)
    for row in commands.values():
        for h,t in zip(RATES,row):
            duration = np.array([[s[int(y)][2] for y in u] for u in t['stim']])
            gap = np.diff(t['onset'],axis=1)-duration[:,:-1]
            single = t['one'][:,1:]==1
            for close in (False,True):
                qc = t['fit'][:,1:][single & ((gap < .008)==close)]
                audit_rows[h,int(close)].append((qc.size, int(qc.sum()), int((qc==0).sum())))
    write(out,'screen','Hz gap_lt8 single accepted rejected',
          [[*k,*np.sum(v,axis=0)] for k,v in sorted(audit_rows.items())])
    flags = defaultdict(list)
    widths = {}
    for key,row in p.items():
        classes = set()
        for h,t in zip(RATES,row):
            for i,j in np.ndindex(t['stim'].shape):
                st = int(t['stim'][i,j])
                rec,on,duration = s[st]
                assert rec == t['src'][i,j] and abs(on-t['onset'][i,j])<1e-8
                assert np.isfinite(t['pr'][i,j])
                pair,sid,q,meta = r[int(t['pr'][i,j])]
                assert pair==key[-1] and sid==st and q in (0,1) and q==t['fit'][i,j]
                assert np.isfinite(t['mv'][i,j])
                classes.add('short' if duration < .002 else 'long')
                if j==0:
                    continue
                prev = s[int(t['stim'][i,j-1])]
                gap = on - (prev[1]+prev[2])
                flags[h,'short' if prev[2]<.002 else 'long'].append(
                    [prev[2]*1000, gap*1000, t['fit'][i,0], q, meta is not None, gap<.008])
        widths[key] = 'mixed' if len(classes)>1 else classes.pop()
    diag = []
    for (hz,width),values in sorted(flags.items()):
        x = np.array(values)
        passed = x[:,2]==1
        diag.append([hz,width,*np.min(x[:,:2],0),*np.max(x[:,:2],0),len(x),
                     *map(int,x[:,3:].sum(0)),int(sum(passed)),int(sum(x[passed,3]))])
    write(out,'gaps','Hz width min_width_ms min_gap_ms max_width_ms max_gap_ms followers accepted with_meta gap_lt8 restart_pass_events both_pass',diag)
    cohorts = {w: {k:v for k,v in p.items() if widths[k]==w} for w in ('short','long')}
    for name,panel in [('timed_short_trials',p),('commands_short_trials',commands),
                       ('commands_long_trials',commands)]:
        cohort = {}
        for key,row in panel.items():
            selected = []
            for t in row:
                duration = np.array([[s[int(y)][2] for y in u] for u in t['stim']])
                onset = np.array([[s[int(y)][1] for y in u] for u in t['stim']])
                recording = np.array([[s[int(y)][0] for y in u] for u in t['stim']])
                assert np.array_equal(recording,t['src']) and abs(onset-t['onset']).max()<1.e-8
                ok = (duration < .002 if 'short' in name else duration >= .002).all(1)
                if not ok.any():
                    break
                selected.append({k:v[ok] for k,v in t.items()})
            if len(selected)==3:
                cohort[key]=selected
        cohorts[name]=cohort
    strata,results = [],[]
    rng = np.random.default_rng(20270102)
    for width,cohort in cohorts.items():
        v = stats(cohort)
        z = aggregate(cohort,v)
        for j,h in enumerate(RATES):
            strata.append([width,h,len(z),len(set(k[1] for k in cohort)),len(cohort),int(sum(v[:,j,0])),
                           *z[:,j,[1,5,6]].mean(0),int(sum(v[:,j,8]))])
        boot = rng.integers(len(z),size=(10000,len(z)))
        for cut in (.10,.25,.50):
            for phase,sl in [('restart',slice(0,1)),('followers',slice(1,4))]:
                # Per-link acceptance and bounds. Resample whole slices jointly.
                a = aggregate(cohort,[[count(t,cut)[:,sl,4:].mean((0,1)) for t in row]
                                      for row in cohort.values()])
                for i,j in [(1,0),(1,2),(2,0)]:
                    diff = a[:,i,0]-a[:,j,0]
                    ci = np.quantile(diff[boot].mean(1),[.025,.975])
                    omit = (diff.sum()-diff)/(len(diff)-1)
                    results.append([width,phase,cut,RATES[i],RATES[j],diff.mean(),*ci,min(omit),max(omit),
                                    (a[:,i,1]-a[:,j,2]).mean(),(a[:,i,2]-a[:,j,1]).mean()])
    write(out,'width','width Hz slices sources links trains restart followers complete zero_follower_links',strata)
    write(out,'contrast','width phase threshold A B qc_delta boot025 boot975 omit_min omit_max min_hit_delta max_hit_delta',results)


if __name__=='__main__':
    audit(Path(sys.argv[1]),sys.argv[2],Path(sys.argv[3]),*sys.argv[4:])
