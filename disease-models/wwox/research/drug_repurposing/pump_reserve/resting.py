"""PB03 challenge. Constant basal input, stationary starts and shared reference."""
from summarize import *
extra='NaRest KRest ARest PRest basal_extra relative_n relative_k relative_nadir relative_peak basal_J NaAfter KAfter min_ATP_first first_Na first_K'.split()
cols=outputs+extra
def one(row,l,i,mode,demand=1.):
    answer=simulate(row,l,i,mode,common=True,trace=True,demand=demand)
    if answer is None:return None
    vals,z=answer
    n,k,a,p=z[0,:4];rate0=-(n-row[0])*row[13]/3.
    ref=row[0]
    def auc(c,beg,end):return np.trapezoid(np.maximum(z[beg:end+1,c]-z[0,c],0),dx=.125)
    # J at rest reconstructed independently from the reference law and current.
    from capacity import ion
    n0,a0,km,h,v,u,b=row[:7]
    steady=v*((1-u)*ion('a1b1',n0,3.,h)+u*((1-b)*ion('a2b1',n0,3.,h)+b*ion('a2b2',n0,3.,h)))*a0/(km+a0)
    assert abs(rate0+(k-3.)*row[12]/(2*row[14]))<1e-9
    if not demand:assert np.max(abs(z[:,:4]-z[0,:4]))<1e-5
    return np.r_[vals,n,k,a,p,rate0,auc(0,256,320),auc(1,256,320),min(z[:,2])/a,max(z[:,2])/a,steady+rate0,z[-1,0]-n,z[-1,1]-k,min(z[:33,2]),auc(0,0,32),auc(1,0,32)]
def go(t,s,m):
    prm=design(s,m)
    out=np.full((len(prm),2,2,4,len(cols)),np.nan)
    start=time.monotonic()
    tested=0
    for j,row in enumerate(prm):
        if j<8:
            check=one(row,1+2*(j%2),j//2,0,0.)
            tested+=check is not None
        for mode,il,i in itertools.product(range(2),range(2),range(4)):
            val=one(row,1+2*il,i,mode)
            if val is not None:out[j,mode,il,i]=val
        if j==0 or (j+1)%64==0 or j+1==len(prm):
            print(s,j+1,round(time.monotonic()-start,1),tested,flush=True)
            np.savez(t/('rest_'+str(s)+'.npz'),params=prm,z=out,cols=cols,nzero=tested)
if __name__=='__main__':go(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
