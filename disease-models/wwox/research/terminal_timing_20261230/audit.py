"""From a LEGEND checkout, run on the fresh replay directory. Fail on missing outputs."""
import csv,sys,hashlib
from pathlib import Path
src=Path(__file__).resolve().parent
sys.path.insert(0,str(src.parents[3]/'framework/scripts'))
import loop4_checks as ck
def audit(q):
    copied={'geo','public_hpc','outside','access','flag'}
    def rows(path):
        with path.open()as f:return list(csv.reader(f,delimiter='\t'))
    def data(name):
        with (q/(name+'.tsv')).open()as f:return list(csv.DictReader(f,delimiter='\t'))
    def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
    checked={};expected={};n=0
    for p in sorted(src.glob('*.tsv')):
        t=q/p.name
        a,b=rows(p),rows(t)
        assert a[0]==b[0] and len(a)>1
        if p.stem in copied:
            assert digest(t)==digest(p)
            print(p.name,'CACHED INPUT',len(a)-1)
            continue
        def unit(y):return [(i,tuple(v))for i,v in enumerate(y[1:])]
        c=ck.coverage(p.name,unit(a),unit(b),required=[p.name],available=[t.name])
        assert c['status']=='complete'
        print(p.name,c['status'],c['checked'],c['total'])
        n+=c['total']
        expected[p.name]=digest(p)
        checked[t.name]=digest(t)
    z=ck.replay_blocks(expected,checked)
    assert z['status']=='complete'
    m=data('mapping');runs=data('qc')
    assert len(ck.unique(r['srr']for r in runs))==20
    assert len(ck.unique(r['gsm']for r in m))==10
    assert ck.unique((r['gsm'],r['srr'],r['run_order'],r['reads'])for r in runs)==ck.unique((r['gsm'],r[key],j,r['reads'+j])for r in m for key,j in [('first','1'),('second','2')])
    for t in data('detector'):
        if t['panel']=='repeat'and t['model']in ('WT','P47T'):
            ck.baseline(t['model'],int(t['assigned']),101-31+1,axes=[('start',int(t['marker_starts']))],reference_axes=[('start',71)],settings='101/31',reference_settings='101/31',atol=0)
    for t in data('boundary'):
        m=next(r for r in data('adult')if all(t[j]==r[j]for j in ('order','quality','gene','metric')))
        for g in ('WT','P47T'):
            ck.baseline(g,float(t[g]),float(m[g]),axes=[('group',5)],reference_axes=[('group',5)],settings=t['metric'],reference_settings=m['metric'],atol=1e-5)
    assert len(data('boundary'))==60
    assert len(ck.unique((r['sample'],r['path'])for r in data('read_ids')))==35
    for tab in ('paired_state','paired_even','paired_peers','paired_litter'):
        assert not any(v.lower()in ('nan','inf','-inf')for r in data(tab)for v in r.values())
    print('Rebuilt',len(checked),'tables,',n,'data rows,',len(copied),'cached tables. Absolute boundaries and paired accession keys passed.')
if __name__=='__main__':audit(Path(sys.argv[1]))
