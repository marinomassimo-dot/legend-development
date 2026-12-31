"""Count settings, preserve skipped requests. Summaries conditional on the specified schedules."""
from tools_vt import *
from observed import cols
import numpy as np
from itertools import product
from collections import defaultdict
def run(folder,n):
    rows=[];grid=[];examples=[];gates=[];runs=[]
    for arm in cols:
        fn=folder/f'{arm}_{n}.tsv';assert fn.exists()
        gg=load(fn,'pool requests_s gap policy delay stage clock change')
        assert len(gg)==10368 and all(x['n']==n and x['series']==arm for x in gg.values())
        runs.append([arm,sha(fn),len(gg),n])
        for (pool,rate,gap,policy,h,scenario,delay,clock) in product([8,24,64],[1,3,10],[2,10,30,120],range(4),range(3),range(2),['standard','slower','rapid'],['optical','fastE']):
            cp=0 if clock=='optical'else 2
            def fet(t,q):return gg[tuple(map(str,(pool,rate,gap,policy,t,h,q,scenario)))]
            a=fet(dict(standard=1,slower=1.8,rapid=.3)[delay],cp+1)
            b=fet(.3 if delay=='rapid'else 1,cp)
            if delay!='slower':assert a['fusions']==b['fusions'] and a['fresh']==b['fresh']
            for r in [a,b]:
                assert float(r['baseline'])<=float(r['fusions'])+1e-8
                if h==0 and rate==3 and int(r['policy'])==0 and int(r['change'])==1:assert float(r['gain'])==0
            den=lambda u,k:float(u[k])
            flags=[]
            for tag,se in [('gain','SE'),('pass10','SE10'),('pass50','SE50')]:
                flags.append(int(den(a,tag)-3*den(a,se)>=.02 and den(b,tag)+3*den(b,se)<=.005))
            fI,fE=[den(u,'fusions')for u in (a,b)]
            x,y=[den(u,'gain')for u in(a,b)]
            tag=[arm,pool,rate,gap,policy,delay,h,clock,scenario]
            if arm=='Baf' and pool==24 and rate==3 and gap in [10,120] and clock=='optical' and delay in ['standard','slower']:
                examples.append([*tag,fI,fE,a['fresh'],b['fresh'],a['baseline'],b['baseline'],x,y,a['SE'],b['SE']])
            rows.append([*tag,fI,fE,x,y,*flags,int(y-3*float(b['SE'])>.005),int(fI<.999 or fE<.999)])
    def tab(indices,fields,dest):
        sub=defaultdict(list)
        for r in rows:sub[tuple(r[j]for j in indices)].append(r[9:])
        out=[]
        for k,r in sorted(sub.items()):
            v=np.array(r)
            out.append([*k,len(r),*v[:,4:].sum(0).astype(int),sum((v[:,4]==1)&(v[:,8]==0)),sum((v[:,4]==1)&(v[:,5]==0)),*np.median(v[:,:4],axis=0),*v[:,2:4].max(0)])
        write(dest,fields+' n pass pass10 pass50 E_breach fusion_shortfall pass_complete pass_without_10 median_fusion_I median_fusion_E med_I med_E max_I max_E',out)
    tab([5,6,7,8],'delay stage clock action','serial_summary')
    tab([1,2,4,5,6,7,8],'pool rate policy delay stage clock action','serial_by_pool')
    write('serial_examples','series pool rate gap policy delay stage clock action fI fE freshI freshE baseI baseE I E mc_SE_I mc_SE_E',examples)
    write('serial_versions','series table_sha rows terminals',runs)
    # Require concordance over all four pre-exposure series and pump-state assumptions, not all scenarios independent.
    checks=defaultdict(list)
    for r in rows:
        key=tuple(r[j]for j in [1,2,3,5,7,8]);checks[key].append(r)
    for k,r in sorted(checks.items()):
        g=np.array([v[13:18]for v in r]).reshape(4,4,3,5)
        assert len(g)==4
        gates.append([*k,*g[:,:,:,0].sum((0,1)),np.sum(g[:,:,2,0]*(1-g[:,:,:,3].max(2))),np.sum(g[:,:,2,0]*(1-g[:,:,:,3:].max((2,3))))])
    write('serial_consensus','pool rate gap delay clock action first_pass early_pass late_pass late_no_E_breach late_no_breach_or_shortfall',gates)
if __name__=='__main__':run(Path(sys.argv[1]),sys.argv[2])
