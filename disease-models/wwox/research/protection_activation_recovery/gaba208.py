"""Workbook reanalysis of reported samples, not individual data.
python3 gaba208.py CACHE OUTPUT
"""
from reader198 import tables
from general194 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def recover(c,t,x,y):
    # control PBS, control alpha-KG, comparator PBS, comparator alpha-KG
    g,h=c-x,t-y
    return np.array([c,t,x,y,t-c,y-x,g,h,g-h,(y-x)/g,(g-h)/g,(y/x)/(t/c)])
def run(folder,out):
    r=dict(tables(folder,'208.sha256'))
    s1=[];s2=[];s3=[]
    for line,f,lo,cut,hi,n,e,start in [('U2F','Fig. 4','D','L','S',38,'Fig.5',3),('U1M','Fig. S4','N','S','Y',28,'Fig. S5',4)]:
        grp=[]
        for i,g in enumerate(['NC','G1','G2']):
            v=r[f][n+i]
            assert 'PCCB-'+g in v.values()
            a,b=[np.array([a for k,a in v.items()if condition(k)])for condition in [lambda k:lo<=k<cut,lambda k:cut<=k<=hi]]
            grp.extend([a,b])
            for t,x in zip(['PBS','KG'],[a,b]):
                s1.append([line,'GABA',g,t,len(x),x.mean(),np.std(x,ddof=1),np.median(x),min(x),max(x)])
        for k in (1,2):
            A=grp[:2]+grp[2*k:2*k+2]
            m=np.array([v.mean()for v in A])
            obs=recover(*m)
            oms=[]
            for j,q in enumerate(A):
                for i in range(len(q)):
                    t=m.copy();t[j]=np.delete(q,i).mean();oms.append(recover(*t))
            delta=np.array(oms)[:,8]
            # scale of uncertainty if workbook entries were independent
            s2.append([line,k,*obs,min(delta),max(delta),np.sqrt(sum(v.var(ddof=1)/len(v)for v in A)),recover(*[np.median(v)for v in A])[8]])
        for label,cols in zip(['spikes','frequency','synch_index'],['BCD','GHI','LMN']):
            for col,g in zip(cols,['NC','G1','G2']):
                x=np.array([v[col]for i,v in r[e].items()if i>=start and col in v])
                s1.append([line,label,g,'unpaired',len(x),x.mean(),np.std(x,ddof=1),np.median(x),min(x),max(x)])
    for key,lo,hi,cols in [('ATP',13,20,'CDE'),('ROS',13,20,'HIJ'),('aKG',13,20,'MNO'),('succinyl_CoA',26,33,'CDE'),('succinate',26,33,'HIJ')]:
        for col,g in zip(cols,['NC','G1','G2']):
            v=np.array([r['Fig. 4'][i][col]for i in range(lo,hi+1) if col in r['Fig. 4'].get(i,{})])
            s3.append([key,g,len(v),v.mean(),np.median(v),v.min(),v.max()])
    save(out,'summary','line measure group condition entries mean sd median min max',s1)
    save(out,'rescue','line group cPBS cKG kPBS kKG control_shift KD_shift gap0 gap1 gap_reduction vs_untr_control vs_tr_control scale_interaction min_omit max_omit se_if_independent median_reduction',s2)
    save(out,'energy','assay U2F entries mean median min max',s3)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
