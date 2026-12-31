"""Recompute the same state-conditioned histories, accumulating per-event squares."""
from history_run import *
import policy as p
from joint import *
def square(work,trials):
    source=(root/'history.cpp').read_text()
    term='u.x[a][j]+=x[a][j];'
    assert source.count(term)==1
    code=source.replace(term,'u.x[a][j]+=x[a][j]*x[a][j];')
    fn=work/'squares.cpp';fn.write_text(code)
    subprocess.run(['g++','-std=c++17','-O3','-I',str(root),str(fn),'-o',str(work/'squares')],check=True)
    for i,k in enumerate(settings()):
        for seed in seeds:
            path=location(work,k,trials,seed).with_suffix('.square')
            h=seal(work,k,trials,seed);h.update(code.encode())
            tag=path.with_suffix('.square.sha256')
            if path.exists() and tag.exists():
                h.update(path.read_bytes());assert h.hexdigest()==tag.read_text().strip();continue
            line=subprocess.check_output([str(work/'squares'),str(work/'inputs'),*map(str,(*k,trials,seed))])
            assert len(line.splitlines())==896
            h.update(line);path.write_bytes(line);tag.write_text(h.hexdigest()+'\n')
            print(time.strftime('%F %T',time.gmtime()),i,k,seed,h.hexdigest()[:10],flush=True)
    print('squares complete',flush=True)
@lru_cache(maxsize=85)
def second(k,seed):
    v,fu=load(k,seed)
    t=location(p.work,k,p.trials,seed).with_suffix('.square')
    data=np.loadtxt(t,dtype=str).reshape(4,14,2,8,30)
    assert np.array_equal(data[...,5].astype(float),fu)
    y=data[...,6:].astype(float).reshape(v.shape)
    # moment bounds on unsigned bins only
    assert (y[:,:12]<=v[:,:12]+1e-8).all()
    assert (v[:,:12]**2<=y[:,:12]*fu[:,:12,...,None,None,None,None]+1e-8).all()
    return y,fu
def extra(k,e,z,h,ind,a,b,v):
    c,_=matrix(k,e,seeds[0],h,z,ind,second);d,_=matrix(k,e,seeds[1],h,z,ind,second)
    r={}
    for weight,tag in [(0.5,'half'),(1.,'full')]:
        # Stack by type since the first 16 constraints and next 10 have fixed roles.
        u=np.concatenate([q[:,l:h]for l,h in [(0,16),(16,26),(26,None)]for q in (a,(1-weight)*a+weight*c)],1)
        # The optimizer verifies against the single-window score, so solve stacked directly here.
        m=u.reshape(-1,u.shape[-1]).copy();m[:,-1]-=.02*m[:,-2];m[:,-2]=1
        sol=linprog([0]*(m.shape[1]-2)+[-1],A_ub=m[:,:-1],b_ub=m[:,-1],bounds=[(0,1)]*(m.shape[1]-2)+[(-2,2)],method='highs',options={'threads':1,'primal_feasibility_tolerance':1e-9})
        assert sol.success
        x=sol.x[:-1];f=(1-weight)*b+weight*d
        fit=min(evalrule(a,x),evalrule((1-weight)*a+weight*c,x));assert abs(fit+sol.fun)<1e-7
        ref=score(f,v)
        r.update({tag+'I':ref[1],tag+'E':ref[2],tag+'base':ref[0],tag+'fit':fit,tag+'test':min(evalrule(b,x),evalrule(f,x))})
    return r
if __name__=='__main__':
    p.work=Path(sys.argv[1]);p.trials=int(sys.argv[2])
    if sys.argv[3]=='compute':square(p.work,p.trials)
    else:
        run('moment_policy.tsv',extra)
