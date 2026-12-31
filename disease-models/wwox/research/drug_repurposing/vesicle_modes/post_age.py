"""One completed retrieval. Mathematical sensitivity to phase and age, not observation timing."""
from renewal import *
def trajectory(u,v,life,leak):
    out=[]
    for on,off in [(1,1),(.7,.6),(.6,.6)]:
        a,p,_=rv(v,np.ones_like(v),off,.1)
        b,q,_=rv(u,np.ones_like(u),on,.1)
        A,B,D,Q=comp(a,b,life,leak,.1,240)
        by=np.stack([B,np.stack([residual(A,B,D,Q,p,0),residual(A,B,D,Q,q,1)])])
        out.append(by)
    return np.array(out)
def run(path):
    d={(n,m):v for n,m,period,_,_,v,_,_ in extract(path)if period=='pre'}
    rows=[];ranges=[];times=[];cache={}
    mix=np.arange(101)/100.
    for clock,leak in product(['optical','fastE'],[15,60,inf]):
        E,I=(26.5,36.3)if clock=='optical'else(7,25)
        mat=[]
        for k in cols:
            args=(d[k,'ON'],d[k,'OFF'])
            z=np.stack([trajectory(*args,t,leak)for t in (E,I)])
            mat.append(z)
        mat=np.array(mat)
        for label,sl in [('fresh',slice(0,1)),('residual',slice(1,2)),('both',slice(None))]:
            x=mat[:,:,:,sl,:,:]
            diff=x[:,:,1:]-x[:,:,0:1]
            # Fraction of initially OFF slots in the respective cell population.
            hi=np.full(2401,-1);lo=np.full(2401,101)
            for i,f in enumerate(mix):
                z=f*diff[:,:,:,:,0,:]+(1-f)*diff[:,:,:,:,1,:]
                okE=z[:,0].max((0,1,2))<=1e-10
                okI=z[:,1].min((0,1,2))>=.02
                hi[okE]=i;lo[okI]=np.minimum(lo[okI],i)
            a=diff[:,1,:,:,0,:].min((0,1,2))
            b=diff[:,0,:,:,1,:].max((0,1,2))
            p=(hi>=0)&(lo<=100);sep=np.maximum(0,lo-hi)
            starts=np.flatnonzero(p&~np.r_[False,p[:-1]]);ends=np.flatnonzero(p&~np.r_[p[1:],False])
            for s,t in zip(starts,ends):
                ranges.append([clock,leak,label,s/10,t/10,sep[s:t+1].min(),max(a[s:t+1]),max(b[s:t+1])])
            for sec in (3,6,10,15,20,30,45,60,90,120,180,240):
                j=sec*10
                times.append([clock,leak,label,sec,a[j],b[j],int(p[j]),lo[j]if lo[j]<=100 else None,hi[j]if hi[j]>=0 else None])
            rows.append([clock,leak,label,p.sum(),len(starts),sum(p&(lo==100)&(hi==0)),min(sep[p])if p.any()else None,sum(p&(lo<=80)&(hi>=20)),sum(p&(lo<=hi))])
    write('age_window','clock tau origin samples runs extremeOnly minSep moderate shared',rows)
    write('age_detail','clock tau origin seconds worstIoff worstEon feasible minimumI maximumE',times)
    write('age_range','clock tau origin start end minSep peakI peakE',ranges)
if __name__=='__main__':run(Path(sys.argv[1]))
