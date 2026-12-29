"""Calibrate post hoc PV Acan and Sptb pair against other public perturbations.
Usage python3 null192.py CACHE OUT SCRATCH. Pinned inputs in pool191 and stand187.
The selected comparison set of eight markers is a stress test, not family-wise inference.
"""
from stand187 import *
from concurrent.futures import ProcessPoolExecutor
def features(cache,tag,cat):
    fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    def field(name):
        return np.frombuffer(gzip.decompress((cache/(name+'.gz')).read_bytes()),fields[name]['arrType'].lower())
    names=lambda k:[s for s,n in fields[k]['valCounts']]
    sub=names('predicted_subclass')
    pv=sub.index('052 Pvalb Gaba')
    sst,=[i for i,l in enumerate(sub) if l.startswith('053 ')]
    keep=((field('region_level2')==names('region_level2').index('Isocortex')) &
          (field('neuron_type')==names('neuron_type').index('GABA')) &
          np.isin(field('predicted_subclass'),[pv,sst]) & (field('num_guides')==1))
    assert np.array_equal(tag,field('gene_target')[keep])
    assert np.array_equal(cat,field('predicted_subclass')[keep]==pv)
    a={}
    for l in (HERE/'pool191.sha256').read_text().splitlines():
        sha,name=l.split()
        blob=(cache/name).read_bytes()
        assert hashlib.sha256(blob).hexdigest()==sha
        b=zlib.decompress(blob)
        pos=2+int.from_bytes(b[:2],'little')
        assert b[2:pos].decode()==name[:-4]
        yield name[:-4],np.frombuffer(b,dtype='<f4',offset=pos)[keep].astype(float)


genes='Wwox Acan Sptb Ank1 Kcnc1 Nrcam Tnr Bcan Hapln1'.split()

def begin(cache):
    names,tag,d,meta,gu,cat,v,lit=study(cache)
    a={}
    for name,val in features(cache,tag,cat):
        if name not in genes:continue
        raw=np.expm1(val)*d/10000
        assert np.min(raw)>=0 and np.abs(raw-np.rint(raw)).max()<0.001
        a[name]=np.rint(raw)
    v=np.column_stack([a[g]for g in genes])*1e6/d[:,None]
    return names,tag,d,meta,gu,cat,v,lit

def permute(args):
    j,ctrl,case,ix,w,s,a,values,observed_fold=args
    rng=np.random.default_rng([192,case,j,ctrl])
    # Permute the target within the same stratum against one control type.
    # Retain the other arm. Each source and stratum keeps its original counts.
    fixed=w[a==3-ctrl]@values[a==3-ctrl]
    strata=[]
    for h in np.unique(s):
        sub=(s==h)&((a==0)|(a==ctrl))
        y=values[sub]
        n=sum(sub&(a==0))
        c=w[(s==h)&(a==ctrl)][0]
        t=w[(s==h)&(a==0)][0]
        assert n and n<len(y)
        strata.append((y,n,t,c))

    counts=np.zeros(7,np.int64)
    obs=observed_fold
    mid=np.sqrt(obs[1]*obs[2])
    for h in range(40):
        r=500
        tx=np.zeros((r,values.shape[1]))
        cx=tx.copy()+fixed
        for y,n,t,c in strata:
            if n==1:z=y[rng.integers(len(y),size=r)]
            else:
                ids=np.argpartition(rng.random((r,len(y))),n-1,axis=1)[:,:n]
                z=y[ids].sum(1)
            tx+=t*z
            cx+=c*(y.sum(0)-z)
        with np.errstate(divide='ignore',invalid='ignore'):
            f=2*tx/cx
        good=np.isfinite(f).all(axis=1)
        f=f[good]
        best=np.sort(f[:,1:],axis=1)[:,:2]
        counts+=np.array([len(f),sum(f[:,0]<=obs[0]),sum(f[:,1]<=obs[1]),sum(f[:,2]<=obs[2]),
            sum((f[:,1]<=obs[1])&(f[:,2]<=obs[2])),
            sum(f[:,1]*f[:,2]<=mid*mid),sum(best[:,0]*best[:,1]<=mid*mid)])
    return [case,j,ctrl,*counts]

