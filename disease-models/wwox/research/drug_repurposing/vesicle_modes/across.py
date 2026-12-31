"""Joint scheduling stress on VM31 trajectories. No new biological observations."""
from opportunity import *
from tools_vt import write
from collections import defaultdict
def run(folder):
    post=[];total=defaultdict(list);gates=defaultdict(list)
    for path in sorted(folder.glob('*.npz')):
        raw=np.load(path);v=raw['means'];n=len(v)
        arm,a=path.stem.split('_',1);origin,assoc=a.rsplit('_',1)
        for ck,(i,e) in enumerate([(0,1),(2,3),(2,2)]):
            for h,op in enumerate(choice):
                def metric(c,q):
                    a=v[:,:,:,c]
                    delta=np.take(a[:,:,1:]-a[:,:,:1],jj[h,q],axis=-1)
                    return delta.mean(0),delta.std(0,ddof=1)/sqrt(n)
                I,U=metric(i,0);E,V=metric(e,1)
                for j,m,b in np.ndindex(I.shape[:-1]):
                    clk=list(clocks)[ck];scenario=list(basis)[1+m]
                    signal=('continuous','above10','above50','above90')[j]
                    key=(scenario,clk,op,signal)
                    a=(I[j,m,b]-3*U[j,m,b]>=.02)&(E[j,m,b]+3*V[j,m,b]<=.005)
                    bad=E[j,m,b]-3*V[j,m,b]>.005
                    total[key].append([a.any(),np.sum(a),bad.any(),a.any() and not bad.any(),(a[1:]&a[:-1]).any(),a.any()and (E[j,m,b]+3*V[j,m,b]<=.005).all(),a.any()and np.max(I[j,m,b])>.05])
                    if j==0:
                        for k in np.flatnonzero(a):
                            ix=(np.arange(len(tt))>k)&bad
                            post.append([arm,origin,assoc,*key,('retained','60s','15s')[b],tt[k],I[j,m,b,k],E[j,m,b,k],tt[ix][0]if ix.any()else None,E[j,m,b].max(),int(bad.any())])
                        for k,t in enumerate(tt):
                            gates[(*key,b,t)].append(int(a[k]))
    write('timing_cases','arm start association mode clock time_assumption signal loss gap I_change E_change next_breach max_E ever_breach',post)
    write('timing_profiles','mode clock opportunity signal profiles any_pass pass_count any_breach pass_no_breach adjacent pass_all_safe maxI5',[[*k,len(r),*np.sum(r,0)]for k,r in sorted(total.items())])
    write('timing_consensus','mode clock opportunity signal loss_index gap cases passing',[[*k,len(r),sum(r)]for k,r in sorted(gates.items())if sum(r)])
if __name__=='__main__':run(Path(sys.argv[1]))
