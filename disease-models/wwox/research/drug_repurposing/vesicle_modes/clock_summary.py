"""Combine frozen copy marginals with synthetic histories without attributing them to WWOX."""
from observed import *
from collections import defaultdict
def run(folder,n):
    versions=[];stats={};sel=[]
    cnt=load('copy_numbers.tsv','complex sample copies')
    scenarios={'one':np.eye(8)[0],'two':np.eye(8)[1]}
    for g in ('WT','null'):
        values=np.array([int(cnt['intact',g,str(k)]['count'])for k in range(9)])
        for label,den in [('visible',values[1:].sum()),('all',sum(values))]:
            scenarios[g+'_'+label]=values[1:]/den
    for series,origin in product(cols,range(3)):
        f=folder/f'{series}_{n}_{origin}.tsv'
        versions.append([series,origin,n,sha(f)])
        table=load(f,'sync copies action horizon leak kind')
        assert len(table)==2688
        def readout(sync,change,h,leak,kind):
            return np.array([[float(z[m])for m in ['cargo','gain','sg','active','positive','harm','improved']]for z in [table[tuple(map(str,(sync,copies,change,h,leak,kind)))]for copies in range(1,9)]])
        for sync,h,leak,kind in product(range(2),(6,15,30,60,120,180,300),range(4),range(2)):
            base=readout(sync,0,h,leak,kind)
            for act in (1,2):
                new=readout(sync,act,h,leak,kind)
                assert np.max(np.abs(new[:,0]-base[:,0]-new[:,1]))<1e-8
                if sync and leak==1:assert np.ptp(new[:,0])<1e-8
                if sync==1 and leak==0:assert min(np.diff(new[:,0]))>=-1e-9
                for pop,weight in scenarios.items():
                    a=weight@base;b=weight@new
                    work=(b[3]/b[0])/(a[3]/a[0])if min(a[0],b[0],a[3])>0 else None
                    if series=='Con' and h in (30,120) and origin in (0,2) and leak in (0,3) and pop in ('one','WT_visible','null_visible'):
                        sel.append([series,origin,h,sync,leak,act,pop,kind,a[0],b[0],b[1],b[2],a[4],b[4],b[5],b[6],work])
                    key=(series,origin,h,sync,leak,act,pop)
                    if kind==0: stats[key]=[*key,b[1],b[2],work,b[5],b[6]]
                    else:
                        assert stats[key][:7]==list(key)
                        stats[key].extend([b[1],b[2],work,b[5],b[6]])
    stats=list(stats.values())
    write('clock_inputs','series origin repeats sha256',versions)
    write('clock_examples','series origin seconds sync leak change population kind base cargo delta SE_bound any_base any_new harmed improved work_per_cargo_fold',sel)
    def calc(k,z):
        x=np.array([s[7:] for s in z],float)
        e,u,v,p,q,i,a,b,l,m=x.T
        return [*k,len(z),sum(i>=.02),sum((i>=.02)&(e<=.005)),sum((i-3*a>=.02)&(e+3*u<=.005)),sum(i+3*a<0),sum((i>0)&(b>1)),np.median(i),np.median(e),np.nanmedian(b),np.sum(np.isfinite(b)),np.median(l),np.median(m),min(i),max(i),max(a)]
    kk=' grids I_gain equal_pass buffered I_harm I_gain_work medI medE med_work work_n med_harm med_improve minI maxI max_SE_bound'
    for m,ix,header in [('clock_range',[5,3,4,6],'action sync leak population'),('clock_aggregate',[5,6],'action population')]:
        v=defaultdict(list)
        for t in stats:v[tuple(t[q]for q in ix)].append(t)
        write(m,header+kk,[calc(k,z)for k,z in sorted(v.items())])
    # Deliberately asymmetric E excess scenario vs inverse and unknown I particle weights
    opp=defaultdict(dict)
    for t in stats:opp[tuple(t[:6])][t[6]]=t[7:]
    pairs=[]
    for a,b in product(scenarios,repeat=2):
        if a==b:continue
        for act in (1,2):
            z=[]
            for key,case in opp.items():
                if key[5]!=act:continue
                z.append([*key,'cross',*case[a][:5],*case[b][5:]])
            pairs.append(calc([act,a,b],z))
    write('clock_asymmetric','action E_distribution I_distribution'+kk,pairs)
if __name__=='__main__':run(Path(sys.argv[1]),sys.argv[2])
