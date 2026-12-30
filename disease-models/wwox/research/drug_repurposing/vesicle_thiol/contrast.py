"""Reconcile cell attribution and reference normalization. One P17 pool each, matched transcript ranks only."""
import numpy as np
from tools_vt import *
from collections import defaultdict, Counter
from nuclear_balance import gate
def b(a,s):
    return int(np.sum(a[s]))
def main(cache):
 a=np.load(cache/'nuclear.npz')
 z,d,names,arm,span=(a[g]for g in ('z','d','names','arm','span'));names=list(names)
 freq=Counter(names)
 def idx(name):
    assert freq[name.upper()]==1,name
    return names.index(name.upper())
 def g(s):
    return z[idx(s)].astype(float)
 def hits(s):
    return (z[[idx(x) for x in s.split()]]>0).sum(0)
 exc=hits('Slc17a7 Camk2a Satb2')
 neural=exc+hits('Gad1 Gad2 Slc32a1 Olig2 Sox10')
 base=hits('Aqp4 Aldh1l1 Slc1a2')
 extra=hits('Gja1 Slc1a3 Glul Sox9 Aldoc S100b Itpr2 Gpc5')
 broad=(base+extra>=3)
 q=hits('Cldn5 Flt1 Kdr Pecam1 Esam Slco1a4 Rgs5 Pdgfrb C1qa Cx3cr1 Tyrobp')
 mural=hits('Abcc9 Kcnj8 Acta2')
 plex=hits('Ttr Aqp1 Foxj1 Kl')
 state=hits('Gfap Vim Serpina3n C3 Lcn2')
 ttr=g('Ttr')
 v=((q==0)&(plex<2)&broad&(d>=500)&(neural==0))
 simple=next(w for info,w in gate(z,d,names,arm) if info[:3]==['astro',500,'depth'])
 neuronal=next(w for info,w in gate(z,d,names,arm) if info[:3]==['exc',500,'state'])
 floor=np.floor(2*np.log2(np.maximum(d,1)/500)).astype(int)
 def pair(mask,*sl):
    bins=defaultdict(lambda:[[],[]])
    for h in np.flatnonzero(mask):
        bins[tuple(vec[h]for vec in (floor,*sl))][arm[h]].append(h)
    w=np.zeros((len(d),2))
    for parts in bins.values():
        n=min(map(len,parts))
        if n:
            for j,h in enumerate(parts):w[h,j]=n/len(h)
    assert w.sum()>0
    return w/w.sum(0)
 controls=[state>0,base+extra>=5]
 sets={'simple':simple,'state':pair(v,*controls),'with_Ttr':pair(v,*controls,ttr>0),
       'no_mural':pair(v&(mural==0),*controls),'no_plexus':pair(v&(plex==0),*controls),
       'no_reactivity':pair(v&(state==0),*controls),'reactive':pair(v&(state>0),*controls),
       'no_base':pair(v&(extra>=3),state>0,extra>=5),'deep':pair(v&(d>=2000),*controls),
       'two_families':pair(v&(base>0)&(extra>0),*controls),
       'strict_neuron':pair(v&(hits('Rbfox3 Snap25 Tubb3 Syt1 Map2 Slc17a6')==0),*controls)}
 assert list((sets['state']>0).sum(0))==[181,161]
 genes='Wwox Gclc Gclm Gss Gpx1 Gpx4 Gsr Slc15a2 Slc7a11 Slc3a2 Slc1a1 Slc1a2 Abcc1 Ggt1 Ggt5 Anpep Ggt7 Chac2 Ggct Slc25a39 Srxn1 Glul Gfap Vim Aldh1l1 Aldoc Ttr'.split()
 ids=list(map(idx,genes))
 total=(np.array([freq[n]==1 for n in names]))&(span>0)
 total[ids]=False
 profiles=[];rows=[];joint=[];composition=[]
 w=np.column_stack([neuronal,*sets.values()])
 dp=d@w
 # Use a fixed matrix with just the eligible profiles
 s=(w.sum(1)>0)
 m=z[:,s].astype(float)
 norm=w[s]/dp
 val=1e6*(m@norm)
 den=(m>0)@w[s]
 for h,(k,q0)in enumerate(sets.items()):
    take=[0,1,2+h*2,3+h*2];u=val[:,take];a=den[:,take]
    contrast=(u[:,3]-u[:,2])/np.maximum(1e-14,u[:,3]+u[:,2])-(u[:,1]-u[:,0])/np.maximum(1e-14,u[:,1]+u[:,0])
    score=np.column_stack([np.log2(1+span),np.log2(1+1e4*a.reshape(len(names),2,2).mean(2))])
    mass=q0>0
    for side in range(2):
        sel=mass[:,side];f=q0[:,side]
        composition.append([k,side,sel.sum(),(sel&v).sum(),b(neural>0,sel),b(q>0,sel),b(plex>=2,sel),b(ttr>0,sel),b(state>0,sel),d@f,(ttr@f)/(d@f),g('Gss')[sel&~v].sum(),g('Gclc')[sel&~v].sum()])
        for l,r in [('Gclc','Slc7a11'),('Gclc','Gss'),('Gclc','Slc15a2'),('Gclc','Gclm'),('Gclc','Gsr')]:
            x,y=g(l)>0,g(r)>0
            j=np.unique(floor[sel])
            opp=sum((f[t]@x[t])*(f[t]@y[t])/f[t].sum() for t in ((floor==v0)&sel for v0 in j))
            joint.append([k,side,l,r,sel.sum(),b(x,sel),b(y,sel),b(x&y,sel),f@x,f@y,f@(x&y),opp,f@(x&y)-opp])
    for i,gene in zip(ids,genes):
        y=z[i];c=y@mass
        def div(t,r):return t/r if r>0 else None
        M=u[i];e=a[i]
        adr=div(M[3],M[2]);det=div(e[3],e[2])
        adj=y@q0/((d-ttr)@q0)
        ref=np.sum(u[total],axis=0);agg=div(M[3]/ref[3],M[2]/ref[2])
        profiles.append([k,gene,*mass.sum(0),*c,*M[2:],adr,det,div(adj[1],adj[0]),agg])
        if gene not in ['Gclc','Gss','Slc7a11','Gclm','Slc15a2','Gpx1','Gsr','Abcc1']:continue
        for basis in ('joint','control'):
            alt=score if basis=='joint' else np.column_stack([score[:,0],np.log2(1+1e4*a[:,[0,2]])])
            dist=((alt-alt[i])**2).sum(1)
            use=np.flatnonzero(total&(a[:,2:].sum(1)>0)&(a[:,:2].sum(1)>0))
            peer=use[np.argsort(dist[use],kind='stable')[:100]]
            rows.append([k,gene,basis,len(peer),np.sqrt(dist[peer[-1]]),*M,contrast[i],np.sum(contrast[peer]>=contrast[i]),np.sum(contrast[peer]<=contrast[i]),np.median(contrast[peer])])
 write('glial_scope','gate gene cells_C cells_K raw_C raw_K count_C count_K agg_ratio detect_ratio no_Ttr scaled_coding',profiles)
 write('glial_ancestry','gate KO eligible in_broad neural vascular_immune plexus Ttr reactive depth Ttr_frac Gss_outside Gclc_outside',composition)
 write('glial_neighbors','gate gene basis peers max_distance EC EK AC AK contrast above below median',rows)
 write('glial_pairs','gate KO gene other n first second both f1 f2 joint product_depth excess',joint)
if __name__=='__main__':main(Path(sys.argv[1]))
