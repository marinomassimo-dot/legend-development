"""Motif-aware transcript sensitivity. Restrict conclusions to local RNA evidence."""
from tools_vt import *
import numpy as np,json,gzip
from itertools import combinations
old=Path(__file__).resolve().parents[1]/'vesicle_thiol'
def summarize(q,k,x,n):
    x=np.array(x,float)
    assert np.isfinite(x).all()
    def effect(a):
        s=np.isin(np.arange(len(a)),np.arange(n))
        return a[~s&np.isfinite(a)].mean()/a[s&np.isfinite(a)].mean()
    z=effect(x)
    omit=[effect(np.where(np.arange(len(x))==i,np.nan,x))for i in range(len(x))]
    r=[np.delete(x,s).mean()/x[list(s)].mean() for s in combinations(range(len(x)),n)]
    return [q,k,n,len(x)-n,x[:n].mean(),x[n:].mean(),z,min(omit),max(omit),sum(t<=z+1e-10 for t in r),sum(t>=z-1e-10 for t in r),len(r)]
def run(root,prev):
    paths=[];keep={}
    for sp in ('mouse','human'):
        tx=json.loads((prev/(sp+'_paths.json')).read_text())
        keep[sp]={}
        for t,b in tx.items():
            if b['g']!='CLCN3' or not b['complete'] or not b['pep'] or '*' in b['pep']:continue
            u=b['pep'];flag=u[11:19]=='DGGGDSIP'
            keep[sp][t]=flag
            paths.append([sp,t,len(u),int(flag),int('IP'in u[:30])])
    write('routing_paths','species path residues IP_context_12_19 any_IP_first30',paths)
    local=[];res=[];contrib=[]
    for acc,prefix in [('GSE158681',[('Syn_H','S_Ctrl_','S_KO_'),('Nestin_H','N_Ctrl_','N_KO_'),('global_H','WT_','KO_')]),('GSE158682',[('Syn_C','CRTX_S_Ctrl_','CRTX_S_KO_')])]:
        fn=next((root/'geo'/acc).glob('*TPM_Table.txt.gz'))
        with gzip.open(fn,'rt')as f:
            data=csv.reader(f,delimiter='\t');names=next(data)[3:]
            val={a[0]:np.array(a[3:],float) for a in data if a[0]in keep['mouse']}
        assert val.keys()==keep['mouse'].keys()
        for region,c,k in prefix:
            indices=[j for p in (c,k) for j,a in enumerate(names)if a.startswith(p)]
            nc=sum(a.startswith(c)for a in names)
            complete=sum(val.values())[indices]
            y=sum(v for t,v in val.items() if keep['mouse'][t])[indices]
            for i,j in enumerate(indices):
                local.append([region,names[j],y[i],complete[i],y[i]/complete[i]])
                for t,v in val.items():contrib.append([region,names[j],t,int(keep['mouse'][t]),v[j]])
            for lab,vec in [('IP_TPM',y),('all_complete',complete),('IP_fraction',y/complete),('other',complete-y)]:
                if np.all(vec>0):res.append(summarize(region,lab,vec,nc))
    write('routing_mouse','model library IP_TPM complete_TPM share',local)
    write('routing_components','model library path IP_context TPM',contrib)
    hits=load(old/'human_unit.tsv','feature run')
    sites=load(old/'archived_junctions.tsv','feature')
    runs=[r['run'] for r in tsv(old/'archived_counts.tsv')]
    scale=np.array([int(r['reads'])/1e6 for r in tsv(old/'archived_counts.tsv')])
    human=[]
    for col in ['reads','five_words','Q20']:
        def fetch(donor):
            j='CLCN3:4:'+donor+':169680050'
            q=sites[j,]
            tags=[keep['human'][t]for t in q['transcripts'].split(',') if t in keep['human']]
            assert set(tags)=={donor=='169660448'} and int(q['valid_words'])==10
            return np.array([int(hits[j,r][col])for r in runs])
        x,u,v=map(fetch,['169660448','169636088','169663617'])
        a=x+u+v
        for i,k in enumerate(runs):human.append([k,'WT'if i<2 else 'KO',col,x[i],u[i],v[i],a[i],x[i]/a[i]])
        for label,y in [('IP_per_M',x/scale),('all_per_M',a/scale),('IP_fraction',x/a)]:
            res.append(summarize('organoid_'+col,label,y,2))
    write('routing_human','run arm rule IP_compatible other_long other_801 all fraction',human)
    write('routing_effect','model measure control_n loss_n control_mean loss_mean fold omit_min omit_max le ge assignments',res)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
