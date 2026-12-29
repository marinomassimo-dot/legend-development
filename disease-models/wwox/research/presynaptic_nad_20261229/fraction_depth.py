"""Abundance conditional coverage. Does a table omission carry more information than expected?
Reuses the original PXD054879 search results. Run with a local cache containing SDRF, .d64 and central.bin.
"""
from pathlib import Path
from collections import defaultdict, Counter
import math, statistics as st, sys, json, gzip
from fraction_data import stream
from fraction_tables import emit,labels,panel,book
from itertools import combinations

def process(root,kind):
    path=root/(kind+'_filtered.json.gz')
    if path.exists():return json.load(gzip.open(path,'rt'))
    if kind=='tissue':
        runs=list(book(root,'PRIDE-SDRF.zip'))[0][2]
        meta={v['K'].removesuffix('_new'):v['A'] for i,v in runs.items() if i>=2}
        assert len(meta)==len(set(meta.values()))==49
    else:meta=labels(root)
    scores=defaultdict(dict)
    seen=set()
    for i,line in enumerate(stream(root,kind)):
        if not i:
            n=line.decode().strip().split('\t')
            assert [n[j] for j in [1,5,12,14,17,19,21,22,25,26]]==['Run','Genes','Genes.MaxLFQ.Unique','Stripped.Sequence','Q.Value','Global.Q.Value','PG.Q.Value','Global.PG.Q.Value','Proteotypic','Precursor.Quantity']
            continue
        r=line.split(b'\t',27)
        tag=meta[r[1].decode().removesuffix('_new')]
        seen.add(tag)
        if r[25]!=b'1' or float(r[26])<=0:continue
        g=r[5].decode().upper()
        if not g or ';' in g:continue
        if not all(float(r[j])<=0.01 for j in (17,19,21,22)):continue
        seq=r[14].decode()
        z=scores[tag].setdefault(g,[set(),set()])
        z[0].add(seq)
        if r[12] and float(r[12])>0:z[1].add(float(r[12]))
    assert len(seen)==len(meta)
    converted={}
    for tag,d in scores.items():
        median=st.median(math.log2(st.median(ys)) for _,ys in d.values() if ys)
        converted[tag]={g:[sorted(s),math.log2(st.median(ys))-median if ys else None] for g,(s,ys) in d.items()}
    with gzip.open(path,'wt')as f:json.dump(converted,f)
    return converted

def aggregate(samples):
    allg=set().union(*(s.keys() for s in samples))
    out={}
    for g in allg:
        sub=[d[g] for d in samples if g in d]
        val=[x for _,x in sub if x is not None]
        out[g]=(len(set().union(*(s for s,_ in sub))),len(sub),sum(len(s)>=2 for s,_ in sub),len(val),round(st.median(val),5) if val else None)
    return out

def report(root):
    syn=process(root,'synaptosomes')
    data=[]
    for a,b in [('overall',list(syn))]+[(r,[k for k in syn if k.startswith(r+'_')]) for r in ['CA1','CA3','DG','SO','SP','SR','SLM']]:
        for gate in ('P2','P3'):
            group=[syn[l] for l in b if '_'+gate+'_' in l]
            for minimum in [1,2]:
                for gs in [('WWOX','NAMPT','SARM1'),('WWOX','NAMPT','SARM1','DLG4','GFAP'),('WWOX','NMNAT2'),('NAMPT','SARM1'),('NAMPT','SARM1','GFAP')]:
                    data.append([a,gate,minimum,','.join(gs),len(group),sum(all(g in d and len(d[g][0])>=minimum for g in gs) for d in group)])
    emit('copresence','area gate peptides_min genes available all_supported',data)
    contrasts=[]
    for g in panel:
        for r in ['CA1','CA3','DG','SO','SP','SR','SLM','overall']:
            vals=[]
            for l,x in syn.items():
                if '_P2_' not in l or (r!='overall' and not l.startswith(r+'_')):continue
                y=syn[l.replace('_P2_','_P3_')]
                if g in x and g in y and None not in [x[g][1],y[g][1]]:vals.append(y[g][1]-x[g][1])
            if vals:contrasts.append([g,r,len(vals),round(st.median(vals),4),sum(v>0 for v in vals)])
    emit('gate_check','symbol area pairs_positive_both median_log2diff positive_shift',contrasts)
    if len(sys.argv)>2 and sys.argv[2]=='gate':return
    tissue=process(root,'tissue')
    outputs=[]
    for tag,regions in [('subregions',['CA1','CA3','DG']),('layers',['SO','SP','SR','SLM']),('all',['CA1','CA3','DG','SO','SP','SR','SLM'])]:
        t=[x for k,x in tissue.items() if k.split('_')[0] in regions]
        s=[x for k,x in syn.items() if k.split('_')[0] in regions and '_P3_' in k]
        ts=aggregate(t)
        ss=aggregate(s)
        for g in panel:
            if g not in ts or ts[g][4] is None:continue
            u,nu,du,v,y=ts[g]
            for tol in (0.5,1,2):
                for cond in ('signal','signal_plus_peptides','signal_plus_peptides_and_support'):
                    peers=[k for k,(p,m,_,n,z) in ts.items() if k not in panel and z is not None and abs(z-y)<=tol and (cond=='signal' or p==u) and (not cond.endswith('_support') or abs(m-nu)<=max(1,round(len(t)/10)))]
                    detected=[ss.get(k,(0,0,0,0,None)) for k in peers]
                    outputs.append([tag,len(t),len(s),g,*ts[g],*ss.get(g,(0,0,0,0,None)),tol,cond,len(peers),sum(x[1]>0 for x in detected),sum(x[2]>0 for x in detected),sum(x[2]*2>=len(s) for x in detected)])
    emit('matched_support','scope tissueRuns synRuns symbol tissueSeq tissueHit tissueHit2 tissueQuant tissueIntensity synSeq synHit synHit2 synQuant synIntensity tol criteria peers anySyn anySyn2 halfSyn2',outputs)
if __name__=='__main__':report(Path(sys.argv[1]))
