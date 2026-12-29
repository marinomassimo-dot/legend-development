"""Audit three public eLife sheets, PMID 38856179. Standard-library XLSX parser from 198.
Download each filename from https://pmc-oa-opendata.s3.amazonaws.com/PMC11164532.1/
python3 chem229.py CACHE OUT
"""
from reader198 import tables
from junction215 import *
from itertools import combinations
import math
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def fold(v):
    ctrl,treated=v.T
    z=treated/ctrl
    t=(treated-ctrl).mean()/((treated-ctrl).std(ddof=1)/math.sqrt(len(ctrl)))
    # two-sided paired t, df=3
    a=math.atan(abs(t)/math.sqrt(3))
    pv=1-(2*a+math.sin(2*a))/math.pi
    return [ctrl.mean(),treated.mean(),treated.mean()/ctrl.mean(),z.mean(),np.exp(np.mean(np.log(z))),sum(z>1),min(z),max(z),t,pv]
def f4(s,out):
    groups={'WT':[(79,80,'IJK'),(131,132,'FGH'),(135,136,'FGH'),(137,138,'FGH')],
            'KO':[(30,29,'GHI'),(81,82,'IJK'),(83,84,'IJK'),(133,134,'FGH')]}
    per=[];summary=[];sets={};modes=['PLP','PL','reported_ratio','ratio_of_dish_means']
    for group,arms in groups.items():
        v=[]
        for i,j,cols in arms:
            assert 'DMSO' in s[i].get('B',s[i].get('C')) and 'DHF' in s[j].get('B',s[j].get('C'))
            for k in (i,j):assert group in s[k].get('B',s[k].get('C'))
            pair=[]
            for k in [i,j]:
                p,b,q=[s[k][h]for h in cols]
                if cols=='IJK':
                    assert np.isclose(q,np.mean([s[r]['G']/s[r]['H']for r in [k,k+6]]))
                else: assert np.isclose(p/b,q)
                pair.append([p,b,q,p/b])
            a=np.array(pair)
            per.append([group,i,j,*a.ravel(),*(a[1]/a[0])])
            v.append(a)
        v=np.stack(v)
        sets[group]=v
        for k,what in enumerate(modes):
            y=v[:,:,k];z=y[:,1]/y[:,0]
            om=np.array([np.delete(y,g,axis=0).mean(0)for g in range(4)])
            r=om[:,1]/om[:,0]
            summary.append([group,what,*fold(y),min(r),max(r)])
    save(out,'replay','arm row_c row_t cPLP cPL cR cMeans tPLP tPL tR tMeans fPLP fPL fR fMeans',per)
    save(out,'audit','arm metric ctrl treated ratio_means avg_ratio geo_ratio rise lowest highest paired_t p_df3 min_omit max_omit',summary)
    dif=[]
    for k,what in enumerate(modes):
        data=np.vstack(list(sets.values()))[:,:,k]
        for name,y in [('relative',np.log2(data[:,1]/data[:,0])),('absolute',data[:,1]-data[:,0])]:
            # descriptive reference only, label exchangeability is unverified
            ref=y[:4].mean()-y[4:].mean()
            all_d=[y[list(ix)].mean()-np.delete(y,ix).mean()for ix in combinations(range(8),4)]
            # Control the WT/KO margins separately in each of the three assay blocks.
            blocks=[[0,5,6],[1,2,3,7]]
            blocked=[]
            for j in blocks[0]:
                for z in combinations(blocks[1],3):
                    a=[j,*z]
                    blocked.append(y[a].mean()-np.delete(y,a).mean())
            dif.append([what,name,ref,sum(abs(z)>=abs(ref)-1e-10 for z in all_d),len(all_d),sum(abs(z)>=abs(ref)-1e-10 for z in blocked),len(blocked)])
    save(out,'interaction','measurement scale WT_minus_KO extreme allocations block_extreme block_allocations',dif)
def f1(s,out):
    xx=[];res=[]
    for lo,hi,delta in [(39,51,13),(92,103,12)]:
        for i in range(lo,hi):
            a=s[i];b=s[i+delta];assert a['F'].strip()==b['F'].strip()and a['H']==b['H']
            y=a['I'];z=b['I'];assert y>z>0
            xx.append([int(a['H']),int(a['F'].strip().startswith('KO')),lo,y,z,y-z,z/y])
    t=np.array(xx);assert len(t)==23
    for filt in [0,39,92]:
        for label,jj in [('young',t[:,0]<=42),('older',t[:,0]>=252)]:
            v=t[jj&((t[:,2]==filt)if filt else True)]
            a=v[v[:,1]==0];b=v[v[:,1]==1]
            for k,m in enumerate(['total','depleted','difference','fraction'],3):
                x=a[:,k];y=b[:,k]
                r=[np.delete(y,i).mean()/x.mean()for i in range(len(y))]+[y.mean()/np.delete(x,i).mean()for i in range(len(x))]
                res.append([filt,label,m,len(x),len(y),x.mean(),y.mean(),y.mean()/x.mean(),min(r),max(r)])
    save(out,'brain','block age measure wt_n ko_n WT KO ratio min_omit max_omit',res)
def f2(s,out):
    v=[]
    for k in ['N','O','P','Q','R','S','T','U','V','W','X','Y','Z','AA','AB']:
        z=[s[i][k]for i in [14,24,34]]
        v.append([k,s[7][k],np.mean(z),min(z),max(z)])
    save(out,'enzyme','column nominal_uM normalized_mean low high',v)
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    a,b,c=dict(tables(cache,'229.sha256')).values()
    f4(c,out);f1(a,out);f2(b,out)
