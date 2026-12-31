"""One recorded loop, one experiment unit. Separate commands in the same sweep."""
from contrast import defaultdict,Path,sys,save,np,stats,json
from voltage import readfile
from reverse import back

def per(path,i,low,stable):
    data=[v for v,x,y in readfile(path,i)]
    a=[v for v in data if v['arm']==1]
    d=defaultdict(list)
    for v in data:
        if v['target'] or not(v['train'] and v['probe'] and low<=v['ref']<=-45):continue
        if stable and (v['sd']>=.35 or abs(v['shift'])>=.5):continue
        d[v['sweep']].append(v)
    out={}
    for s,r in d.items():
        z=[v for v in r if v['arm']==1]
        w=[v for v in r if v['arm']!=1]
        if not (z and w):continue
        assert len(z)==1 and len({v['gap']for v in r})==1
        z=z[0]
        u=np.array([z[k]-np.mean([q[k]for q in w])for k in ('first','last','late','relative','absolute')])
        out[s]=(z['gap'],np.r_[u,u[3]-u[0],u[1]-u[0]])
    return out,[len(a),sum(v['target']for v in a),sum(v['train']and v['probe']for v in a),len(out)]

def run(folder,out):
    info=[];allsets=defaultdict(list)
    mask=Path(__file__).parent/'reverse_files.tsv'
    # Freeze any incomplete acquisition at the first scored set.
    known={}
    if mask.exists():
        import csv
        with mask.open()as f:known={int(z['draw']):z['status']for z in csv.DictReader(f,delimiter='\t')}
    for r in back(folder):
        ex=r['ext_id'];i=r['index']
        path=folder/'reverse'/(ex+'.json')
        details=json.loads(path.read_text())if path.exists()else {}
        status=known.get(i,'pass'if 'audit'in details else details.get('skip') or details.get('error') or 'not_acquired')
        tag=[i,ex,r['rev_id'],r['pair_id'],status]
        if status!='pass':
            info.append([*tag,*['-']*9]);continue
        assert details['multipart8'] and details['sha256']==json.loads((folder/(ex+'.json')).read_text())['sha256']
        for rule in ['main','stable','equal']:
            x,m=per(folder/(ex+'.npz'),i,-65,rule=='stable')
            y,n=per(path.with_suffix('.npz'),i,-65 if rule=='equal'else -85,rule=='stable')
            both=sorted(x.keys()&y.keys())
            assert all(x[s][0]==y[s][0]for s in both)
            if rule=='main':
                info.append([*tag,*m,*n,len(both)])
                assert m[3]==r['forward']
            if not both:continue
            val=np.array([[x[s][1],-y[s][1]]for s in both])
            allsets[rule].append(val)
            if rule=='main':
                if len(both)>=4:allsets['four'].append(val)
                for gap in (125,250,500):
                    idx=[x[s][0]==gap for s in both]
                    if any(idx):allsets[str(gap)].append(val[idx])
    save(out/'reverse_files.tsv','draw experiment outgoing incoming status pv_trains ex_target_crossing pv_success pv_matched ex_trains pv_target_crossing ex_success ex_matched joint',info)
    summary=[];together=[]
    for rule,vv in allsets.items():
        a=np.stack([v.mean(0) for v in vv])
        for j,k in enumerate(['first','last','late','probe','absolute','probe_minus_first','last_minus_first']):
            ids=[rule,k,len(vv),sum(map(len,vv))]
            x,y=a[:,0,j],a[:,1,j]
            for arm,v in [('pv_to_ex',x),('ex_to_pv',y)]:summary.append([*ids,arm,*stats(v)])
            z=(x>0)*2+(y>0)
            together.append([*ids,*np.bincount(z,minlength=4)])
    hdr='rule endpoint experiments sweeps '
    save(out/'reverse_stats.tsv',hdr+'direction positive q25 median q75 mean omit_low omit_high',summary)
    save(out/'reverse_joint.tsv',hdr+'neither excitatory_only inhibitory_only both',together)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
