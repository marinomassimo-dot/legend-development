"""Read intact and V0-only counts separately. Compute first return under conditional clocks."""
from observed import *
from math import exp
import subprocess as sp,re
def run(d):
    src=d/'syp1.pdf'
    c=sp.check_output(['pdftotext','-layout',str(src),'-'],text=True)
    stats=[];data=[];rows=[]
    for i,typ,total in [(4,'intact',[3554,2380]),(5,'v0',[303,421])]:
        p=c.split('Supplementary Table '+str(i)+'. Copy numbers')[-1].split('Total examined')[0]
        cnt=np.array([[int(a)for a in x]for x in re.findall(r'^\s*([0-8])\s+(\d+)\s+(\d+)',p,re.M)])
        assert np.all(cnt[:,1:].sum(axis=0)==total)
        n=cnt[:,0]
        for j,g in enumerate(('WT','null')):
            y=cnt[:,j+1]
            for k,a in zip(n,y):data.append([typ,g,k,a])
            # zero-truncated Poisson MLE from strictly positive observations
            mean=n@y/(sum(y)-y[0])
            lo,hi=0.,10.
            for _ in range(60):
                lam=(lo+hi)/2
                if lam/(1-exp(-lam))>mean:hi=lam
                else:lo=lam
            stats.append([typ,g,sum(y),y[0],mean,n@y/sum(y),lam,y[0]/sum(y),exp(-lam)])
        if typ=='intact':
            for t in tsv('return.tsv'):
                if t['mode']!='OFF' or t['method']!='unweighted':continue
                for a in ('start','random'):
                    u=float(t[a+'_pre'])
                    for method in ('any','positive','one','two'):
                        for corr in (0,.5,1):
                            v=[]
                            for y in cnt[:,1:].T:
                                w=y/sum(y)
                                if method=='positive':w[0]=0;w=w/sum(w)
                                if method=='one':w=(n==1).astype(float)
                                if method=='two':w=(n==2).astype(float)
                                prob=(1-corr)*(1-(1-u)**n)+corr*(n>0)*u
                                v.append(prob@w)
                            rows.append([t['arm'],t['horizon_s'],a,method,corr,u,*v,v[1]-v[0]])
    write('copy_numbers','complex sample copies count',data)
    write('copy_fit','complex sample n zero mean_positive mean_all trunc_mle_lambda frac_zero expected_zero',stats)
    write('copy_response','series horizon_s origin support shared_fraction single_return WT null diff',rows)
    book=d/'syp8.xlsx'
    name,x=next(read(book,[2]))
    assert name=='ExtDataFig8i' and 'intact+V0' in x['B2'] and x['C2']=='Diameter (nm)'
    out=[];cell=[]
    for mode in ('all','positive'):
        arms=[]
        for a,b in [('B','C'),('D','E')]:
            vec=[(v,x[b+q[1:]])for q,v in x.items()if q[0]==a and isinstance(v,float)and (v>0 or mode=='all')]
            arms.append(np.array(vec))
        for band in [0,1,2,5,10]:
            ka,kb=[(p[:,1]//band if band else p[:,1]*0) for p in arms]
            w=[];z=[]
            for key in sorted(set(ka)&set(kb)):
                a,b=[p[q==key]for p,q in zip(arms,(ka,kb))]
                w.append(min(len(a),len(b)))
                z.append([*a.mean(axis=0),*b.mean(axis=0)])
                cell.append([mode,band,key,len(a),len(b),w[-1],*z[-1]])
            out.append([mode,band,*map(len,arms),sum(w),*np.average(z,axis=0,weights=w)])
    write('copy_size','subset band_nm WT_n null_n support WT_copies WT_diameter null_copies null_diameter',out)
    write('copy_size_bins','subset band_nm bin WT_n null_n support WT_copies WT_diameter null_copies null_diameter',cell)
    write('copy_inputs','file sha256',[(f.name,sha(f))for f in [src,d/'syp6.xlsx',book]])
if __name__=='__main__':run(Path(sys.argv[1]))
