"""Numerical calibration and byte replay checks using LEGEND Loop 4. Run from this directory."""
from common import *
import sys
from itertools import zip_longest
sys.path.insert(0,str(Path(__file__).resolve().parents[5]/'framework/scripts'))
from loop4_checks import baseline,coverage
def read(name):return list(csv.DictReader(open(str(name)+'.tsv'),delimiter='\t'))
def check():
    out=[]
    def test(name,x,y,n,m,settings):
        baseline(name,float(x),float(y),axes=n,reference_axes=m,settings=settings,reference_settings=settings,atol=.0000011)
        out.append([name,x,y,abs(float(x)-float(y)),','.join(str(i)+'='+str(j) for i,j in n),settings])
    base='../../protection_activation_recovery/'
    for r in read('sensitivity'):
        if r['published_legend220']=='-':continue
        region={'Syn_C':'CTX','Syn_H':'HPC'}[r['group']]
        a,=[v for v in read(base+'ratio220') if (v['region'],v['pair'],v['mode'],v['layer'])==(region,'Gad2/Gad1','long','TPM')]
        n=[('control',int(r['n_ctrl'])),('loss',int(r['n_loss']))]
        test('bulk_'+region,r['geometric'],a['fold'],n,[('control',4 if region=='CTX' else 2),('loss',3)],'long Geometric TPM Gad2/Gad1')
    for r in read('lineage'):
        metric='Slc32a1'+{'sv':'/SV','gad':'/Gad','unit':''}[r['ref']]
        a,=[v for v in read(base+'vpack') if v['group']=='CTX_'+r['site'] and v['metric']==metric and v['match']=='standard']
        axes=lambda x:[(k,int(x[k])) for k in ['n','mice','litters']]
        for prefix in ('non','safe'):
            test(r['site']+'_'+r['ref']+'_'+prefix,r[prefix],a[prefix+'_target'],axes(r),axes(a),'standard matched three arms')
    for r in read('pooled'):
        if r['gene']!='SLC32A1':continue
        a,=[v for v in read(base+'vpack_nuc') if v['metric']=='Slc32a1' and v['gate']==r['gate'] and v['match']==r['method']]
        terms=['ctrl','loss','support']
        n=list(zip(terms,[int(r[k]) for k in ('n_control','n_loss','support')]))
        m=list(zip(terms,[int(a[k]) for k in ('n_c','n_k','support')]))
        test('p17_'+r['gate']+'_'+r['method'],r['ratio'],a['fold'],n,m,'matched Slc32a1 CPM')
    prev=read('../inhibition_return/absolute')
    for r in read('speed'):
        if r['target']=='corrected':continue
        prior=[v for v in prev if v['circuit']==r['circuit'] and v['short_ms']==r['short_ms'] and v['filter']==r['mode'] and v['metric']==r['target']]
        assert len(prior)==2
        axes=lambda x:[(k,int(x[k])) for k in ['prefixes','pairs']]
        for a in prior:
            tag='s' if a['actual_ms']==r['short_ms'] else 'l'
            for k,ref in [('first','first'),('return','return1')]:
                test('_'.join([r['circuit'],r['short_ms'],r['mode'],r['target'],k,tag]),r[k+'_'+tag],a[ref],axes(r),axes(a),'50 Hz matched gaps')
    assert len(set(r[0] for r in out))==len(out)
    save('calibration_checks.tsv','endpoint observed previous abs_delta axes basis',out)
def replay(locations):
    out=[]
    for src in sorted(Path('.').glob('*.tsv')):
        if src.name in ['replay.tsv','calibration_checks.tsv']:continue
        replicas=[folder/src for folder in locations if (folder/src).exists()]
        if len(replicas)>1:raise ValueError(src)
        lines=src.read_bytes().splitlines(keepends=True)
        other=replicas[0].read_bytes().splitlines(keepends=True) if replicas else []
        # Explicit byte coordinates include header. Never use row order to pair animals.
        result=coverage(src.name,range(len(lines)),range(min(len(lines),len(other))),required=[src.name],available=[p.name for p in replicas])
        mismatches=sum(x!=y for x,y in zip_longest(lines,other))
        out.append([src.name,len(lines)-1,max(0,result['checked']-1),result['status'],mismatches,digest(src),digest(replicas[0]) if replicas else '-'])
    save('replay.tsv','table rows compared coverage lines_changed sha256 replay_sha256',out)
    print(len(out),'tables;',sum(r[1] for r in out),'rows;',sum(r[4] for r in out),'different lines')
    if not all(r[3]=='complete' and not r[4] for r in out):raise SystemExit('Partial or different output')
if __name__=='__main__':
    check()
    if len(sys.argv)>1:replay([Path(p) for p in sys.argv[1:]])
