from contrast import *
def matched(k):
 d=pd.read_pickle(k+'cells.pkl')
 ref=pd.read_csv(k+'reference.tsv',sep='\t')
 genes=np.load(k+'genes.npy')
 ix=np.isin(genes,ref[(ref.type=='MG')&(ref.panel=='size')].symbol)
 assert ix.sum()==30
 c=[]
 for g in sorted(d.gsm.unique()):
  z=sp.load_npz(k+'qc_'+g+'.npz')
  c.extend(z[:,ix].sum(1).A1)
 d['bg']=np.array(c)/30
 d=d[d.cl=='MG'].copy()
 d['depth']=pd.qcut(d.umi,4,labels=False);d['mtd']=pd.qcut(d.mt,2,labels=False)
 for s in ['phago','res','innate','redox','stress','ifn']:d[s+'b']=(d[s]>d[s].median()).astype(int)
 rr=[];rn=[]
 for item in ['depth','mtd','phagob','resb','innateb','redoxb','stressb','ifnb','joint']:
  group=['depth']+([] if item=='depth' else [item] if item!='joint' else ['phagob','resb'])
  v=d.groupby(['gsm']+group,observed=True).agg(n=('umi','size'),t=('umi','sum'),w=('w','sum'),bg=('bg','sum'))
  size=v.n.unstack(0).fillna(0);wt=size.min(axis=1)
  wt=wt[wt>=3]
  if not len(wt):continue
  # all libraries standardized to identical common-support cell-count distribution
  for col in ['w','bg']:
   x=(v[col]*1e6/v.t).unstack(0).loc[wt.index]
   val=x.mul(wt,axis=0).sum(axis=0)/wt.sum()
   groups=d.groupby('gsm').group.first()
   for g,n in val.items():rn.append([item,col,g,groups[g],n,len(wt),wt.sum()])
   for a,b in ([('G2','G1'),('G3','G2'),('G3','G1')] if k!='M' else [('H6','Sham'),('H24','H6'),('H72','H24')]):
    rr.append([item,col,a,b,len(wt),wt.sum(),*diff(val[groups==a].values,val[groups==b].values)])
 save(pd.DataFrame(rr,columns='adjust gene later earlier bins common_weight ratio lo hi p'.split()),k+'matching')
 save(pd.DataFrame(rn,columns='adjust gene gsm group CPM bins common_weight'.split()),k+'matched_sample')
 rs=[]
 for score in ['phago','res','innate','redox','stress','ifn']:
  for g,x in d.groupby('gsm'):
   vals=[]
   for _,q in x.groupby(pd.qcut(x.umi,5,duplicates='drop'),observed=True):
    med=q[score].median()
    y=q[q[score]>med];z=q[q[score]<=med]
    if min(len(y),len(z))<3:continue
    vals.append([min(len(y),len(z)),y.w.sum()/y.umi.sum(),z.w.sum()/z.umi.sum(),y.bg.sum()/y.umi.sum(),z.bg.sum()/z.umi.sum()])
   if not vals:continue
   a=np.array(vals);h,l,bh,bl=np.average(a[:,1:],weights=a[:,0],axis=0)
   rs.append([score,g,len(vals),a[:,0].sum(),h/l,bh/bl,(h/l)/(bh/bl)])
 save(pd.DataFrame(rs,columns='score gsm bins common_weight high_low high_low_background adjusted'.split()),k+'within')
for k in ['A','M']:matched(k)
