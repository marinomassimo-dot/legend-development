from analysis import *
import itertools
def perm(a,b):
 vals=np.r_[a,b];v=abs(a.mean()-b.mean())
 return np.mean([abs(vals[list(i)].mean()-np.delete(vals,i).mean())>=v-1e-10 for i in itertools.combinations(range(len(vals)),len(a))])
def diff(a,b):
 if not len(a) or not len(b) or np.mean(b)==0:return [np.nan]*4
 z=[x.mean()/y.mean() for x,y in [(a,b)]+[(np.delete(a,i),b) for i in range(len(a)) if len(a)>1]+[(a,np.delete(b,i)) for i in range(len(b)) if len(b)>1] if y.mean()>0]
 return z[0],min(z),max(z),perm(a,b) if min(len(a),len(b))==3 else np.nan
def calc(k):
 d=pd.read_pickle(k+'cells.pkl')
 d['det']=1.*(d.w>0);d['norm']=1e6*d.w/d.umi
 d['core']=np.select([(d.myeln>=3)&(d.resn>=1)&(d.Macn<2)&(d.MG>d.Mono),(d.Endon>=5)&(d.Endo>d.Mural)&(d.myeln<2)],['MG','Endo'],'other')
 d['clean']=np.where((d.mt<=.1)&(d.umi>=2000)&(d.ngene<6500),d.cl,'other')
 sam=[];con=[];pool=[];state=[]
 pairs=[('G2','G1'),('G3','G2'),('G3','G1')] if k!='M' else [('H6','Sham'),('H24','H6'),('H72','H24'),('H24','Sham'),('H72','Sham')]
 for call in ('cl','core','label','strict','clean'):
  for ct in ['MG','Endo','Oligo','Astro','OPC','Neuron','Mono','Mural']:
   q=d[d[call]==ct]
   if not len(q):continue
   for group,x in q.groupby('group'):
    pool.append([call,ct,group,len(x),x.gsm.nunique(),x.gsm.value_counts(normalize=True).max(),x.det.mean(),x.norm.mean(),x.w.sum()*1e6/x.umi.sum()])
   ar=[]
   for (gsm,g),x in q.groupby(['gsm','group']):
    pb=x.w.sum()*1e6/x.umi.sum()
    sam.append([call,ct,gsm,g,len(x),x.umi.sum(),x.w.sum(),pb,x.det.mean(),x.norm.mean(),x.umi.median(),x.mt.median()]+[x[z].mean() for z in extra])
    ar.append(dict(group=g,CPM=pb,n=len(x),norm=x.norm.mean(),det=x.det.mean()))
   r=pd.DataFrame(ar)
   for a,b in pairs:
    u=q[q.group==a];v=q[q.group==b]
    if not len(u) or not len(v):continue
    for item in ['CPM','norm','det']:
     A=r.loc[r.group==a,item].values;B=r.loc[r.group==b,item].values
     con.append([call,ct,a,b,item,len(A),len(B),A.mean(),B.mean(),*diff(A,B),u.norm.mean()/v.norm.mean() if v.norm.mean()>0 else np.nan])
   if ct=='MG' and call in ['cl','core','label']:
    for split in ['res','innate','phago','redox','stress','ifn','mt']:
     for (gsm,g),x in q.groupby(['gsm','group']):
      # within library and within UMI quintile, compare high and low scores
      high=[];low=[]
      for _,t in x.groupby(pd.qcut(x.umi,5,duplicates='drop'),observed=True):
       high.append(t[t[split]>t[split].median()]);low.append(t[t[split]<=t[split].median()])
      hi=pd.concat(high);lo=pd.concat(low)
      if len(hi)>0:state.append([call,gsm,g,split,len(hi),len(lo),hi.norm.mean(),lo.norm.mean(),hi.norm.mean()/lo.norm.mean() if lo.norm.mean()>0 else np.nan])
 for o,f,col in [(sam,'sample','call cell gsm group cells total_UMI target_UMI CPM detected mean_cell_CPM median_UMI median_mt '+' '.join(extra)),(pool,'pool','call cell group cells samples max_share detected mean_cell_CPM CPM'),(con,'contrast','call cell later earlier metric n_late n_early mean_later mean_earlier ratio loo_min loo_max permutation_p pooled_cell_mean_ratio'),(state,'state','call gsm group split n_hi n_lo hi_mean lo_mean ratio')]:
  save(pd.DataFrame(o,columns=col.split()),k+f)
if __name__=='__main__':
 for k in sys.argv[1:]:calc(k)