def run(cache,out,tmp):
    start=time.monotonic()
    names,tag,d,meta,gu,cat,v,lit=begin(cache)
    target=names.index('Wwox')
    token=hashlib.sha256(Path(__file__).read_bytes()+b''.join((HERE/f).read_bytes() for f in ('stand187.py','match185.py','pool191.sha256'))).hexdigest()[:16]
    control=np.flatnonzero(tag<4)
    header='case id comparator valid wwox_low acan_low sptb_low both_low geometric_low any_pair_low'
    batch=40
    table=[];jobs=[]
    with ProcessPoolExecutor(max_workers=2) as ex:
        for case,mask in enumerate([cat]):
            for first in range(4,len(names),batch):
                file=tmp/('draw192-'+token+'-'+str(case)+'-'+str(first)+'.tsv')
                jobs=[]
                for j in range(first,min(len(names),first+batch)):
                    use=np.r_[np.flatnonzero(tag==j),control]
                    p=population(j,use,tag,d,meta,mask,5)
                    q=subset(p,np.ones(len(p[0]),bool))
                    if q is None or len(set(q[-1]))<12:continue
                    ix,w,s,a,src=q
                    _,f=observed(q,v)
                    z=f
                    if not np.isfinite(z).all() or not (z[:3]>0).all():continue
                    table.append([case,j,len(set(src)),sum(a==0),*z])
                    if not file.exists():
                        for ctrl in [1,2]:jobs.append((j,ctrl,case,ix,w,s,a,v[ix],z))
                if not file.exists():
                    scratch=file.with_suffix('.partial')
                    save(scratch,header,list(ex.map(permute,jobs)))
                    scratch.replace(file)
                if (first-4)%200==0:print(case,first,len(table),round(time.monotonic()-start,1),flush=True)
    records=np.concatenate([np.loadtxt(f,skiprows=1,ndmin=2) for f in sorted(tmp.glob('draw192-'+token+'-*.tsv'))])
    assert len(records)==len(table)*2
    data=np.array(table)
    np.savez_compressed(tmp/'calibrated192.npz',data=data,records=records,target=target)
    rows=[]
    for case,label in enumerate(['PV']):
        a=data[data[:,0]==case]
        order=np.argsort(a[:,1]);a=a[order]
        i,=np.flatnonzero(a[:,1]==target)
        n=a[i,2:4]
        near=((a[:,2:4]>=.75*n)&(a[:,2:4]<=1.25*n)).all(1)
        rs=[]
        for ctrl in [1,2]:
            r=records[(records[:,0]==case)&(records[:,2]==ctrl)]
            r=r[np.argsort(r[:,1])]
            assert np.array_equal(a[:,1],r[:,1])
            rs.append((r[:,4:]+1)/(r[:,3:4]+1))
        z=np.stack(rs)
        for ctrl,w in zip(['non','safe','larger'],[*rs,z.max(0)]):
            for lab,sel in [('all',a[:,1]!=target),('near',near&(a[:,1]!=target))]:
                for k,metric in enumerate(header.split()[4:]):
                    ref=w[i,k]
                    vals=w[sel,k]
                    rows.append([label,ctrl,lab,metric,*map(int,n),ref,len(vals),sum(vals<=ref),*np.quantile(vals,[.025,.5,.975])])
    save(out/'calibrated192.tsv','class comparator condition metric mice cells tail backgrounds at_most q025 median q975',rows)
    save(out/'resampling192.tsv',header.replace(' id ',' '),[list(np.delete(r,1)) for r in records[records[:,1]==target]])
    save(out/'target192.tsv','gene fold backgrounds no_higher',[[g,a[i,x],len(a)-1,sum(a[:,x]<=a[i,x])-1] for x,g in enumerate(genes,4)])
    print('complete',len(table),int(records[:,3].sum()),round(time.monotonic()-start,1),flush=True)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
