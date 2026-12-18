import pandas as pd,numpy as np,glob,scipy.stats as st
d=pd.read_csv(glob.glob('GSE296792*gz')[0],index_col=0)
x=d.loc['WWOX'];print('blood',len(x),len(x.dropna()))
t=pd.DataFrame({'value':x.values,'id':[s.split('_')[0] for s in x.index],'time':[s.split('_')[1][:3] for s in x.index]}).pivot(index='id',columns='time',values='value')
print(t.columns,t.shape,t.count(),t.dropna().shape)
res=[]
for skip in [True,False]:
 p=t.copy()
 if skip:p.loc['454','bas']=np.nan
 for a,b in [('72h','bas'),('7da','bas'),('7da','72h')]:
  u,v=p[[a,b]].dropna().to_numpy().T
  res.append([skip,a,b,len(u),np.mean(u)/np.mean(v),np.mean(np.log2((u+1)/(v+1))),st.ttest_rel(u,v).pvalue,st.ttest_rel(np.log2(u+1),np.log2(v+1)).pvalue,st.wilcoxon(u,v).pvalue])
r=pd.DataFrame(res,columns='exclude454base later earlier pairs ratio_mean mean_log2ratio_plus1 paired_p paired_log1p_p wilcox_p'.split());print(r.to_string(index=False));r.to_csv('blood.tsv',sep='\t',index=False)
