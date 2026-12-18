from contrast import *
def controls(k):
 d=pd.read_pickle(k+'cells.pkl')
 genes=np.load(k+'genes.npy');w=np.where(genes=='WWOX')[0][0]
 db='hg38' if k!='M' else 'mm10'
 sizes={}
 for line in gzip.open(db+'.gz','rt'):
  r=line.split('\t');g=r[12].upper()
  if '_' not in r[2]:sizes[g]=max(sizes.get(g,0),int(r[5])-int(r[4]))
 length=np.array([sizes.get(g,0) for g in genes])
 out=[];rank=[];tab=[];calls=[]
 for gsm,v in d.groupby('gsm'):
  z=sp.load_npz(k+'qc_'+gsm+'.npz');assert len(v)==z.shape[0]
  assert np.all(z[:,w].toarray().ravel()==v.w.values)
  cl=v.cl.values
  for ct in ('MG','Oligo','Astro','Endo','Neuron','Mono'):
   ix=cl==ct
   if ix.sum()==0:continue
   p=z[ix].sum(0).A1
   tab.append(p*1e6/p.sum());calls.append((gsm,v.group.iloc[0],ct,ix.sum()))
  del z
 m=pd.DataFrame(calls,columns=['gsm','group','ct','cells']);allc=np.array(tab)
 for ct in ('MG','Oligo','Astro','Endo','Neuron','Mono'):
  q=m[m.ct==ct];arr=allc[q.index]
  if len(q)<3:continue
  mu=arr.mean(axis=0)
  for kind,mask in [('size',length>=500000),('other',(length>0)&(length<100000))]:
   ok=np.where((mu>0)&mask&(genes!='WWOX'))[0]
   ix=ok[np.argsort(abs(np.log(mu[ok]/mu[w])))[:30]]
   ref=arr[:,ix].mean(axis=1)
   for i,(_,r) in enumerate(q.iterrows()):
    out.append([ct,kind,r.gsm,r.group,r.cells,arr[i,w],ref[i],arr[i,w]/ref[i]])
   for g in ix:rank.append([ct,kind,genes[g],length[g],mu[g],mu[w]])
   for a,b in ([('G2','G1'),('G3','G2'),('G3','G1')] if k!='M' else [('H6','Sham'),('H24','H6'),('H72','H24')]):
    x=(q.group==a).values;y=(q.group==b).values
    if not (x.any() and y.any()):continue
    u=arr[:,w]/ref
    r1=arr[x,w].mean()/arr[y,w].mean()
    same=np.sum(arr[x][:,ix].mean(axis=0)>arr[y][:,ix].mean(axis=0))
    sub=[ct,kind,a,b,r1,ref[x].mean()/ref[y].mean(),same,*diff(u[x],u[y])]
    if 'rows' not in locals():rows=[]
    rows.append(sub)
 save(pd.DataFrame(rows,columns='type panel later earlier target_ratio panel_ratio n_panel_up relative_ratio lo hi p'.split()),k+'background')
 save(pd.DataFrame(out,columns='type panel gsm group cells CPM panelCPM relative'.split()),k+'background_samples')
 save(pd.DataFrame(rank,columns='type panel symbol span mean_CPM target_mean'.split()),k+'reference')
 save(pd.concat([m,pd.DataFrame(allc[:,np.isin(genes,['WWOX','CSF1R','KCNJ10','SLC7A11','TREM2','HMOX1','P2RY12','TMEM119','SALL1','STAT1','IL1B','FOS','GPR34','MKI67','APOE','SLC1A2','COL4A2','EDNRA','WNT2B','TESK2'])],columns=genes[np.isin(genes,['WWOX','CSF1R','KCNJ10','SLC7A11','TREM2','HMOX1','P2RY12','TMEM119','SALL1','STAT1','IL1B','FOS','GPR34','MKI67','APOE','SLC1A2','COL4A2','EDNRA','WNT2B','TESK2'])])],axis=1),k+'selected')
if __name__=='__main__':
 for k in sys.argv[1:]:controls(k)
