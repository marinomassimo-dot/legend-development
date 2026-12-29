"""Shared-mouse comparisons on the public perturbation screen, limited to cortical PV and SST.
No human records or guide construction. Usage: python3 match185.py CACHE OUT SCRATCH.
"""
from pathlib import Path
import numpy as np
from statecell import save,HERE
from within import match
import csv,gzip,hashlib,json,sys,time,zlib

MARKERS='Wwox Ckb Ckmt1 Kcnj11 Abcc8 Mpc1 Mpc2 Sirt3 Slc6a8 Slc38a1 Slc38a2 Ldha Ldhb Oxct1 Bdh1 Srr Gls Grin1 Grin2a Grin2b Grin2d Syt1 Kcnc1 Kcnc2 Gad1 Slc32a1'.split()
RESULTS=MARKERS+['kinase','channel_high','channel_low','both_subunits','MPC_relative','LDH_relative','GABA_relative']
def read(p):
    for record in ('statecell','pool184','guidemeta'):
        for line in (HERE/(record+'.sha256')).read_text().splitlines():
            sha,name=line.split()
            assert hashlib.sha256((p/name).read_bytes()).hexdigest()==sha
    fields={v['name']:v for v in json.loads((p/'dataset.json').read_text())['metaFields']}
    def field(name):
        return np.frombuffer(gzip.decompress((p/(name+'.gz')).read_bytes()),fields[name]['arrType'].lower())
    names=lambda k:[s for s,n in fields[k]['valCounts']]
    targets=names('gene_target')
    assert targets[:4]==['Unassigned','Multiple','Non_target','Safe_target']
    sub=names('predicted_subclass')
    pv=sub.index('052 Pvalb Gaba')
    sst,=[i for i,l in enumerate(sub) if l.startswith('053 ')]
    keep=((field('region_level2')==names('region_level2').index('Isocortex')) &
          (field('neuron_type')==names('neuron_type').index('GABA')) &
          np.isin(field('predicted_subclass'),[pv,sst]) & (field('num_guides')==1))
    depth=field('numRNAUMIs')[keep].astype(float)
    tag=field('gene_target')[keep].astype(int)
    meta=np.column_stack([field(g)[keep] for g in ('source','batch','predicted_group','predicted_subclass')])
    cat=meta[:,3]==pv
    gu=field('guideUMIs')[keep]
    a=[]
    for g in MARKERS:
        b=zlib.decompress((p/(g+'.bin')).read_bytes())
        pos=2+int.from_bytes(b[:2],'little')
        assert b[2:pos].decode()==g
        raw=np.expm1(np.frombuffer(b,dtype='<f4',offset=pos)[keep].astype(float))*depth/10000
        assert np.min(raw)>=0 and np.abs(raw-np.rint(raw)).max()<0.001
        a.append(np.rint(raw))
    v=np.column_stack(a)*1e6/depth[:,None]
    return targets,tag,depth,meta,gu,cat,v

def contrasts(f):
    g=lambda name:f[...,MARKERS.index(name)]
    a,b=g('Kcnj11'),g('Abcc8')
    with np.errstate(divide='ignore',invalid='ignore'):
        extra=[g('Ckb')/g('Ckmt1'),np.maximum(a,b),np.minimum(a,b),np.sqrt(a*b),
               g('Mpc2')/g('Mpc1'),g('Ldha')/g('Ldhb'),g('Slc32a1')/g('Gad1')]
        return np.concatenate([f,np.stack(extra,axis=-1)],axis=-1)

def design(target,tag,d,meta,cat,bins):
    eligible=(tag==target)|(tag<4)
    arms=np.where(tag==target,0,tag-1)
    groups=[]
    for m in (cat,~cat):
        ix,w,s=match(eligible&m,bins,arms,d,meta)
        groups.append((ix,w,s))
    common=np.intersect1d(*[meta[ix,0] for ix,_,_ in groups])
    if len(common)<3:return None
    outputs=[]
    for ix,w,s in groups:
        use=np.isin(meta[ix,0],common)
        ix,w,s=ix[use],w[use],s[use]
        a=arms[ix];source=meta[ix,0]
        id=3*np.searchsorted(common,source)+a
        w=w/np.bincount(id,weights=w)[id]/len(common)
        assert np.allclose(np.bincount(a,weights=w),1)
        outputs.append((ix,w,s,a,source))
    return common,outputs

