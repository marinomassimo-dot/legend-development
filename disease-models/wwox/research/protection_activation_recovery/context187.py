"""Descriptive within-gene RNA ratios in a fixed convenience panel. No guide details.
Run python3 context187.py CACHE OUT SCRATCH. Public whole-brain study, isocortex only.
"""
from stand187 import *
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
    for l in (HERE/'available187.sha256').read_text().splitlines():
        sha,name=l.split()
        blob=(cache/name).read_bytes()
        assert hashlib.sha256(blob).hexdigest()==sha
        b=zlib.decompress(blob)
        pos=2+int.from_bytes(b[:2],'little')
        assert b[2:pos].decode()==name[:-4]
        yield name[:-4],np.frombuffer(b,dtype='<f4',offset=pos)[keep].astype(float)


def run(cache,out,tmp):
    start=time.monotonic()
    names,tag,d,meta,gu,cat,v,lit=study(cache)
    table=[]
    for g,val in features(cache,tag,cat):
        raw=np.expm1(val)*d/10000
        assert np.min(raw)>=0 and np.abs(raw-np.rint(raw)).max()<0.001
        raw=np.rint(raw)
        t=names.index(g)
        use=np.flatnonzero((tag==t)|(tag<4))
        for c,mask in enumerate([cat,~cat]):
            p=population(t,use,tag,d,meta,mask,5)
            q=subset(p,np.ones(len(p[0]),bool))
            if q is None or len(set(q[-1]))<12:continue
            ix,w,s,a,src=q
            yy=np.c_[raw[ix]*1e6/d[ix],raw[ix]>0,np.minimum(2,raw[ix])*1e6/d[ix]]
            y=np.stack([w*(a==j) for j in range(3)])@yy
            den=(y[1]+y[2])/2
            if (den<=0).any():continue
            table.append([c,int(g=='Wwox'),len(set(src)),sum(a==0),*den,*(y[0]/den)])
    rows=[]
    table=np.array(table)
    for c,subtype in enumerate(['PV','SST']):
        cohort=table[table[:,0]==c]
        ref,=cohort[cohort[:,1]==1]
        z=cohort[cohort[:,1]==0]
        for band in [0,2,4]:
            ok=np.ones(len(z),bool) if not band else (z[:,4]>=ref[4]/band)&(z[:,4]<=ref[4]*band)
            for i,typ in enumerate(['cpm','detection','two_umi_cap']):
                vals=z[ok,7+i]
                rows.append([subtype,typ,band,ref[4+i],ref[7+i],len(vals),sum(vals<=ref[7+i]),sum(vals>=1),*np.quantile(vals,[.1,.5,.9])])
    save(out/'context187.tsv','class metric abundance_factor control wwox comparators le_wwox ge_one q10 median q90',rows)
    print(len(table),round(time.monotonic()-start,1))
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
