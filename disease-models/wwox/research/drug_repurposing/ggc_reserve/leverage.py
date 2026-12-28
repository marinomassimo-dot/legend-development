"""One-pool diagnostics. Outside-gate RNA is a sensitivity comparator only."""
from shuttle import *
focus=['Slc38a3','Slc38a5','Glul','Slc1a2','Slc1a3','Slc7a11','Gss','Gpx1','Gclc']
rows=[];loo=[];hist=[]
for mode in ['state2','state3','Ttr3']:
    z=[bins(mode,*a) for a in arms]
    keys=sorted(set(z[0])&set(z[1]))
    mass=np.array([min(len(a[k]) for a in z) for k in keys])
    q=[]
    for arm,(d,m,h) in enumerate(arms):
        w=np.zeros(len(d))
        for k,r in zip(keys,mass):
            w[z[arm][k]]=r/len(z[arm][k])
        hit=sum((m[g]>0).astype(int) for g in astro)
        reject=(d>=500)&(hit==0)
        exc=reject&(h['exc']>=2)&(h['inh']+h['other']==0)
        ol=reject&(h['other']==2)&(h['inh']+h['exc']==0)
        vessel=(d>=500)&(h['vascular']>=2)
        for label,flag in [('assigned',w>0),('noMarkers',reject),('exc',exc),('ol',ol),('vessel',vessel)]:
            for g in focus:
                a=m[g][flag]
                hist.append([mode,arm,label,g,len(a),int(d[flag].sum()),int(a.sum()),int((a>0).sum()),int(max(a,default=0)),round(a.sum()*1e6/d[flag].sum(),5) if flag.any() else None])
        q.append((w,d,m,exc))
    def fmt(x):return round(float(x),6) if np.isfinite(x) else None
    for g in focus:
        stats=[]
        for arm,(w,d,m,exc) in enumerate(q):
            a=m[g]
            pos=a>0
            cp=(w@a)/(w@d)*1e6
            glu=(w@m['Glul'])/(w@d)*1e6
            bg=a[exc].sum()/d[exc].sum()*1e6
            fraction=w@pos/w.sum()
            share=max(w*a)/(w@a) if w@a else float('nan')
            stats.append([cp,cp/glu,fraction,share,bg])
            for endpoint in ['Slc38a3','Slc38a3/Glul']:
                if g!='Slc38a3':continue
                div=m['Glul'] if '/' in endpoint else d
                # fixed original weights, one observation removed at a time
                mask=w>0
                changes=(w@a-w[mask]*a[mask])/(w@div-w[mask]*div[mask])
                W,D,M,_=q[1-arm]
                ref=(W@M[g])/(W@(M['Glul'] if '/' in endpoint else D))
                result=changes/ref if arm else ref/changes
                loo.append([mode,endpoint,arm,int(mask.sum()),fmt(result.min()),fmt(result.max())])
        (c,cc,pc,sc,bc),(k,kk,pk,sk,bk)=stats
        ratio=lambda v,b:v/b if b>0 else float('nan')
        rows.append([mode,g,*map(fmt,[c,k,ratio(k,c),ratio(kk,cc),ratio(pk,pc),sc,sk,bc,bk,ratio(k-bk,c-bc) if k>=bk and c>bc else float('nan')])])
save('attenuation','gate gene C K ratio vs_Glul detection C_top_share K_top_share C_exc K_exc after_subtract_exc',rows)
save('one_cell','gate endpoint drop_arm n low high',loo)
save('background_calls','gate arm compartment gene n depth UMI detected max CPM',hist)
