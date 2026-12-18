from pathlib import Path
import numpy as np,pandas as pd,scipy.sparse as sp,glob,gzip,sys,gc
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
markers=dict(MG='P2RY12 TMEM119 CX3CR1 HEXB GPR34 C1QA C1QB C1QC CSF1R SALL1',Mono='FCN1 S100A8 VCAN CCR2 CD14 LYZ S100A9 LY6C2',Mac='MRC1 CD163 F13A1 LYVE1 MSR1 FOLR2',Neut='FCGR3B CSF3R CXCR2 S100A12 MMP8 RETNLG',Endo='CLDN5 FLT1 PECAM1 VWF KDR EMCN ESAM CDH5 RAMP2 ABCB1',Mural='RGS5 PDGFRB ACTA2 NOTCH3 ABCC9 CSPG4',Oligo='MBP PLP1 MOG MAG MOBP CNP CLDN11',OPC='PDGFRA VCAN PTPRZ1 OLIG1 OLIG2 SOX10',Astro='AQP4 ALDH1L1 SLC1A2 SLC1A3 GFAP GLUL GJA1',Neuron='SNAP25 SYT1 RBFOX3 SLC17A7 GAD1 GAD2 STMN2',T='CD3D CD3E TRAC NKG7 KLRD1',B='MS4A1 CD79A BANK1 CD79B',RBC='HBA1 HBA2 HBB ALAS2')
extra=dict(res='P2RY12 TMEM119 GPR34 SALL1 CX3CR1 P2RY13',myel='CSF1R AIF1 ITGAM LST1 TYROBP C1QA C1QB C1QC',innate='IL1B TNF NFKBIA CCL3 CCL4 CXCL8 PTGS2',ifn='ISG15 IFIT1 IFIT2 IFIT3 STAT1 IRF7 MX1',phago='APOE LPL CST7 TREM2 GPNMB SPP1 CD68',stress='FOS JUN ATF3 EGR1 HSPA1A HSPA1B',redox='HMOX1 NQO1 GCLC GCLM TXNRD1 SLC7A11',barrier='MFSD2A SLC2A1 ABCB1 OCLN TJP1 SLC7A5')
def save(d,f): d.to_csv(f+'.tsv',sep='\t',index=False,float_format='%.8g')
def run(kind):
 human=kind!='M'
 ids=sorted(Path('.').glob('GSM82*.npz' if human else 'GSM85*.npz'))
 assert len(ids)==(9 if human else 4)
 groups=['G1']*3+['G2']*3+['G3']*3 if human else ['Sham','H6','H24','H72']
 gs=None;cnt=0
 for f in ids:
  g=[x.split('\t')[1].strip().upper() for x in gzip.open(glob.glob(f.stem+'*features*gz')[0],'rt')]
  if gs is not None:assert gs==g
  gs=g
  X=sp.load_npz(f);cnt=cnt+(np.load(f.stem+'keep.npy')*3 if kind=='A' else np.bincount(X.indices,minlength=len(gs)))
 idx=np.flatnonzero(cnt>=3 if human else cnt>0);genes=np.array(gs)[idx]
 ix=lambda s:np.flatnonzero(np.isin(genes,s.split()))
 wi=ix('WWOX')[0]
 mt=np.flatnonzero(np.char.startswith(genes,'MT-'))
 means=[];squares=[];out=[];pcs=[];qc=[]
 for f,group in zip(ids,groups):
  X=sp.load_npz(f)[:,idx]
  if kind=='A':
   X.data[~np.load(f.stem+'keep.npy')[idx][X.indices]]=0;X.eliminate_zeros()
  n=np.diff(X.indptr);total=X.sum(1).A1;mit=X[:,mt].sum(1).A1/np.maximum(total,1)
  mask=((n>200)&(n<9000)&(mit<.20)) if human else ((n>=500)&(total>=1000)&(mit<=.15))
  X=X[mask];total=total[mask]
  qc.append([f.stem,group,len(total),np.median(total),np.median(n[mask]),np.median(mit[mask])])
  df=pd.DataFrame(dict(gsm=f.stem,group=group,umi=total,ngene=n[mask],mt=mit[mask],w=X[:,wi].toarray().ravel()))
  for j in ('EDNRA','COL4A2','TESK2','WNT2B','RBBP8','DHFR','WWOX','CSF1R','KCNJ10','SLC7A11'):
   df[j]=X[:,ix(j)].sum(1).A1
  Z=X.astype('float32');Z.data=np.log1p(Z.data*np.repeat(np.float32(1e4)/total.astype('float32'),np.diff(Z.indptr)))
  means.append(Z.sum(0).A1.astype(float));squares.append(Z.power(2).sum(0).A1.astype(float))
  for j,s in {**markers,**extra}.items():
   col=ix(s);df[j]=Z[:,col].sum(1).A1/max(len(col),1)
   df[j+'n']=np.diff(Z[:,col].indptr)
  df['label']=df[list(markers)].idxmax(axis=1)
  df.loc[df[list(markers)].max(axis=1)==0,'label']='None'
  out.append(df)
  sp.save_npz(kind+'qc_'+f.name,X,compressed=False)
  del X,Z;gc.collect()
 d=pd.concat(out,ignore_index=True);save(pd.DataFrame(qc,columns='gsm group qc_cells median_umi median_genes median_mt'.split()),kind+'qc')
 print(kind,len(d),len(genes),qc,flush=True)
 mu=np.sum(means,0)/len(d);var=np.sum(squares,0)/len(d)-mu**2
 # Expression-matched variance ranks. WWOX excluded from PCA, markers and cluster labelling.
 ok=(mu>.003)&(var>0)&(~np.char.startswith(genes,('MT-')))&(genes!='WWOX')
 v=pd.Series(np.sqrt(np.maximum(var,0))[ok]);bins=pd.qcut(mu[ok],30,duplicates='drop')
 hvg=np.flatnonzero(ok)[v.groupby(bins,observed=True).rank(pct=True).nlargest(1800).index]
 for f in ids:
  Z=sp.load_npz(kind+'qc_'+f.name)
  y=Z[:,hvg].toarray().astype('float32')
  y=np.log1p(y*(1e4/Z.sum(1).A1.astype('float32'))[:,None]);pcs.append(y)
 Y=np.vstack(pcs);del pcs
 Y-=mu[hvg];Y/=np.sqrt(var[hvg]);np.clip(Y,-10,10,out=Y)
 pc=PCA(n_components=30,svd_solver='randomized',random_state=42).fit_transform(Y);del Y
 d['cluster']=KMeans(n_clusters=40,n_init=5,random_state=42).fit_predict(pc)
 cm=d.groupby('cluster')[list(markers)].mean()
 calls=cm.idxmax(axis=1);d['cl']=d.cluster.map(calls)
 tab=pd.crosstab(d.cluster,d.group).join(calls.rename('type')).join(cm);save(tab.reset_index(),kind+'clusters')
 d['strict']=np.select([(d.label=='MG')&(d.resn>=1)&(d.myeln>=2)&(d.Macn<=1)&(d.Monon<=1),(d.label=='Endo')&(d.Endon>=3)&(d.Muraln<2)&(d.myeln<2)],['MG','Endo'],'other')
 d.to_pickle(kind+'cells.pkl');np.save(kind+'genes.npy',genes)
 print(pd.crosstab(d.cl,d.group));print(pd.crosstab(d.strict,d.group))
if __name__=='__main__':run(sys.argv[1])