def one(v,items):
    m=[]
    for ix,w,_,a,_ in items:
        y=np.stack([w*(a==j) for j in range(3)])@v[ix]
        with np.errstate(divide='ignore',invalid='ignore'):
            m.append(y[0]/np.mean(y[1:],axis=0))
    with np.errstate(divide='ignore',invalid='ignore'):
        return np.stack([*m,m[0]/m[1]])
def check(est,mode):
    with (HERE/'paired184.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            if r['gene'] in MARKERS and r['setting']==mode and r['contrast'] in ('PV','SST','interaction') and r['ratio']!='NA':
                y=est[['PV','SST','interaction'].index(r['contrast']),MARKERS.index(r['gene'])]
                assert abs(float(r['ratio'])-y)<5.1e-7,(mode,r['gene'],r['contrast'],y,r['ratio'])
def run(cache,out,tmp):
    start=time.monotonic()
    names,tag,d,metadata,gu,cat,v=read(cache)
    target=names.index('Wwox')
    print(len(names),len(tag),np.bincount(tag)[:5],flush=True)
    order=np.argsort(tag,kind='stable')
    offset=np.searchsorted(tag[order],np.arange(len(names)+1))
    ctrl=order[:offset[4]]
    rows=[];joint=[]
    for mode,bins,meta in [('main',5,metadata),('low',3,metadata),('high',10,metadata),('guide',5,np.c_[metadata,gu>10])]:
        background=[];labels=[]
        for j in range(4,len(names)):
            use=np.r_[order[offset[j]:offset[j+1]],ctrl]
            data=design(j,tag[use],d[use],meta[use],cat[use],bins)
            if data is None:continue
            mice,groups=data
            z=one(v[use],groups)
            if j==target:check(z,mode)
            background.append(contrasts(z))
            labels.append([j,len(mice),*[int((a==0).sum()) for ix,w,s,a,k in groups]])
        values=np.stack(background)
        labels=np.array(labels)
        np.savez_compressed(tmp/('study185-'+mode+'.npz'),v=values,ids=labels)
        x,=np.flatnonzero(labels[:,0]==target)
        n=labels[x,1:]
        near=np.all((labels[:,1:]>=0.75*n)&(labels[:,1:]<=1.25*n),axis=1)
        for mask,condition in [(labels[:,0]!=target,'all'),((labels[:,0]!=target)&near,'matched')]:
            for i,typ in enumerate(['PV','SST','interaction']):
                for j,g in enumerate(RESULTS):
                    t=values[x,i,j]
                    w=values[mask,i,j]
                    w=w[(w>0)&np.isfinite(w)]
                    rows.append([mode,condition,typ,g,*n,t,len(w),sum(w<=t),sum(w>=t),*np.quantile(w,[.025,.5,.975])])
            z=values[:,2]
            k=z[:,RESULTS.index('kinase')]
            h=z[:,RESULTS.index('channel_high')]
            l=z[:,RESULTS.index('channel_low')]
            ok=mask&(k>0)&(l>0)&np.isfinite(k+h+l)
            # Direction and conjunction were selected after looking at Wwox.
            joint.append([mode,condition,sum(ok),k[x],h[x],sum(ok&(k>=k[x])),sum(ok&(h<=h[x])),
                          sum(ok&(k>=k[x])&(h<=h[x])),sum(ok&(np.abs(np.log2(np.maximum(k,1e-12)))>=abs(np.log2(k[x])))&((h<=h[x])|(l>=1/h[x])))])
        print(mode,len(labels),n,round(time.monotonic()-start,2),flush=True)
    save(out/'background185.tsv','setting group class metric mice pv sst value background le ge low median high',rows)
    save(out/'joint185.tsv','setting group eligible kinase channel_max kinase_ge both_channels_le joint joint_either_direction',joint)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
