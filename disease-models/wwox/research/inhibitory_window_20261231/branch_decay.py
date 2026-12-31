"""Cross-recipient contrasts and alternate-sweep repeatability. Exploratory."""
from paired import records,defaultdict,save,stats,selection,np,sys,Path
from choose import connect
from decay import ratio
def run(folder,out):
    sel=selection(folder)
    db=connect(folder)
    tau={}
    for i,br in enumerate(sel.values(),1):
        for kind,p,q in br:
            def ts(r):
                z=db.execute('select s.psp_decay_tau,i.tau from synapse s join pair p on p.id=s.pair_id left join intrinsic i on i.cell_id=p.post_cell_id where p.id=?',[r['pair_id']]).fetchone()
                return [x*1000 if x and x>0 else np.nan for x in z]
            tau[kind,i,p['preid']]=[ts(p),ts(q)]
    db.close()
    arr=records(folder,out)
    result=[];split=[]
    for typ in ['cross','like']:
        for rule in ['all','stable','near','former']:
            vv=defaultdict(list)
            for k,i,d,q,u,v in arr:
                if k!=typ:continue
                if rule=='stable'and any(z['sd']>=.35 or abs(z['shift'])>=.5 for z in [u,v]):continue
                if rule=='near'and abs(u['ref']-v['ref'])>5:continue
                if rule=='former'and (u['prev']<500 or v['prev']<500):continue
                def f(x,h):
                    ts=tau[k,i,d][h]
                    a=dict(first=x['first'],last=x['last'],late=x['late'],shift=x['shift'],adjust=x['late']-x['shift'],syn_tau=ts[0],mem_tau=ts[1])
                    for j,t in enumerate(ts):
                        if not np.isfinite(t):continue
                        for z in [.5,1,2]:
                            a[f'remaining_{j}_{z}']=x['late']-x['last']*ratio(t*z,(60,110))
                        a[f'late_support_{j}']=x['late']
                    return a
                A,B=f(u,0),f(v,1)
                for name in sorted(A.keys()&B.keys()):
                    if np.isfinite(A[name]+B[name]):vv[name,i,d].append([u['sweep'],A[name],B[name]])
            for name in sorted({k for k,i,d in vv}):
                by=defaultdict(list); halves=defaultdict(list)
                for (key,i,d),r in vv.items():
                    if name!=key:continue
                    y=np.array(sorted(r))[:,1:]
                    by[i].append(y.mean(0))
                    if len(r)>=4:halves[i].append([y[::2].mean(0),y[1::2].mean(0)])
                a,b=np.array([np.mean(x,0)for x in by.values()]).T
                result.append([typ,rule,name,len(a),round(float(np.median(a)),5),round(float(np.median(b)),5),*stats(a-b)])
                if len(halves)<2:continue
                y=np.array([np.mean(x,0)for x in halves.values()])
                for j,u in [('A',y[:,:,0]),('B',y[:,:,1]),('A-B',y[:,:,0]-y[:,:,1])]:
                    x,z=u.T
                    split.append([typ,rule,name,j,len(u),int(sum(x>0)),int(sum(z>0)),int(sum((x>0)==(z>0))),round(float(np.median(abs(x-z))),5),round(float(np.mean(abs(x-z))),5)])
    save(out/'branch_decay.tsv','type rule endpoint experiments median_A median_B positive_gap q25 median_gap q75 mean_gap omit_low omit_high',result)
    save(out/'branch_split.tsv','type rule endpoint arm experiments odd_positive even_positive sign_agreement median_abs_difference mean_abs_difference',split)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
