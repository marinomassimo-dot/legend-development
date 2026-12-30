"""Public mouse cortex. Read summaries from readsteps277.py. Emit group statistics only.
python3 access277.py CACHE OUTPUT. NumPy, h5py, pinned public files of 262/265.
"""
import numpy as np
from pathlib import Path
import sys,json,hashlib
from collections import Counter,defaultdict
from join265 import read
from traces262 import inputs,digest
from interaction249 import dump
from itertools import product
def get(r,q,level='base'):
    path=q/'post'/(r['asset']+'.json')
    src=json.loads(path.read_text())
    points={}
    for s in src['records']:
        if s['amp'] in points:points[s['amp']]['dup']=True
        else:points[s['amp']]={**s,'dup':False}
    v=sorted(i for i,s in points.items()if i>0 and s[level][0]>0)
    if not v:return []
    first=v[0]
    req=list(range(20,first+1,20))
    if first%20 or any(i not in points for i in req) or any(points[i]['i']+1!=points[i+20]['i']for i in req[:-1]):return []
    def ok(t):
        return not t['dup'] and t['pre_max']<-20 and -105<t['v']<-38 and abs(t['drift'])<5
    clean=r['good'] and all(ok(points[i])for i in req)
    out=[]
    for gap in (0,20,100):
        i=first+gap
        if i not in points:continue
        row=points[i];z={**r,**row,'first':first,'gap':gap,'bracket':first-20-.01<=r['rheo']<=first+.01}
        z['n'],z['lat'],z['last'],z['n1'],z['n6']=row[level]
        z['clean']=clean and ok(row) and row['i']==points[first]['i']+gap//20
        for key in ('early','middle','late','end','integral','edge'):
            z['d'+key]=row[key]-row['v']
        z['stable']=z['clean'] and abs(z['drift'])<1 and z['noise']<2 and z['bracket']
        z['quiet']=z['stable'] and z['post_max']<-20 and z['post']==0
        # Negative step at -20 pA and the preceding positive step are different controls.
        z['neg']=float('nan')
        if -20 in points and ok(points[-20]):
            z['neg']=z['dlate']-(points[-20]['late']-points[-20]['v'])
        z['smaller']=float('nan')
        if i-20 in points and ok(points[i-20]) and points[i-20][level][0]==0:
            z['smaller']=z['dlate']-(points[i-20]['late']-points[i-20]['v'])
        out.append(z)
    return out
def common(z):
    return z['n']>0 and z['clean']
def med(r,k):
    return np.median([s[k] for s in r if np.isfinite(s[k])]) if any(np.isfinite(s[k])for s in r)else float('nan')
def mice(z):
    return len(set(r['mouse'] for r in z))
def nwb(q):
    sha=[];aud=defaultdict(Counter)
    for code,g,l,m,uid,n,_ in inputs(q):
        s=json.loads((q/'post'/(uid+'.json')).read_text())
        sha.append([uid,s['digest']]);a=aud[code,g];a['files']+=1
        a['sweeps']+=s['sweeps'];a['start']+=s['valid_start'];a['eligible']+=len(s['records'])
    assert len(sha)==len(set(a for a,b in sha))==855
    title=digest(json.dumps(sorted(sha)).encode())
    return [(code,g,*[a[k]for k in ('files','sweeps','start','eligible')],title) for (code,g),a in sorted(aud.items())]
def grouping(t):
    return [(prep,fam,gap,[r for r in t if r['prep']==prep and r['group']==fam and r['gap']==gap])for prep,fam,gap in product(('room','warm'),('Pvalb','IT','Sst'),(0,20,100))]
def main(q,out):
    info=nwb(q);dump(out/'timing277.tsv','prep group files sweeps finite_start eligible all_asset_digest',info)
    meta,hashes=read(q,'exon')
    manifest={n:h for h,n in (s.split()for s in Path(__file__).with_name('join265.sha256').read_text().splitlines())}
    assert all(manifest[k]==v for k,v in hashes.items())
    qc=[];group=[]
    for le in ('base','low','high'):
        records=[z for r in meta for z in get(r,q,le)]
        for prep,fam,gap,v in grouping(records):
            basic=[r for r in v if common(r)]
            qc.append([le,prep,fam,gap,len(v),len(basic),mice(basic),sum(bool(r['bracket'])for r in basic),sum(r['post']>0 for r in basic),sum(r['post_max']>=-20 for r in basic)])
            for check in ('clean','stable','quiet'):
                vv=[s for s in basic if s[check]]
                for layer in ('all','2/3','5'):
                    bb=[r for r in vv if layer=='all'or r['layer']==layer]
                    if not bb:continue
                    group.append([le,prep,fam,gap,layer,check,len(bb),mice(bb),*[med(bb,k)for k in ['n','amp','last','v','rawR','drift','dearly','dmiddle','dlate','dend','neg','smaller']],sum(t['dlate']<0 for t in bb),sum(np.isfinite(t['smaller'])for t in bb)])
    dump(out/'audit277.tsv','detector prep group above first_available clean_spiking mice bracketed post_spikes post_peak',qc)
    dump(out/'offset277.tsv','detector prep group above layer qc n mice spike_count current last_gap V R drift early middle late end neg_control previous_nonspike below_base n_previous',group)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
