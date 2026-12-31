"""Interpolate over clock time, not the ordinal row of a recording.
Reference sweeps can bracket multiple comparisons in one route, never treated as new replicates.
"""
from return_input import *
from diagonal import read,summary
def calculate(rows,q):
    lookup=defaultdict(list)
    for r,arm in select_task(rows,q):
        lookup[route(r),arm].append(r)
    for (key,arm),a in list(lookup.items()):
        if arm!='alt':continue
        ref=sorted(lookup[key,'ref'],key=lambda x:x['t'])
        for t in a:
            before=[v for v in ref if v['t']<t['t']]
            after=[v for v in ref if v['t']>t['t']]
            if not before or not after:continue
            u,v=before[-1],after[0]
            prev=t['t']-u['t'];nxt=v['t']-t['t'];w=prev/(prev+nxt)
            out=dict(test=q,cls=t['cls'],mode=t['mode'],slice=t['slice'],target=t['target'],A=t['A'],B=t['B'],
                     alt=t['rec'],left=u['rec'],right=v['rec'],gap=t['gap'],earlier=prev,later=nxt,maximum=max(prev,nxt),
                     same_ref=int(u['gap']==v['gap']),ref_gap=u['gap'])
            for k in ['probe_net','probe_rawnet','probe_signal','probe_background','first_net','first_rawnet','hold']:
                out[k]=t[k]-(1-w)*u[k]-w*v[k]
            out['net_change']=out['probe_net']-out['first_net']
            out['raw_change']=out['probe_rawnet']-out['first_rawnet']
            yield out
def process(out,tag):
    a=read(out/('rec_'+tag+'.tsv'))
    rows=[]
    for r in a:
        if tag=='next' and r['init']!='1':continue
        rows.append({k: (float(v) if k not in ('cls','mode','test','prev') and v else v)for k,v in r.items()})
    qs=['own_long','own_500','own_1000','own_4000'] if tag=='self' else ['prev_250','prev_250_short','prev_150','prev_150_short']
    return [z for q in qs for z in calculate(rows,q)]
def table(data):
    fields=['probe_net','probe_rawnet','probe_signal','probe_background','first_net','hold','net_change','raw_change']
    for seconds in (90,180):
        for same in (0,1):
            routes=defaultdict(list)
            for x in data:
                if x['maximum']>seconds or x['same_ref']<same:continue
                routes[x['test'],route(x)].append([x[k]for k in fields])
            targets=defaultdict(list);samples=Counter();rnum=Counter()
            for (q,(c,sl,y,a,b,mode)),x in routes.items():
                samples[q,c,mode]+=len(x);rnum[q,c,mode]+=1
                targets[q,c,mode,sl,y].append(np.mean(x,axis=0))
            slices=defaultdict(list);group=defaultdict(list)
            for (q,c,m,sl,y),x in targets.items():slices[q,c,m,sl].append(np.mean(x,axis=0))
            for (q,c,m,sl),x in slices.items():group[q,c,m].append(np.mean(x,axis=0))
            for key,x in group.items():
                for j,k in enumerate(fields):
                    q,c,m=key
                    yield dict(test=q,cls=c,mode=m,seconds=seconds,same_reference=same,n_alt=samples[key],routes=rnum[key],measure=k,**summary(np.array(x)[:,j]))
if __name__=='__main__':
    out=Path(sys.argv[1])
    a=process(out,'self')+process(out,'next')
    dump(out/'bracket.tsv',[serialize(r)for r in a])
    dump(out/'bracket_summary.tsv',list(table(a)))
