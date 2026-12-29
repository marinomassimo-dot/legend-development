"""Public mouse Patch-seq aggregated comparison. Usage: python3 patch188.py CACHE OUT [CELL183_CACHE].
Read tables, no extraction of archived paths. Class associations only.
"""
import numpy as np
from pathlib import Path
import sys,hashlib,tarfile,io,csv
from xml.etree import ElementTree as ET
from zipfile import ZipFile
from collections import defaultdict, Counter
from iso181 import write_table
here=Path(__file__).parent
genes='Ckb Ckmt1 Kcnj11 Abcc8 Slc6a8 Wwox Sirt3 Mpc1 Mpc2 Slc16a7 Pdha1 Ldha Ldhb Oxct1 Bdh1 Atp1a3 Atp1a1 Kcnc1 Kcnc2 Kcnc3 Kcnn2 Kcnn3 Kcnq2 Kcnq3 Cacna1g Pvalb Sst Gad1 Gad2 Slc32a1 Syt1 Syt2 Syt7 Micu3 Mcu Grin1 Grin2d Grin2a Grin2b Cox6a2 Calb1 Calb2 Hpse Chrna2 Atp2b1 Atp2b2 Atp2b3 Atp2b4 Nptn'.split()

def readsheet(path,n=2):
    with ZipFile(path) as w:
        txt=[''.join(k.itertext()) for k in ET.fromstring(w.read('xl/sharedStrings.xml'))]
        rows=ET.fromstring(w.read(f'xl/worksheets/sheet{n}.xml')).findall('.//{*}row')
        header=None;data={}
        for row in rows:
            val={}
            for k in row:
                if k.find('{*}v') is None:continue
                s=k.findtext('{*}v')
                val[k.get('r').rstrip('0123456789')]=txt[int(s)].strip() if k.get('t')=='s' else float(s)
            if header is None:header=val;continue
            if 'B' not in val:continue
            label=val['B']
            if label.split()[0] in ('Pvalb','Sst'):
                assert label not in data
                data[label]={k:val.get(c,np.nan) for c,k in header.items() if c!='B'}
        return data

def matrix(path):
    with tarfile.open(path,'r:') as arch:
        with arch.extractfile(arch.next()) as f:
            names=next(csv.reader([next(f).decode()]))[1:]
            depth=np.zeros(len(names),np.int64)
            a={}
            for line in f:
                k,_,vals=line.partition(b',')
                g=k.decode().strip('"')
                if g.startswith('ERCC-'):continue
                counts=np.fromstring(vals,sep=',',dtype=np.int64)
                assert len(counts)==len(names) and np.min(counts)>=0
                depth+=counts
                if g in genes:
                    assert g not in a
                    a[g]=counts
    return names,depth,a
def meta(path):
    with tarfile.open(path,'r:') as arch:
        with arch.extractfile(arch.next()) as f:
            return {r['transcriptomics_sample_id']:r for r in csv.DictReader(io.TextIOWrapper(f))}
def check(cache):
    for line in (here/'patch188.sha256').read_text().splitlines():
        sha,k=line.split()
        h=hashlib.sha256()
        with (cache/k).open('rb') as f:
            for chunk in iter(lambda:f.read(2**20),b''):h.update(chunk)
        assert h.hexdigest()==sha,k
def aggregate(label,donor,depth,features):
    out={}
    for group in sorted(set(label)):
        if group.split(' ')[0] not in ('Pvalb','Sst'):continue
        ix=np.flatnonzero((label==group)&(depth>0))
        if not len(ix):continue
        sub=donor[ix]
        pc={k:v[ix]*1e6/depth[ix] for k,v in features.items()}
        for name in ['cells','donors','pooled']:
            stats={}
            for g,x in pc.items():
                if name=='cells':stats[g]=x.mean()
                if name=='donors':
                    stats[g]=np.mean([x[sub==m].mean() for m in sorted(set(sub))])
                if name=='pooled':stats[g]=np.average(x,weights=depth[ix])
            for which,u,v in [('ck','Ckb','Ckmt1'),('mpc','Mpc2','Mpc1'),('ldh','Ldhb','Ldha')]:
                if u in stats and v in stats:
                    stats[which]=np.log2(stats[u]/stats[v]) if min(stats[u],stats[v])>0 else np.nan
            data={g:np.log2(1+x) if g in genes else x for g,x in stats.items()}
            out[group,name]={'cells':len(ix),'mice':len(set(sub)),**data}
    return out

def run(cache,out,ref=None):
    check(cache)
    nm,dp,data=matrix(cache/'counts.tar')
    m=meta(cache/'metadata_june.tar')
    assert set(nm)==m.keys() and len(nm)==len(m)==4435
    assert set(genes)==set(data)
    patch=aggregate(np.array([m[s]['corresponding_AIT2.3.1_alias'].strip() for s in nm]),
                    np.array([m[s]['donor_id'] for s in nm]),dp,data)
    x=readsheet(cache/'v1.xlsx')
    tables={'patch':patch}
    if ref is not None:
        from cell183 import columns,match
        cols=columns(ref)
        record=np.load(ref/'exon184.npz')
        features={k:record[k] for k in genes if k in record}
        for area in ('VISp','ALM'):
            sel=np.concatenate([match(cols)[area,k] for k in ('Pvalb','Sst')])
            lab=np.array([cols[i]['cell_cluster'].strip() for i in sel])
            src=np.array([cols[i]['donor_id'] for i in sel])
            tables[area]=aggregate(lab,src,record['depth'][sel],{k:v[sel] for k,v in features.items()})
    rows=[]
    for k,t in tables.items():
        assert k!='patch' or all((name,'cells') in t for name in x)
        print(k,len(t)//3,len(x),sum((name,'cells') in t for name in x),flush=True)
        for (name,mode),r in t.items():
            if name in x:
                z=x[name]
                rows.append([k,mode,name,z['cell_type'],int(z['sample_size']),r['cells'],r['mice'],
                             *[round(g,8) if np.isfinite(g) else 'NA' for g in [z['AI'],z['HW'],*[r.get(g,np.nan) for g in genes+['ck','mpc','ldh']]]]])
    write_table(out/'patch188.tsv','arm mean label class n_e cells mice AI HW '+' '.join(genes)+' ck mpc ldh',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
