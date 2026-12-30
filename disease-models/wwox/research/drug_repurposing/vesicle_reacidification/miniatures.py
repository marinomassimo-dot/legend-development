"""Mouse cortical cultures only. Targeted panels of PMID 33833240, source workbook."""
import zipfile,xml.etree.ElementTree as E,sys
def get(path,nam,m):
 f=zipfile.ZipFile(path);ids={x.get('name'):x.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id') for x in E.fromstring(f.read('xl/workbook.xml')).findall('.//{*}sheet')}
 files={x.get('Id'):x.get('Target') for x in E.fromstring(f.read('xl/_rels/workbook.xml.rels'))}
 tags=[''.join(x.itertext()) for x in E.fromstring(f.read('xl/sharedStrings.xml'))]
 for ev,row in E.iterparse(f.open('xl/'+files[ids[nam]])):
    if row.tag.split('}')[-1]!='row':continue
    ix=int(row.get('r'))
    if ix>m:break
    arr={}
    for c in row.findall('{*}c'):
        val=c.findtext('{*}v')
        if not val:continue
        if c.get('t')=='s':val=tags[int(val)]
        arr[c.get('r')]=val
    yield ix,arr
    row.clear()
from common import *
from math import sqrt,erfc,comb
from functools import lru_cache

def p_t(t,df):
    # even degrees of freedom, transform t to x=t/sqrt(t*t+df)
    assert df>0 and df%2==0
    x=abs(t)/sqrt(t*t+df);m=df//2-1
    integral=lambda z:sum((-1)**i*comb(m,i)*z**(2*i+1)/(2*i+1) for i in range(m+1))
    return 1-integral(x)/integral(1.)
@lru_cache(None)
def ways(n,m,u):
    if u<0 or u>n*m:return 0
    if n*m==0:return int(u==0)
    return ways(n,m-1,u-n)+ways(n-1,m,u)
def tests(x,y):
    n=len(x);m=len(y)
    t=(x.mean()-y.mean())/sqrt((x.var(ddof=1)+y.var(ddof=1))/n)
    assert n==m
    v=x[:,None]-y[None,:]
    u=min((v>0).sum(),(v<0).sum())+.5*(v==0).sum()
    c=np.unique(np.r_[x,y],return_counts=True)[1]
    sigma=sqrt(n*m/12*(n+m+1-sum(c**3-c)/((n+m)*(n+m-1))))
    norm=erfc(max(0,n*m/2-u-.5)/sigma/sqrt(2))
    exact=2*sum(ways(n,m,k) for k in range(int(u)+1))/comb(n+m,n) if max(c)==1 else np.nan
    return t,p_t(t,n+m-2),u,norm,exact
def sensitivity(tag,x,y,fx,fy):
    # Fixed positive threshold on all recordings, deterministic common proportional change.
    r=fy.mean()/fx.mean()
    desired=y.mean()
    for name,q in [('joint_min',min(x.min(),y.min())),('control_min',x.min())]:
        for model in ['direct_mean_scale','drop_quantile','best_joint']:
            if model=='direct_mean_scale':k=desired/x.mean()
            elif model=='drop_quantile':k=q/np.quantile(x,1-r)
            else:
                p=np.sort(x)
                z=np.arange(.01,1.00001,.0001)
                ix=np.searchsorted(p,q/z);count=len(p)-ix
                mu=z*np.r_[np.cumsum(p[::-1])[::-1],0][ix]/np.maximum(count,1)
                k=z[np.argmin(np.maximum(abs((count/len(p))/r-1),abs(mu/desired-1)))]
            a=x[x*k>=q]*k
            yield [tag,name,q,model,k,len(a)/len(x),r,a.mean(),desired,max(abs((len(a)/len(x))/r-1),abs(a.mean()/desired-1))]
def main(path):
    summary=[];scales=[];checks=[];cell=[]
    for tab,channel,cc,ev in [('Supplementary Fig. 12','I','CDKL','QR'),('Figure 9','E','BCIJ','OP')]:
        xx={i:r for i,r in get(path,tab,20002) if i>=3}
        x,y,fx,fy=[np.array([float(xx[i][k+str(i)]) for i in range(3,23)]) for k in cc]
        a,b=[np.array([float(xx[i][k+str(i)]) for i in range(3,20003)]) for k in ev]
        for j,(u,v) in enumerate([(x,a),(y,b)]):
            assert np.isclose(u.mean(),v.mean(),atol=1.e-4)
            blocks=v.reshape(20,1000).mean(axis=1)
            checks.append([channel,j,cc[j],ev[j],float(xx[24][cc[j]+'24']),u.mean(),v.mean(),v.min(),np.max(np.abs(u-blocks))])
        for kind,g,h in [('pA',x,y),('events_per_min',fx,fy)]:
            loo=np.r_[h.mean()/((g.sum()-g)/19),((h.sum()-h)/19)/g.mean()]
            summary.append([channel,kind,len(g),len(h),g.mean(),h.mean(),h.mean()/g.mean(),min(loo),max(loo),*tests(g,h)])
        # Treat each control cell as a reference stratum. Unknown detection threshold
        # can range up to its minimum. Weight frequencies per minute and means equally by cell.
        blocks=a.reshape(20,1000)
        assert np.allclose(blocks.mean(axis=1),x,atol=1.e-4)
        scale=np.arange(100,10001)/10000
        frequency=np.zeros(len(scale));uppermean=np.zeros(len(scale));silent=np.zeros(len(scale))
        for event,rate in zip(blocks,fx):
            v=np.sort(event)
            i=np.searchsorted(v,v.min()/scale)
            frequency+=(len(v)-i)*rate/len(v)
            # If no detected event, give the stratum its largest possible scaled current.
            uppermean+=scale*np.where(i==len(v),v[-1],np.r_[np.cumsum(v[::-1])[::-1],0][i]/np.maximum(len(v)-i,1))
            silent+=(i==len(v))
        frequency/=fx.sum();uppermean/=len(blocks)
        assert np.isclose(frequency[-1],1) and np.isclose(uppermean[-1],x.mean())
        cutoff=fy.mean()/fx.mean()
        for relax in [0,.05,.1]:
            possible=frequency<=cutoff*(1+relax)
            assert np.any(possible)
            peak=np.argmax(uppermean*possible)
            cell.append([channel,relax,cutoff,scale[possible].max(),uppermean[peak],scale[peak],y.mean(),uppermean[peak]/y.mean(),int(silent[peak]),frequency[np.searchsorted(scale,y.mean()/x.mean())]])
        scales.extend(sensitivity(channel,a,b,fx,fy))
    save('mini_strata.tsv','channel tolerance target_rate_ratio largest_scale mean_upper scale_at_upper target_mean upper_relative silent_cells min_rate_at_rounded_up_mean_scale',cell)
    save('mini_checks.tsv','channel mutant column event_column cached_mean mean20 pooled_mean min_pA block_max_delta',checks)
    save('mini_summary.tsv','channel unit WT_cells mut_cells WT mut ratio drop_min drop_max t p_t U_smaller p_U_normal_continuity p_U_exact_no_ties',summary)
    save('mini_stress.tsv','channel ceiling cutoff_pA model scale predicted_retained observed_rate_ratio predicted_mean observed_mean max_relative_mismatch',scales)
    save('mini_input.tsv','file sha256',[[path.name,digest(path)]])
if __name__=='__main__':main(Path(sys.argv[1])/'41467_2021_22389_MOESM6_ESM.xlsx')
