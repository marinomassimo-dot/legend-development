from nuclear_io import *
gs=gs[:gs.index('Scly')+1]
save('nucleus_files','file sha256',hashes)
def extra(mode,d,m,h):
 simple=(h['astro']>=2)
 broad=(h['alt']+h['astro']+h['extra']>=3)&(h['vascular']+h['immune']==0)&(h['plexus']<2)
 eligible=(d>=500)&(h['inh']+h['other']+h['exc']==0)
 if mode=='overlap':eligible&=simple&broad
 if mode=='added':eligible&=broad&~simple
 if mode=='removed':eligible&=simple&~broad
 if mode=='exc':eligible=(d>=500)&(h['exc']>=2)&(h['inh']+h['other']+h['astro']==0)
 if mode=='inh':eligible=(d>=500)&(h['inh']>=2)&(h['exc']+h['other']+h['astro']==0)
 if mode=='lineage':eligible&=broad&(h['plexus']==0)&(h['alt']>=2)
 if mode=='alt2':eligible&=broad&(h['alt']>=2)
 bins=defaultdict(list)
 for i in np.flatnonzero(eligible):
  k=[int(2*np.log2(d[i]/500))]
  if mode=='exc': k+=[int(h['state'][i]>0),int(h['exc'][i]==3)]
  bins[tuple(k)].append(i)
 return bins
summary=[];influence=[];selection=[]
for mode in ['astro','alt','zero','clean','state','rest','both','full','ttr','ttrDepth','overlap','added','removed','exc','inh','lineage','alt2']:
 pair=[(extra if mode in ['overlap','added','removed','exc','inh','lineage','alt2'] else groups)(mode,*a) for a in arms]
 common=sorted(set(pair[0])&set(pair[1]))
 sizes=[min(len(z[k]) for z in pair) for k in common]
 if not sizes:continue
 weights=np.array(sizes)/sum(sizes)
 stats=[]
 for arm,(bins,(d,m,h)) in enumerate(zip(pair,arms)):
  sel=np.concatenate([bins[k] for k in common])
  allsel=np.concatenate(list(bins.values()))
  w=np.concatenate([np.repeat(z/len(bins[k]),len(bins[k])) for z,k in zip(weights,common)])
  metrics={}
  for g in gs:
   v=m[g][sel]
   metrics[g]=(int(v.sum()),1e6*(w@v)/(w@d[sel]),w@(v>0),int((v>0).sum()),1e6*v.sum()/d[sel].sum(),int(m[g][allsel].sum()),int(d[allsel].sum()))
   if g in ['Gss','Gpx1','Gclc','Gsr','Abcc1','Slc7a11']:
    mass=np.array([z*np.mean(m[g][bins[k]]) for z,k in zip(weights,common)])
    influence.append([mode,['C','K'][arm],g,len(sel),int(v.sum()),int((v>0).sum()),round(max(mass)/sum(mass),4) if sum(mass) else None,round(max(w*v)/sum(w*v),4) if sum(w*v) else None])
    selection.append([mode,['C','K'][arm],g,len(allsel),int(m[g][allsel].sum()),int(d[allsel].sum()),int((m[g][allsel]>0).sum())])
  stats.append((len(sel),metrics))
 (n,c),(q,k)=stats
 for g in gs:
  a,b=c[g],k[g]
  summary.append([mode,g,n,q,len(common),sum(sizes),a[0],b[0],a[3],b[3],round(a[1],3),round(b[1],3),ratio(a[1],b[1]),ratio(a[2],b[2]),min(a[0],b[0])<10,ratio(a[4],b[4]),ratio(a[5]/a[6],b[5]/b[6])])
save('nuclear','gate gene nC nK strata weight umiC umiK positiveC positiveK cpmC cpmK ratio detection_ratio sparse common_raw_ratio eligible_raw_ratio',summary)
save('leverage','gate pool gene n umi positive max_stratum_share max_nucleus_share',influence)
save('eligibility','gate pool gene n umi library_depth detected',selection)
