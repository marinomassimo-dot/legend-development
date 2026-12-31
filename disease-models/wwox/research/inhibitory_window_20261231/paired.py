"""Simultaneous comparison of target voltage during the very same driver command.
Always average within driver, then within experiment. All amplitudes in mV.
"""
from contrast import stats
from voltage import readfile
from bulk import save
from pathlib import Path
from collections import defaultdict,Counter
import numpy as np,json,sys
from branch import selection
def records(folder,out):
    sel=selection(folder)
    log=[];rows=[]
    for i,(ex,branches)in enumerate(sel.items(),1):
        info=json.loads((folder/'branch'/(ex+'.json')).read_text())
        previous=folder/(ex+'.json')
        if 'audit'in info:
            assert info['multipart8']
            if previous.exists():assert info['sha256']==json.loads(previous.read_text())['sha256']
        for typ,p,q in branches:
            qc=bool(p['qc_pass']and q['qc_pass'])
            key=[i,ex,typ,p['pair_id'],q['pair_id'],int(qc),int(previous.exists())]
            if 'audit'not in info:
                log.append(key+[info.get('error',info.get('skip')),'-',0,0,0,0,0,0])
                continue
            def table(r):
                pid=str(r['pair_id'])
                a=list(readfile(folder/'branch'/(pid+'.npz'),i))
                b={v['sweep']:v for v,x,y in a}
                assert len(b)==len(a)==info['audit'][pid].get('retained',0)
                return b
            a,b=table(p),table(q)
            keys=sorted(set(a)&set(b))
            ns=Counter()
            for s in keys:
                u,v=a[s],b[s]
                for k in ['driver','train','probe','rate','gap','hits','extra']:assert u[k]==v[k]
                if not u['train']:ns['miss']+=1
                if u['target']or v['target']:ns['target']+=1
                if not u['train'] or u['target']or v['target']:continue
                if any(not -65<=t['ref']<=-45 for t in (u,v)):continue
                ns['valid']+=1
                rows.append((typ,i,p['preid'],qc,u,v))
            log.append(key+['pass',info['sha256'],len(a),len(b),len(keys),ns['miss'],ns['target'],ns['valid']])
    save(out/'branches.tsv','index experiment type pair_a pair_b bothQC reused status sha256 a b joint train_excluded target_excluded valid',log)
    return rows

def analyze(rows,out):
    result=[];cmp=[]
    for typ in ['cross','like']:
        for rule in ['all','near','stable','qc','repeat3','gap250','history']:
            for k in ['ref','shift','first','last','late','offset','absolute','relative','tail_change','recovery']:
                a=defaultdict(list)
                for t,i,d,q,u,v in rows:
                    if t!=typ:continue
                    if k in ['offset','absolute','relative','recovery']and not u['probe']:continue
                    if rule=='near' and abs(u['ref']-v['ref'])>5:continue
                    if rule=='qc' and not q:continue
                    if rule=='stable' and any(r['sd']>=.35 or abs(r['shift'])>=.5 for r in (u,v)):continue
                    if rule=='gap250' and u['gap']!=250:continue
                    if rule=='history' and u['prev']<500:continue
                    def f(r):
                        if k=='tail_change':return r['late']-r['last']
                        if k=='recovery':return r['relative']-r['first']
                        return r[k]
                    val=np.array([f(u),f(v)])
                    if np.isfinite(val).all():a[i,d].append(val)
                by=defaultdict(list)
                for (i,d),r in a.items():
                    if rule=='repeat3' and len(r)<3:continue
                    by[i].append(np.mean(r,axis=0))
                if not by:continue
                x,y=np.array([np.mean(by[i],axis=0) for i in sorted(by)]).T
                n=sum(len(v)for v in by.values())
                key=[typ,rule,k,len(x),n,sum(len(v)for v in a.values()if rule!='repeat3'or len(v)>=3)]
                for name,r in [('A',x),('B',y),('delta',x-y),('absolute_gap',abs(x-y))]:
                    result.append([*key,name,*stats(r)])
                cmp.append([*key,sum((x>0)&(y>0)),sum((x<=0)&(y<=0)),sum((x>0)&(y<=0)),sum((x<=0)&(y>0))])
    hdr='type rule endpoint experiments drivers joint_sweeps '
    save(out/'branch_means.tsv',hdr+'arm positive q25 median q75 mean leave_low leave_high',result)
    save(out/'branch_joint.tsv',hdr+'both_positive neither_positive only_a only_b',cmp)
if __name__=='__main__':
    folder,out=map(Path,sys.argv[1:3])
    analyze(records(folder,out),out)
