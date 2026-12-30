"""Public healthy HNOCA, age-state and composition rivals, aggregate comparisons only."""
from healthy_input import names,main,hnoca,Path,sys,np
from compare_guides import writer
import collections
d=Path(sys.argv[1])
main(d)
a=hnoca.load(d)
def field(k):return a['@'+k]
def eq(k,v):return field(k)==a[k].index(v)
day=field('organoid_age_days')
neuron=eq('annot_level_1','Neuron')
npc=eq('annot_level_1','NPC')
tel=eq('annot_region_rev2','Dorsal telencephalon')|eq('annot_region_rev2','Ventral telencephalon')
i=np.flatnonzero(eq('disease','healthy')&eq('suspension_type','cell')&(day>=45)&(day<=175)&tel&(neuron|npc))
x=np.expm1(np.stack([hnoca.gene(d,k)[i] for k in names],axis=1).astype(float))
u=field('total_counts')[i]
c=field('annot_region_rev2')[i]
def marker(g):return x[:,names.index(g)]>0
near=(day[i]>=75)&(day[i]<=135)
res=collections.defaultdict(list)
save=writer('healthy_strata','comparison study stratum from_day to_day support first second n_V0B_first n_V0B_second B B_over_A B_over_vesicle V0_over_V1 V0minusB_over_V1 DNM2_over_1 A1_over_A SH3GL1 SH3GL2 GAD2_over_VGAT SLC12A5')
def run(label,h,flag,t1,t2,k,p):
    if len(h)<60:return
    q=np.searchsorted(np.quantile(u[h],[.2,.4,.6,.8]),u[h])
    _,b=np.unique(np.column_stack([c[h],q]),axis=0,return_inverse=True)
    s=np.bincount(2*b+flag.astype(int),minlength=2*(b.max()+1)).reshape(-1,2)
    n=s.min(1).sum()
    if n<30:return
    w=s.min(1)[b]/s[b,flag.astype(int)]
    raw=x[h]*u[h,None]/1e6
    pos=raw[(raw>0)&(w[:,None]>0)]
    if not len(pos) or (np.abs(pos-np.round(pos))<.002).mean()<=.99:return
    W=np.stack([w*flag,w*~flag])
    m=dict(zip(names,(W@x[h]/n).T))
    def gm(s):return np.prod([m[y] for y in s.split()],axis=0)**(1/len(s.split()))
    z='ATP6V0B'
    g='ATP6V1A'
    sv=gm('SYP SYN1 VAMP2 SV2A')
    v1=gm('ATP6V1A ATP6V1B2 ATP6V1H')
    with np.errstate(divide='ignore',invalid='ignore'):
        v=np.stack([m[z],m[z]/m[g],m[z]/sv,gm('ATP6V0A1 ATP6V0B ATP6V0D1')/v1,gm('ATP6V0A1 ATP6V0D1')/v1,m['DNM2']/m['DNM1'],m['ATP6V0A1']/m[g],m['SH3GL1'],m['SH3GL2'],m['GAD2']/m['SLC32A1'],m['SLC12A5']])
        ratio=v[:,0]/v[:,1]
    obs=np.round((W>0)@raw[:,names.index(z)]).astype(int)
    vals=[round(y,6) if np.isfinite(y) and y>0 else 'NA' for y in ratio]
    save([label,p,k,int(t1),int(t2),n,*(W>0).sum(1),*obs,*vals])
    for key,val in zip('B B_over_A B_over_vesicle V0_over_V1 V0minusB_over_V1 DNM2_over_1 A1_over_A SH3GL1 SH3GL2 GAD2_over_VGAT SLC12A5'.split(),vals):
        if val!='NA':res[label,key].append((p,val))
cl={s:neuron[i]&eq('annot_ntt_rev2',s)[i] for s in ['NT-GABA','NT-VGLUT']}
for age in (False,True):
    cols='publication cell_line assay_differentiation assay_type_differentiation assay_sc'
    if not age:cols+=' bio_sample organoid_age_days'
    key,grp=np.unique(np.column_stack([field(s)[i] for s in cols.split()]),axis=0,return_inverse=True)
    ids=np.argsort(grp)
    for h in np.split(ids,np.flatnonzero(np.diff(grp[ids]))+1):
        k=grp[h[0]]
        p=a['publication'][int(key[k,0])].replace(' ','_')
        if not age:
            if not near[h[0]]:continue
            t=day[i[h[0]]]
            run('NPC_vs_neuron',h,npc[i[h]],t,t,k,p)
            z=h[(cl['NT-GABA']|cl['NT-VGLUT'])[h]]
            run('GABA_vs_Glut',z,cl['NT-GABA'][z],t,t,k,p)
        for tag,mask in cl.items():
            z=h[mask[h]]
            if len(z)<60:continue
            if age:
                tt,cnt=np.unique(day[i[z]],return_counts=True)
                tt=tt[cnt>=30]
                if len(tt)<2 or float(tt[-1])-float(tt[0])<25:continue
                z=z[np.isin(day[i[z]],[tt[0],tt[-1]])]
                run('younger_'+tag,z,day[i[z]]==tt[0],tt[0],tt[-1],k,p)
            else:
                run('DCX_'+tag,z,marker('DCX')[z],t,t,k,p)
                run('DCXorSOX11_'+tag,z,(marker('DCX')|marker('SOX11'))[z],t,t,k,p)
out=writer('healthy_summary','comparison metric strata studies below median study_median min_study max_study')
for (label,key),L in res.items():
    studies=sorted(set(p for p,r in L))
    med=np.array([np.median([r for p,r in L if p==q]) for q in studies])
    v=np.array([r for p,r in L])
    out([label,key,len(L),len(med),int((v<1).sum()),*np.round([np.median(v),np.median(med),med.min(),med.max()],6)])
