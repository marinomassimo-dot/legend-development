"""Public mouse only. Run block294.py CACHE OUT REGION BLOCK CYCLE. BLOCK=one or both.
Reproduce cached inputs with reads292.py and the GEO, ENA and cDNA inputs in the notes.
"""
import csv,hashlib,sys
from pathlib import Path
import numpy as np
from interaction249 import dump
from reads292 import panel,runs
from variant178 import labels
def data(cache,out,reg,other):
    stamp=hashlib.sha256(repr(sorted(panel(cache)[0].items())).encode()).hexdigest()
    items=list(runs(cache,reg,other))
    files=[cache/('edge292_'+q['run_accession']+'.tsv')for n,q in items]
    assert all(f.is_file() for f in files),'Incomplete experiment block'
    if reg=='CTX':
        ref=out/('ig1_second.tsv' if other else 'ig1_reads.tsv')
        old={r['run']:r for r in csv.DictReader(ref.open(),delimiter='\t')}
    rows=[]
    for (name,q),f in zip(items,files):
        lines=f.read_text().splitlines();assert lines[0]==stamp and len(lines)==3
        r,=list(csv.DictReader(lines[1:],delimiter='\t'))
        assert r['experiment']==q['experiment_accession']and r['run']==q['run_accession']
        assert r['sample']==name and int(r['read1_n'])==6000000
        if reg=='CTX':
            for k,v in old[r['run']].items():assert r['sample'if k=='group'else k]==v
        rows.append(r)
    assert len(set(r['experiment']for r in rows))==len(rows)
    return rows
def stats(names,a,b):
    # A and B are counts of *tags*, which may represent overlapping portions of the same read.
    mut,male,w,q=labels(names)
    total=a+b
    metadata=[]
    for mask in (~mut,mut):
        metadata.extend([sum(mask),sum((a>0)&mask),sum((b>0)&mask),sum((total>0)&mask),sum(a[mask]),sum(b[mask]),min(total[mask]),np.median(total[mask])])
    if not np.all(total>0):return metadata+['NA']*11
    y=a/total
    est=w@y
    sub=[]
    def delta(m):return y[m&mut].mean()-y[m&~mut].mean()
    full=np.ones(len(y),bool)
    for k in ~np.eye(len(y),dtype=bool):
        if all((t&k).any() for t in (male&mut,male&~mut,~male&mut,~male&~mut)):
            sub.append((delta(k&male)+delta(k&~male))/2)
    ref=-w[q,~mut]@y[~mut];var=w[q,mut]@y[mut]
    tail=sum(abs(est)>=abs(est[q])-1e-10)
    return metadata+[ref,var,est[q],delta(male),delta(~male),delta(full),len(sub),min(sub),max(sub),len(w),tail]
def compute(rows):
    v=lambda k:np.array([float(r[k])for r in rows])
    yield 'Fgf14','junction',v('Fgf14_247'),v('Fgf14_252')
    for s in range(5):yield 'Fgf14','i'+str(s),v('Fgf14_247_i'+str(s)),v('Fgf14_252_i'+str(s))
    for gene in ['Scn8a','Scn2a']:
        sides=[(v(gene+'_D_'+k),v(gene+'_N_'+k))for k in 'LR']
        for k,t in zip('LR',sides):yield gene,k,*t
        yield gene,'mean',*np.mean(sides,axis=0)
    yield 'Scn8a','long',v('Scn8a_11_long'),v('Scn8a_11_short')
    for gene in ['Scn8a_18','Nptn','Gabrg2']:
        L,R,skip=[v(gene+'_'+k)for k in ['left','right','skip']]
        for key,z in [('L',L),('R',R),('mean',(L+R)/2)]:yield gene,key,z,skip
def run(cache,out,reg,block,n):
    assert reg in ['CB','CTX']and block in ['one','both']
    first=data(cache,out,reg,False)
    head=list(first[0]);series=[('one',first)];selected=first
    if block=='both':
        second=data(cache,out,reg,True)
        assert [r['experiment']for r in first]==[r['experiment']for r in second]
        assert not {r['sha256_sequence_lines']for r in first}&{r['sha256_sequence_lines']for r in second}
        combined=[dict(r,**{k:int(r[k])+int(s[k])for k in head[5:]})for r,s in zip(first,second)]
        series.extend([('two',second),('sum',combined)]);selected=second
    dump(out/('tags'+n+'.tsv'),' '.join(head),[[r[k]for k in head]for r in selected])
    raw=[];comp=[]
    for group,rows in series:
        names=np.array([r['sample']for r in rows]);mut,male,w,q=labels(names)
        for tag in head[5:]:
            a=np.array([float(r[tag])for r in rows])
            raw.append([reg,group,tag,int(sum(a[~mut])),int(sum(a[mut])),min(a),max(a),-w[q,~mut]@a[~mut],w[q,mut]@a[mut],w[q]@a])
        for gene,side,a,b in compute(rows):comp.append([reg,group,gene,side,*stats(names,a,b)])
    dump(out/('absolute'+n+'.tsv'),'region block tag control_sum mutant_sum minimum maximum control_mean mutant_mean delta',raw)
    fields=' '.join(s+'_'+k for s in ['C','G']for k in ('n','a_seen','b_seen','any','a_total','b_total','minimum','median'))
    dump(out/('fraction'+n+'.tsv'),'region block gene edge '+fields+' C_fraction G_fraction delta male female unweighted n_drop low high n_labels extreme',comp)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),*sys.argv[3:])
