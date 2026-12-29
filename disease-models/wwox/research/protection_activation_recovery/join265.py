"""Public M1 room and follow-up patch-seq summary only. Run python3 join265.py CACHE OUT.
Same DANDI manifests and negative-sweep QC as 262. Study source and conditions in recruitment265.md.
"""
import csv, gzip, hashlib, json, sys
from pathlib import Path
import numpy as np
from traces262 import saved,rev
from match262 import labelled,qc,resistance,item
from interaction249 import dump
glist='Kcnq5 Kcnq2 Kcnq3 Kcna1 Hcn1 Hcn2 Kcnj11 Abcc8 Gpx1 Gsr Gclc Gclm Gss'.split()
labels={'rheo':'Rheobase (pA)','threshold':'AP threshold (mV)','late':'Latency @ +20pA current (ms)','latency':'Latency (ms)','r':'Input resistance (MOhm)','v':'Resting membrane potential (mV)','sag':'Sag ratio','maximum':'Max number of APs'}
def matrix(q,tag,files,which):
    prefe='m1_patchseq_'+('phys_temp_'if tag=='warm' else '')
    def path(name):
        name=prefe+name
        p=q/name
        data=saved(p,'https://raw.githubusercontent.com/berenslab/mini-atlas/'+rev+'/data/'+name)
        files[name]=hashlib.sha256(data).hexdigest()
        return p
    meta={r['Cell']:r for r in csv.DictReader(path('meta_data.csv').open(),delimiter='\t')}
    phys={r['cell id']:r for r in csv.DictReader(path('ephys_features.csv').open())}
    total=0;data=0
    for kind in (['exon','intron'] if which=='sum' else [which]):
        z=path(kind+'_counts.csv.gz')
        with gzip.open(z,'rt')as f:
            names=f.readline().strip().split(',')[1:]
            assert set(meta)==set(names)and len(meta)==len(names)
            order=np.array([names.index(n)for n in meta])
            t=np.zeros(len(names),dtype=np.int64);vals={}
            for line in f:
                k,row=line.strip().split(',',1)
                v=np.fromstring(row,sep=',',dtype=np.int64)
                assert len(v)==len(t)
                t+=v
                if k in glist:vals[k]=v
        total=total+t[order]
        data=data+np.array([vals[k][order]for k in glist])
    gs=np.log1p(1e6*data/np.maximum(total[None,:],1))
    out={}
    for i,(name,obs)in enumerate(meta.items()):
        if name not in phys or total[i]<=0 or obs['Exclusion reasons']:continue
        row=dict(zip(glist,gs[:,i]))
        row['panel']=np.mean([row[g]for g in glist[-5:]])
        for k,v in labels.items():row[k]=float(phys[name][v]or'NaN')
        for k,v in zip(('age','quality','genes','reads'),('Mouse age','RNA type confidence','Number of genes detected','Exon reads')):
            row[k]=float(obs[v]or'NaN')
        row['kind']=obs['RNA type'];row['mouse']=obs['Mouse'];row['layer']=obs['Inferred layer']
        row['group']=obs['RNA family'];row['prep']=tag;row['lib']=int(total[i])
        out[name]=row
    return out
def read(q,which='exon'):
    labs=list(labelled(q))
    files={};ls=[]
    for tag in ('room','warm'):
        code='8'if tag=='room'else'35'
        names={}
        for p in sorted(q.glob('data'+code+'*.json')):
            payload=json.loads(p.read_bytes())
            for x in payload['results']:names[x['asset_id']]=x['path'].split('cell-')[-1].split('_icephys')[0].replace('-','_')
        m=matrix(q,tag,files,which)
        for (pr,f,l),mouse,uid,n,md,rec in labs:
            if pr!=tag or names[uid] not in m:continue
            r=m[names[uid]]
            assert (r['group'],r['layer'],r['mouse'])==(f,l,mouse)
            dd=rec.get('trace')
            r['good']=qc(dd)=='accepted'
            if r['good']:
                r['rawR']=resistance(dd)
                r['rawSag']=dd['200']['ss']-dd['200']['peak'][0]
                r['rawPre']=np.mean([dd[str(i)]['pre'] for i in [20,40,60]])
            r['asset']=uid
            ls.append(r)
    return ls,files

def combined(q,cache,which):
    p=cache/('cells265_'+which+'.json')
    if not p.exists():
        r,f=read(q,which);p.write_text(json.dumps((r,f)))
    return json.loads(p.read_text())
if __name__=='__main__':
    q,out=map(Path,sys.argv[1:]);files={}
    for which in ('exon','sum'):
        r,f=combined(q,q,which);files.update(f)
        print(which,len(r))
    (out/'join265.sha256').write_text(''.join(f'{v}  {k}\n'for k,v in sorted(files.items())))
