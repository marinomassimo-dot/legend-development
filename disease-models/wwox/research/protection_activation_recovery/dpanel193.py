"""Cortex reference, development and light exposure. No Wwox modification in either series.
Usage python3 dpanel193.py IG1_CACHE DEVELOPMENT_CACHE VISUAL_CACHE OUTPUT SCRATCH.
A transition call requires the same coordinates on both sides of the event.
"""
import csv,gzip,re,sys
from itertools import product
from pathlib import Path
from collections import defaultdict
import numpy as np
from visual182 import introns,load,write_table,digest,order,clock
from junction192 import coords
here=Path(__file__).parent
def read(n):
    with (here/n).open() as f:return list(csv.DictReader(f,delimiter='\t'))
def check(path,n):
    for line in (here/n).read_text().splitlines():
        h,f=line.split()
        assert digest(path/f)==h,f
def panel(root):
    paths=read('ig1_paths.tsv')
    ss={t for r in paths for k in ('in_ids','skip_ids') for t in r[k].split(',')}
    tx=defaultdict(list)
    with gzip.open(root/'gtf.gz','rt') as f:
        for l in f:
            if '\texon\t' not in l or 'transcript_id "' not in l:continue
            t=l.split('transcript_id "')[1].split('"')[0]
            if t not in ss:continue
            chrom,_,_,a,b,_,s,*more=l.split('\t',7)
            tx[t].append(('chr'+chrom,s,int(a),int(b)))
    def junctions(t):
        result=[];xx=sorted(tx[t])
        for (c,s,u,v),(_,_,a,b) in zip(xx,xx[1:]):
            result.append((c,s,v+1,a-1))
        if s=='-':result.reverse()
        return result
    events={}
    for entry in paths:
        name=entry['event']
        x,y,z,k=map(int,name.split('[')[0].split('-')[2:6])
        target=[y-x,z-y,k-z]
        ts=entry['in_ids'].split(',')
        opts=[]
        for t in ts:
            jj=junctions(t)
            q=set()
            for u,v in zip(jj,jj[1:]):
                c,s,a,b=u;d,e,m,n=v
                if [b-a+1,max(a,m)-min(b,n)-1,n-m+1]==target:q.add((u,v))
            opts.append(q)
        (u,v),=set.intersection(*opts)
        skip=(u[0],u[1],min(u[2],v[2]),max(u[3],v[3]))
        assert all(skip in junctions(t) for t in entry['skip_ids'].split(','))
        events[name]=(u,v,skip)
    extra={k:('chr2','-',*t) for k,t in introns.items() if k.startswith('Grin1')}
    extra.update({'Kv'+str(j):('chr7','+',*v) for j,v in enumerate(coords)})
    return paths,events,extra

ages='E14 E16 P0 P4 P7 P15 P30 P110 21M'.split()
def counts(path,wanted,visual):
    def one(pattern):return gzip.open(next(path.glob(pattern)),'rt')
    if visual:
        gp,meta,idx,_,_=load(path)
        labels=[(k,d,acc[1]) for (k,d,_),acc in zip(gp,meta)]
    else:
        with one('sra.sra*.gz') as f:
            ids={r['rail_id']:(r['experiment_title'][:-1],r['experiment_title'][-1],r['external_id']) for r in csv.DictReader(f,delimiter='\t')}
        with one('*ALL.ID.gz') as f:labels=[ids[l.strip()] for l in list(f)[1:]]
        assert sorted((a,b)for a,b,r in labels)==sorted(product(ages,['a','b']))
    ix={};match={}
    with one('*ALL.RR.gz') as f:
        next(f)
        for i,l in enumerate(f,1):
            c,x,y,_,s,*more=l.split('\t',6)
            key=(c,s,int(x),int(y))
            if key in wanted:
                assert key not in match
                ix[str(i)]=key
                match[key]=str(i)
    arr={k:np.zeros(len(labels),int)for k in wanted}
    with one('*ALL.MM.gz') as f:
        m=next(l for l in f if not l.startswith('%')).split()
        assert (i,len(labels))==(int(m[0]),int(m[1]))
        for n,l in enumerate(f,1):
            row,_,rest=l.partition('\t')
            if row in ix:
                j,r=map(int,rest.split())
                arr[ix[row]][j-1]+=r
        assert n==int(m[2])
    return labels,arr,match

def collect(cache,d,v,out,scratch):
    for path,index in [(cache,'ig1.sha256'),(d,'dev193.sha256'),(v,'visual182.sha256')]:check(path,index)
    paths,ev,ex=panel(cache)
    req=set(u for r in ev.values() for u in r)|set(ex.values())
    assert len(ev)==len(paths)
    tg={r['event']:r['gene'] for r in paths}
    names={tg[k]:k for k in ev if tg[k] in ('Nptn','Gabrg2')}
    summary=[];rr=[];long=[]
    for src,path in [('age',d),('light',v)]:
        lab,a,match=counts(path,req,src=='light')
        print(src,len(match),len(req),len(lab))
        b={k:a[s] for k,s in ex.items()}
        for k,r in ev.items():
            for e,h in zip('LRS',r):
                rr.append([src,tg[k],k,e,*h,match.get(h,'NA'),int(a[h].sum())])
        for k,s in ex.items():
            rr.append([src,'Kcnc1' if k.startswith('Kv') else 'Grin1',k,'direct',*s,match.get(s,'NA'),int(a[s].sum())])
        raw=np.array([[a[h] for h in ev[k]] for k in ev])
        np.savez_compressed(scratch/('junctions193_'+src+'.npz'),labels=np.array(lab),junctions=raw,events=list(ev))
        for j,(g,t,r) in enumerate(lab):
            for k,vv in names.items():
                long.append([src,g,t,r,k,*[a[h][j] for h in ev[vv]]])
            long.append([src,g,t,r,'Kcnc1',b['Kv1'][j],b['Kv2'][j],b['Kv0'][j]])
            for k in ('N1','C1'):
                h='Grin1_'+k+'_'
                def count(code):
                    return sum(x[j] for m,x in b.items() if m.startswith(h+code))
                long.append([src,g,t,r,k,count('left'),count('right'),count('skip')])
    write_table(out/'mapping193.tsv','series gene event edge chr strand start end row reads',rr)
    write_table(out/'raw193.tsv','series class_or_age condition_or_rep accession event L R S',long)
if __name__=='__main__':collect(*map(Path,sys.argv[1:]))
