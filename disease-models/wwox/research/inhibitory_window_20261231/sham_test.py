"""Simultaneous recipient difference and negative control in same sweep."""
from contrast import valid,stats,np,save,defaultdict,Path,sys
from voltage import readfile
from sham import candidates
import json
def run(folder,out):
    sel=candidates(folder,Path(__file__).parent/'branches.tsv')
    logs=[];obs=[]
    for i,(ex,br)in enumerate(sel.items(),1):
        info=json.loads((folder/'sham'/(ex+'.json')).read_text())
        ok='audit'in info
        if ok:assert info['multipart8'] and info['sha256']==json.loads((folder/'branch'/(ex+'.json')).read_text())['sha256']
        for k,p,q,ctrl in br:
            log=[ex,k,p['pair_id'],q['pair_id'],len(ctrl)]
            if not ok:
                logs.append(log+[info.get('error',info.get('skip')),0,0,0]);continue
            def table(r,sham):
                file=folder/('sham' if sham else 'branch')/((k if sham else '')+str(r['pair_id'])+'.npz')
                s=[v for v,x,y in readfile(file,i)]
                if not s:return {}
                with np.load(file)as f:
                    for v,(own,other,on)in zip(s,f['history'],strict=True):v.update(own=own,on=on,adjust=v['late']-v['shift'])
                d={(v['sweep'],v['driver']):v for v in s if valid(v)}
                return d
            def both(sham):
                x,y=table(p,sham),table(q,sham)
                return {u:[x[u],y[u]]for u in sorted(x.keys()&y.keys())}
            z=both(False);c=both(True)
            count=0
            for (s,d),r in z.items():
                neg=[t for (s1,d1),t in c.items()if s==s1 and d1!=d and t[0]['gap']==r[0]['gap']]
                if not neg:continue
                count+=1
                obs.append((k,i,d,r,neg))
            logs.append(log+['pass',len(z),len(c),count])
    res=[];atten=[]
    for typ in ['cross','like']:
        for rule in ['all','reference','slope','both','history','complete']:
            for key in ['first','last','late','shift','adjust','relative']:
                vals=defaultdict(list)
                for k,i,d,r,neg in obs:
                    if k!=typ:continue
                    def keep(t):
                        for x,y in zip(r,t):
                            if key=='relative' and not(x['probe']and y['probe']):return False
                            if rule in ['reference','both','complete']and abs(x['ref']-y['ref'])>3:return False
                            if rule in ['slope','both','complete']and abs(x['shift']-y['shift'])>.5:return False
                            if rule in ['history','complete']and (x['own']<500)!=(y['own']<500):return False
                        return True
                    diff=lambda u:u[0][key]-u[1][key]
                    w=[diff(t)for t in neg if keep(t)]
                    if w:vals[i,d].append([diff(r),np.mean(w)])
                group=defaultdict(list)
                for (i,d),z in vals.items():group[i].append(np.mean(z,axis=0))
                hdr=[typ,rule,key,len(group),len(vals),sum(map(len,vals.values()))]
                if not group:
                    atten.append(hdr+['-']*7)
                    continue
                a,b=np.array([np.mean(z,axis=0)for z in group.values()]).T
                for m,x in [('observed',a),('sham',b),('corrected',a-b)]:
                    res.append([*hdr,m,*stats(x)])
                atten.append(hdr+stats(abs(a)-abs(a-b)))
    save(out/'sham_files.tsv','experiment type pair_a pair_b drivers status real negative matched',logs)
    hdr='type rule endpoint experiments drivers joint_sweeps '
    stats_hdr='positive q25 median q75 mean omit_low omit_high'
    save(out/'sham_contrast.tsv',hdr+'phase '+stats_hdr,res)
    save(out/'sham_shrink.tsv',hdr+stats_hdr,atten)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
