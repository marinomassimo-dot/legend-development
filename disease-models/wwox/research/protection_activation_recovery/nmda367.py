"""Public tissue + mosaic subunits. From public data checkout with 180 inputs, CACHE OUT [mos.npz]."""
from subunit365 import load,grouping,get,np,sys,csv,Path,json,gzip,zlib,hashlib,dump
from transfer346 import bulk,sources
GENES='Wwox Grin1 Grin2a Grin2b Grin2c Grin2d Grin3a Trpm4 Kcnq5 Gpx1'.split()
CONTRAST=[(2,3),(2,1),(3,1),(4,1),(5,1),(6,1),(7,1),(8,9)]
def quotient(x):
    with np.errstate(divide='ignore',invalid='ignore'):
        for i,k in CONTRAST:
            yield GENES[i]+'/'+GENES[k],x[...,i]/x[...,k]
def tissue(out):
    panel=[g.upper()for g in GENES]+bulk.NEURON
    prev={(r['cohort'],r['scope'],r['gene']):r['ratio'] for r in csv.DictReader(Path(__file__).with_name('bulk180.tsv').open(),delimiter='\t') if r['rule']=='raw'}
    result=[]
    for study,scope,t,mat,w,sex in sources(panel):
        y=np.stack([t[g]for g in panel],axis=1).astype(float)
        y[:,y.min(0)<=0]=np.nan
        omit=[]
        for j in range(len(w)):
            b=w.copy()
            mask=(sex==sex[j])&(np.sign(w)==np.sign(w[j]))
            if mask.sum()==1:continue
            b[mask]*=mask.sum()/(mask.sum()-1)
            b[j]=0
            assert np.isclose(b.sum(),0)
            omit.append(b)
        log=np.stack([w]+omit)@np.log2(y)
        r=2**log
        h=[study,scope,sum(w<0),sum(w>0),len(omit)]
        for j,g in enumerate(GENES):
            if (study,scope,g.upper())in prev:
                assert np.isclose(r[0,j],float(prev[study,scope,g.upper()]),atol=1.e-6)
            for tag,v in [('raw',r[:,j]),('neuronal',2**(log[:,j]-log[:,-4:].mean(1)))]:
                result.append([*h,g,tag,v[0],min(v[1:]),max(v[1:])])
        for pair,v in quotient(r):
            result.append([*h,pair,'joint',v[0],min(v[1:]),max(v[1:])])
    dump(out/'tissue367.tsv','study scope ref mutant omissions marker rule estimate low high',result)
def add(d,cache,filename):
    idx=json.load(open(cache/'index.json'))
    fields={v['name']:v for v in json.load(open(cache/'dataset.json'))['metaFields']}
    def read(k):
        return np.frombuffer(gzip.decompress((cache/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
    def match(k,labels):
        names=[z[0]for z in fields[k]['valCounts']]
        return np.isin(read(k),[names.index(t)for t in labels])
    keep=match('gene_target',['Wwox','Non_target','Safe_target'])&match('region_level2',['Isocortex','HIP','TH'])
    assert np.array_equal(read('numRNAUMIs')[keep],d['depth'])
    for line in Path(__file__).with_name(filename).read_text().splitlines():
        h,f=line.split();p=cache/f;g=f[:-4]
        if not p.exists():get(cache,f,'exprMatrix.bin',idx[g])
        b=p.read_bytes()
        assert hashlib.sha256(b).hexdigest()==h
        v=zlib.decompress(b);pos=2+int.from_bytes(v[:2],'little')
        assert v[2:pos].decode()==g
        x=np.expm1(np.frombuffer(v,'<f4',offset=pos)[keep].astype(float))*d['depth']/10000
        assert np.max(np.abs(x-np.rint(x)))<.001
        if g in d['genes']:
            assert np.array_equal(np.rint(x),d['raw'][:,list(d['genes']).index(g)])
        else:
            d['genes']=list(d['genes'])+[g]
            d['raw']=np.column_stack([d['raw'],np.rint(x)])
    return d
def mosaic(cache,out,orig=None):
    d=add(load(cache,orig),cache,'nmda367.sha256')
    x=d['raw'][:,[d['genes'].index(g)for g in GENES]]
    y=x*1e6/d['depth'][:,None]
    table=[]
    for name,mask in [('hipE',d['hip']&d['exc']),('PV',d['ctx']&d['inh']&d['pv']),('ctxE',d['ctx']&d['exc']),('otherI',d['ctx']&d['inh']&~d['pv'])]:
        for bins in [5,3,10]:
            sets=grouping(d,mask,bins)
            lt=np.unique([d['litter'][t[0][0]]for t in sets])
            by=np.zeros((len(lt),3,len(GENES)))
            wt=0
            for z in sets:
                a=min(map(len,z));wt+=a
                assert len(np.unique(d['litter'][np.concatenate(z)]))==1
                by[list(lt).index(d['litter'][z[0][0]])]+=a*np.stack([y[i].mean(0)for i in z])
            val=np.concatenate([by.sum(0)[None],by.sum(0)[None]-by])
            ix=np.concatenate([z[0]for z in sets])
            h=[name,bins,len(sets),wt,len(ix),len(np.unique(d['animal'][ix])),len(lt)]
            for tag,control in zip(['N','S','avg'],[val[:,1],val[:,2],val[:,1:].mean(1)]):
                with np.errstate(divide='ignore',invalid='ignore'):
                    ratios=val[:,0]/control
                for j,g in enumerate(GENES):
                    v=ratios[:,j]
                    table.append([*h,tag,g,x[ix,j].sum(),sum(x[ix,j]>0),val[0,0,j]/wt,control[0,j]/wt,v[0],v[1:].min(),v[1:].max()])
                for pair,v in quotient(ratios):
                    table.append([*h,tag,pair,*([np.nan]*4),v[0],v[1:].min(),v[1:].max()])
    dump(out/'mosaic367.tsv','group bins strata weight tagged mice litters control marker total_tag_UMI detected tag_cpm ref_cpm ratio low high',table)
if __name__=='__main__':
    cache,out,*extra=map(Path,sys.argv[1:])
    tissue(out)
    mosaic(cache,out,*extra)
