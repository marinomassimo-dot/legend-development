"""Optimistic check of selective shortening of OFF with unchanged active lifetime."""
from sync_timing import *
def solve(a):
    # Work directly with slack for both individual and combined changes.
    m=a.reshape(-1,a.shape[-1]).copy()
    m[:,-1]-=.02*m[:,-2];m[:,-2]=1.
    z=linprog([0]*(m.shape[1]-2)+[-1],A_ub=m[:,:-1],b_ub=m[:,-1],bounds=[(0,1)]*(m.shape[1]-2)+[(-2,2)],method='highs',options={'threads':1,'primal_feasibility_tolerance':1e-9})
    assert z.success
    return z.x[:-1],-z.fun
def main(root):
    p.work=root/'preserve'
    p.work.mkdir(exist_ok=True)
    shutil.copytree(root/'inputs',p.work/'inputs',dirs_exist_ok=True)
    draws=(892713,149835)
    grid=[(n,1,10,.03,d,b)for d,b in [(15,1),(0,0)]for n in [18,24,32,48,64]]
    u.compute(grid,draws,preserve=True)
    rows=[]
    for k,e in itertools.product(grid,repeat=2):
        if k[4]!=e[4]:continue
        for split in (0,1):
            (a,w),(b,t)=[matrix(k,e,s,0,0,split,u.fresh)for s in draws]
            for label,cols in [('both',slice(None)),('0.8',slice(16,None,2)),('0.6',slice(17,None,2))]:
                def pick(v):
                    if label=='both':return v
                    return np.concatenate([v[:,:16],v[:,cols]],1)
                A=pick(a);B=pick(b)
                v,m=solve(A)
                def metrics(M):
                    s=M[:,:,-1]-M[:,:,:-2]@v
                    j=26 if label=='both' else 21
                    return s[:,:16].min()+.10,s[:,16:j].min(),.005-s[:,j:].min()
                def margin(val):
                    l,i,c=val
                    return min(l-.1,i-.02,.005-c)
                assert abs(margin(metrics(A))-m)<1e-7
                L,I,E=metrics(B)
                rep=margin((L,I,E))
                # Optimistic E alone. Ignore I and reference floors. No E feasibility if negative.
                erow=A[:,26 if label=='both' else 21:]
                _,es=solve(erow)
                rows.append(dict(lag=k[4],i=k[0],e=e[0],split=split,action=label,work=min(w,t),fit=m,replay=rep,ok=int(min(w,t)>=.98 and min(m,rep)>=0),floor=L,gain=I,cost=E,bestCost=.005-es))
    save('preserve.tsv',rows)
if __name__=='__main__':p.trials=int(sys.argv[2]);main(Path(sys.argv[1]))
