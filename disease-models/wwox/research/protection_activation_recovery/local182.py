"""Public P47T parietal cortex. python3 local182.py OUT [READS].
All calculations use 10 libraries, never 20 technical repeats as biological units.
"""
from pathlib import Path
import numpy as np
import csv,sys,itertools
from iso181 import write_table
from variant178 import labels
here=Path(__file__).parent

def channels(d):
    r=lambda k:d['Grin1_'+k]
    s=lambda k:d['Srr_'+k]
    for key,left,right,skip in (
        ('N1',r('N1_left'),r('N1_right'),r('N1_skip')),
        ('C1',r('C1_left'),r('C1_right_short')+r('C1_right_long'),r('C1_skip_short')+r('C1_skip_long')),
        ('U',s('U_left'),s('U_right171')+s('U_right172'),s('U_skip')),
        ('A',s('A_left'),s('A_right'),s('A_skip'))):
        for edge,a in (('mean',(left+right)/2),('left',left),('right',right)):
            yield key,edge,a,skip
    for end in ('long','short'):
        yield 'C1_in_'+end,'right',r('C1_right_'+end),r('C1_skip_'+end)
    yield 'long','right',r('C1_right_long')+r('C1_skip_long'),r('C1_right_short')+r('C1_skip_short')
    yield '172_in_U','right',s('U_right172'),s('U_right171')

def get(file):
    with file.open() as f:return list(csv.DictReader(f,delimiter='\t'))

def model(a,b,names):
    f=np.divide(a,a+b,out=np.full(len(a),np.nan),where=a+b>0)
    mut,male,w,obs=labels(names)
    assert w.shape==(100,10)
    detail=[int(np.isfinite(f).sum()),float(a[~mut].sum()),float(b[~mut].sum()),float(a[mut].sum()),float(b[mut].sum())]
    if not np.isfinite(f).all():return f,detail+['NA']*10,None
    def average(y,g,omit=-1):
        keep=np.arange(len(y))!=omit
        return np.mean([np.mean(y[keep&sex&(mut==g)]) for sex in [male,~male]])
    def diff(y,omit=-1):return average(y,True,omit)-average(y,False,omit)
    delta=100*w@f
    assert abs(delta[obs]-100*diff(f))<1e-8
    loo=[100*diff(f,i) for i in range(len(f))]
    sx=[100*(f[mut&m].mean()-f[~mut&m].mean()) for m in (male,~male)]
    pooled=lambda g:a[g].sum()/(a[g]+b[g]).sum()
    vs=[100*average(f,False),100*average(f,True),delta[obs],*sx,min(loo),max(loo),
        100*(f[mut].mean()-f[~mut].mean()),100*(pooled(mut)-pooled(~mut))]
    return f,detail+[round(v,5) for v in vs]+[int(sum(np.abs(delta)>=abs(delta[obs])-1e-9))],np.abs(delta)

def run(out,reads=None):
    if reads is None:reads=here/'partial182.tsv'
    old=[get(here/('ig1_'+i+'.tsv')) for i in ('reads','second')]
    names=np.array([r['group'] for r in old[0]])
    assert len(set(names))==10
    src=get(reads)
    tab={r['run']:r for r in src}
    if len(src)<20:
        expect={r['run']:r for x in old for r in x}
        for r in src:
            assert all(r[k]==expect[r['run']][k] for k in ('run','experiment','group','read1_n','sha256_sequence_lines'))
        print('Incomplete public transfer:',len(tab),'runs. No genotype comparison.')
        return
    assert len(src)==len(tab)==len(set(r['sha256_sequence_lines'] for r in src))==20
    for group in old:
        assert [x['group'] for x in group]==list(names)
        for r in group:
            assert all(tab[r['run']][k]==r[k] for k in ('run','experiment','group','read1_n','sha256_sequence_lines'))
    probes=sorted(r['label'] for r in get(here/'signatures181.tsv'))
    assert len(probes)==17
    summary=[];ind=[];perm={}
    for k,j in [('t1',[0]),('t2',[1]),('both',[0,1])]:
        v={p:np.array([sum(int(tab[old[s][i]['run']][p]) for s in j) for i in range(10)]) for p in probes}
        for feature,edge,inc,skip in channels(v):
            f,stats,tail=model(inc,skip,names)
            line=[k,feature,edge]
            summary.append(line+stats)
            if k=='both' and edge=='mean' and feature in ('N1','C1','U') and tail is not None:perm[feature]=tail
            for i,n in enumerate(names):
                ind.append(line+[n,inc[i],skip[i],round(f[i],9) if np.isfinite(f[i]) else 'NA'])
    for row in summary:
        if row[0]=='both' and row[1] in perm and row[2]=='mean':
            v=perm[row[1]]
            row.append(int(sum(np.maximum.reduce(list(perm.values()))>=v[labels(names)[-1]]-1e-9)) if len(perm)==3 else 'NA')
        else:row.append('NA')
    write_table(out/'local182.tsv','technical feature edge defined WT_in WT_out P47T_in P47T_out WT_pct P47T_pct delta_pp male_pp female_pp loo_min loo_max unweighted_pp pooled_pp tail100 max3_tail100',summary)
    write_table(out/'local182_samples.tsv','technical feature edge group inclusion exclusion share',ind)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
