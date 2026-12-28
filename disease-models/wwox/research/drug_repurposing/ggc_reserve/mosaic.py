from mosaic_io import *
drivers="Wwox Nfe2l2 Gclc Gclm Slc1a1 Gpx4".split()
arms=drivers+["Non_target","Safe_target"]
t,l=field('gene_target')
idx=np.flatnonzero(np.isin(t,[l.index(x) for x in arms]) & (field('num_guides')[0]==1))
x={'arm':np.array(l,dtype=object)[t[idx]]}
for key in ['source','predicted_class','predicted_subclass','cell_type','region_level2','numRNAUMIs']:
 f,l=field(key);x[key]=np.array(l,dtype=object)[f[idx]] if l else f[idx]
x['bin']=np.floor(np.log2(x['numRNAUMIs'])).astype(int)
genes="Wwox Gclc Gclm Gss Gsr Slc1a1 Slc7a11 G6pdx Pgd Slc25a39 Slc25a40 Afg3l2 Slc25a3 Slc25a11 Mdh2 Hspd1 Vdac1 Tomm40 Gpx1 Nfe2l2 Prdx6 Txnrd1 Nqo1 Srxn1 Chac1 Chac2 Ggct Oplah Ggt1 Ggt5 Ggt7".split()
for g in genes:
 v=zlib.decompress(read('gene_'+g+'.z')); n=struct.unpack('<H',v[:2])[0]
 assert v[2:2+n].decode()==g
 y=np.expm1(np.frombuffer(v[2+n:],dtype='<f4')[idx].astype(float))*x['numRNAUMIs']/1e4
 assert np.max(abs(y-np.rint(y)))<.005
 x[g]=np.rint(y).astype(int)
summary=[];checks=[];sens=[];overlap=[]
features=np.stack([np.ones(len(idx)),x['numRNAUMIs']]+[x[g] for g in genes],axis=1)
measures=genes+['Gss/Gclc','Gss/Gsr','Gpx1/Gsr','Gss/Slc1a1','Gss/Chac2','Gclm/Chac2','Gss/Ggct']
def getscale(A):
 with np.errstate(divide='ignore',invalid='ignore'):
  return np.stack([A[...,genes.index(k.split('/')[0])]/(A[...,genes.index(k.split('/')[1])] if '/' in k else 1.) for k in measures],axis=-1)
def fc(V):
 a=getscale(V)
 with np.errstate(divide='ignore',invalid='ignore'):return a[...,0:1,:]/a[...,1:,:]
def deem(v):
 return None if not np.isfinite(v) else round(float(v),5)
def calc(g,context,mode,grouped):
 if not grouped:return
 p=np.stack(list(grouped.values()))
 lit=np.array([units[u] for u in grouped])
 ls=np.unique(lit)
 # Each matched arm was transformed to target nucleus count per stratum.
 A=p[:,:,2:]/p[:,:,1,None]*1e6
 per=fc(A.mean(0))
 agg=fc(p[:,:,2:].sum(0)/p[:,:,1,None].sum(0))
 leave=np.stack([fc(A[lit!=l].mean(0)) for l in ls]) if len(ls)>1 else np.full((1,*per.shape),np.nan)
 rng=np.random.default_rng(8143)
 w=rng.multinomial(len(ls),np.ones(len(ls))/len(ls),size=2000) @ np.array([lit==v for v in ls],float)
 result=fc((w @ A.reshape(len(A),-1)).reshape(len(w),3,len(genes)))
 for i,b in enumerate(arms[-2:]):
  for j,k in enumerate(measures):
   q=result[:,i,j]
   q=q[np.isfinite(q)]
   ci=np.quantile(q,[.025,.975]) if len(q)>1900 else [np.nan,np.nan]
   u=leave[:,i,j]
   raw1=p[:,0,genes.index(k.split('/')[0])+2].sum()
   raw2=p[:,0,genes.index(k.split('/')[1])+2].sum() if '/' in k else None
   summary.append([context,mode,g,b,k,len(ls),len(p),int(p[:,0,0].sum()),int(raw1),int(raw2) if raw2!=None else None,*map(deem,[per[i,j],agg[i,j],min(u),max(u),*ci]),len(q)])
if __name__ == '__main__':
    for region,cl in [('HIP','Glut'),('Isocortex','Glut'),('HIP','GABA'),('Isocortex','GABA'),('all','all')]:
     ok=x['cell_type']=='Neuron'
     if region!='all':ok&=x['region_level2']==region
     if cl!='all':ok&=np.array([a.split()[-1]==cl for a in x['predicted_class']])
     context=region+'_'+cl
     for mode in ['class','subclass']:
      group=defaultdict(lambda:np.zeros((len(arms),features.shape[1])))
      for i in np.flatnonzero(ok):
       key=tuple(x[a][i] for a in ['source','bin','predicted_class','region_level2']+(['predicted_subclass'] if mode=='subclass' else []))
       group[key][arms.index(x['arm'][i])]+=features[i]
      for j,g in enumerate(drivers):
       grouped=defaultdict(lambda:np.zeros((3,features.shape[1])))
       for k,v in group.items():
        a=v[[j,-2,-1]]
        if np.min(a[:,0])>0:grouped[k[0]]+=a*(a[0,0]/a[:,[0]])
       calc(g,context,mode,grouped)
       if g=='Wwox':
        for r,u in enumerate(drivers[1:],1):
         both=[v for v in group.values() if min(v[0,0],v[r,0],v[-2,0],v[-1,0])>0]
         overlap.append([context,mode,u,len(both),sum(min(v[0,0],v[r,0]) for v in both)])
    save('mosaic','population matching targeted reference endpoint litters mice targeted_nuclei target_umi denominator_umi equal_mouse pooled omit_low omit_high litter025 litter975 finite',summary)
    save('mosaic_overlap','population matching other common_strata matched_nuclei',overlap)
    save('mosaic_files','file sha256',sorted(sources.items()))
