"""Descriptive P47T checks. Compare equal-sex proportion differences.
Usage: python3 compare_junctions.py path-to-count-files output
"""
import csv,itertools,sys
from statistics import mean
from pathlib import Path
src,out=map(Path,sys.argv[1:3])
def inputs(f):
    with (src/f).open() as stream:
        return {r['experiment']:r for r in csv.DictReader(stream,delimiter='\t')}
out.mkdir(parents=True,exist_ok=True)
prefix='pump' if '--pump' in sys.argv else 'ig1'
a=inputs(prefix+'_reads.tsv')
b=None if prefix=='pump' else inputs('ig1_second.tsv')
if prefix=='pump':
    for v,path in [(a,'ig1_reads.tsv')]:
        with (Path(__file__).with_name(path)).open() as stream:
            for r in csv.DictReader(stream,delimiter='\t'):
                assert all(v[r['experiment']][key]==val for key,val in r.items() if not key.startswith('Gabrg2'))
if b is None:
    assert len(a)==10 and len({r['sha256_sequence_lines'] for r in a.values()})==10
    sets=[('first',[a])]
else:
    sets=[('first',[a]),('second',[b]),('combined',[a,b])]
    assert len(a)==10 and a.keys()==b.keys()
    assert len({r['sha256_sequence_lines'] for r in list(a.values())+list(b.values())})==20
    for k in a:
        assert a[k]['group']==b[k]['group'] and a[k]['run']!=b[k]['run']
        assert a[k]['read1_n']==b[k]['read1_n']=='6000000'
sex={k:'M' if '_M' in a[k]['group'] else 'F' for k in a}
ko={k for k in a if 'P47T' in a[k]['group']}
def group(v,labels,mut,omit=None):
    return mean(mean(v[k] for k in v if k!=omit and sex[k]==s and ((k in labels)==mut)) for s in 'MF')
def delta(v,labels,omit=None):
    return group(v,labels,True,omit)-group(v,labels,False,omit)
perms=[set(m+f) for m in itertools.combinations([k for k in a if sex[k]=='M'],2)
       for f in itertools.combinations([k for k in a if sex[k]=='F'],3)]
assert len(perms)==100 and ko in perms
with (out/(prefix+'_junctions.tsv')).open('w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow('gene subset edge ctrl loss diff omit_min omit_max tails100 diff_M diff_F ctrl_inc loss_inc ctrl_skip loss_skip'.split())
    for gene in ['Nptn','Atp2b3' if prefix=='pump' else 'Gabrg2']:
        for subset,files in sets:
            def read(k,key):
                return sum(int(d[k][gene+'_'+key]) for d in files)
            for edge in ['mean','left','right']:
                inc={k:mean([read(k,'left'),read(k,'right')]) if edge=='mean' else read(k,edge) for k in a}
                skip={k:read(k,'skip') for k in a}
                if min(inc[k]+skip[k] for k in a)==0:
                    w.writerow([gene,subset,edge]+['unresolved']*12)
                    continue
                q={k:inc[k]/(inc[k]+skip[k]) for k in a}
                diff=delta(q,ko)
                loo=[delta(q,ko,k) for k in a]
                tail=sum(abs(delta(q,g))>=abs(diff)-1e-10 for g in perms)
                bysex=[mean(q[k] for k in ko if sex[k]==s)-mean(q[k] for k in a if k not in ko and sex[k]==s) for s in 'MF']
                w.writerow([gene,subset,edge]+[round(x,7) for x in [
                    group(q,ko,False),group(q,ko,True),diff,min(loo),max(loo),tail,*bysex,
                    *[sum(v[k] for k in a if (k in ko)==mut) for v in [inc,skip] for mut in [False,True]]]])
