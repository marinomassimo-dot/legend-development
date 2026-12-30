"""Empirical ion controls near glutathione. Pooled selection with no assay labels.
One apex per mass neighborhood, no metabolite IDs inferred.
"""
from tools_vt import *
import numpy as np
from traces import mapping,locate,ET,base64,zlib,re,H,exact
from substrate import panel
def scans(f,mode):
    for _,s in ET.iterparse(f):
        if not s.tag.endswith('}scan'):continue
        assert s.get('polarity')=={'pos':'+','neg':'-'}[mode]
        if s.get('msLevel')!='1':s.clear();continue
        time=float(re.fullmatch(r'PT(\d+(?:\.\d+)?)S',s.get('retentionTime'))[1])
        u=s.find('{*}peaks')
        if u is None or not u.text:s.clear();continue
        if not 360<=time<=1035:s.clear();continue
        data=base64.b64decode(u.text)
        if u.get('compressionType')=='zlib':data=zlib.decompress(data)
        else:assert u.get('compressionType','none')=='none'
        dtype='>' if u.get('byteOrder','network') in ['network','big'] else '<'
        m,y=np.frombuffer(data,dtype=dtype+'f'+str(int(u.get('precision'))//8)).reshape(-1,2).astype(float).T
        assert np.all(np.diff(m)>=0) and len(m)==int(s.get('peaksCount'))
        yield time,m,y
        s.clear()

def discover(files,mode):
    a=[]
    for k,f in files.items():
        if not k.startswith('Pool'):continue
        for t,m,y in scans(f,mode):
            if t<400 or t>1000:continue
            ix=np.argsort(y,kind='stable')[-60:]
            a.extend((m[i],t,y[i]) for i in ix if y[i]>0 and m[i]>70)
    m,t,y=np.array(a).T
    # Nominal 8 ppm bins. Discard low occurrence, merge near-duplicates greedily.
    s=np.rint(np.log(m)/8e-6).astype(int)
    ix=np.argsort(s,kind='stable')
    m,t,y,s=[v[ix] for v in [m,t,y,s]]
    order=[]
    for z in np.split(np.arange(len(m)),np.where(np.diff(s)!=0)[0]+1):
        if len(z)<20:continue
        j=z[np.argsort(-y[z],kind='stable')[:24]]
        center=np.median(t[j])
        if np.sum(abs(t[j]-center)<8)<12:continue
        order.append((np.median(y[j]),np.median(m[j]),center))
    selected=[]
    for _,mz,t in sorted(order,reverse=True):
        if all(abs(mz-v[0])>mz*15e-6 for v in selected):
            selected.append((mz,t))
        if len(selected)>=1500:break
    return selected

def run(d,alt,cache):
    cache.mkdir(exist_ok=True)
    records=load('../vesicle_reacidification/mz_inputs.tsv','mode assay')
    for mode in ['neg','pos']:
        files={k:locate(d,alt,f) for k,(f,l) in mapping(d,mode).items()}
        meta=cache/(mode+'.txt')
        if not meta.exists():
            for n,p in files.items():
                if n.startswith('Pool'):assert sha(p)==records[mode,n]['sha256']
            selected=discover(files,mode)
            np.savetxt(meta,selected)
        selected=np.loadtxt(meta)
        tags=['pool'+str(i) for i in range(len(selected))]
        controls=[];q={}
        for rec in tsv('substrate_peak_qc.tsv'):
            if rec['mode']!=mode or rec['pass']!='1' or rec['peak']!='1':continue
            tag=rec['ion'];tags.append(tag)
            controls.append((float(rec['target_mz']),float(rec['rt'])))
            q[tag]=exact(panel[tag])+(H if mode=='pos' else -H)
        mz,center=np.vstack((selected,controls)).T
        for tag,w in q.items():mz[tags.index(tag)]=w
        sig=__import__('hashlib').sha256(np.stack((mz,center)).tobytes()).hexdigest()
        print(mode,len(selected),sig,flush=True)
        for i,(name,f) in enumerate(files.items()):
            out=cache/(mode+'_'+name+'.npz')
            if not out.exists():
                assert sha(f)==records[mode,name]['sha256']
                times=[];vals=[]
                for t,m,y in scans(f,mode):
                    ix=np.flatnonzero(abs(center-t)<16)
                    v=np.zeros(len(mz))
                    a,b=np.searchsorted(m,np.array([mz[ix]*(1+r*1.e-6) for r in (-5,5)]))
                    c=np.r_[0,np.cumsum(y)]
                    v[ix]=c[b]-c[a]
                    times.append(t);vals.append(v)
                vals=np.array(vals);times=np.array(times)
                assert np.all(np.diff(times)>0)
                # Same integration windows as the targeted analysis, linearly cut at both ends.
                a=times[:-1,None];b=times[1:,None]
                start=np.clip((center-10-a)/(b-a),0,1)
                stop=np.clip((center+10-a)/(b-a),0,1)
                v=(vals[:-1]+.5*(stop+start)*(vals[1:]-vals[:-1]))*(b-a)*(stop-start)
                area=v.sum(axis=0)
                n=((vals>0)&(abs(times[:,None]-center)<10)).sum(axis=0)
                tmp=out.with_suffix('.partial.npz')
                np.savez_compressed(tmp,area=area,n=n,sig=sig,sha=records[mode,name]['sha256'])
                tmp.replace(out)
            with np.load(out)as p:assert p['sig']==sig and p['sha']==records[mode,name]['sha256']
            if i%10==0:print(mode,i,flush=True)
        np.savez(cache/(mode+'.npz'),tags=tags,mz=mz,center=center)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
