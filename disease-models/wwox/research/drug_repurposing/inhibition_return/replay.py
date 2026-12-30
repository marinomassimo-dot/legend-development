"""Recompute TSV outputs offline into a temporary directory, compare bytes, keep source unchanged."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parent
CODE="""import runpy,sys
from pathlib import Path
import synphys
synphys.P=Path(sys.argv[1])
sys.argv=sys.argv[2:]
if Path(sys.argv[0]).name=='synphys.py':
    import hashlib
    db=Path(sys.argv[1])
    with db.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==synphys.SMALL
    c=synphys.connect(db)
    synphys.audit(c)
    original=synphys.QUERY
    coverage=[]
    overlap=set()
    for group in ('coarse','patch'):
        if group=='patch':
            synphys.QUERY=original.replace('mouse V1 coarse matrix','patch-seq').replace('Standard K-Gluc','PatchSeq')
        rows=[(prefix,ok) for kind,prefix,ok,r in synphys.folds(c) if kind=='PV-ex']
        if group=='coarse':overlap={prefix for prefix,ok in rows}
        common=sum(group=='patch' and prefix in overlap for prefix,ok in rows)
        keep=[prefix for prefix,ok in rows if ok and (group=='coarse' or prefix not in overlap)]
        coverage.append([group,len(rows),sum(ok for prefix,ok in rows),common,len(keep),len(set(keep))])
    synphys.write('transfer_sample','family pairs qc shared_pairs eligible prefixes',coverage)
else:runpy.run_path(sys.argv[0],run_name='__main__')
"""

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cache',type=Path)
    parser.add_argument('files',type=Path)
    parser.add_argument('--cached-only',action='store_true',help='omit timing rows requiring the original medium SQLite file')
    parser.add_argument('--edition',default='2026-12-29.63')
    parser.add_argument('--only',nargs='+',help='script stems to test')
    args=parser.parse_args()
    cache=args.cache.resolve()
    files=args.files.resolve()
    s=cache/'synphys.sqlite'
    p=cache/'paired.npz'
    u=cache/'external.npz'
    m=cache/'mosaic'
    steps=[('expression',files),('perturb',m),('receptors',files,m),('synphys',s),('return_metrics',s,p),
           ('gaps',p),('transfer',u),('same_spike',p),('divergence',p),('onset_audit',p,u),('rate_control',u,'--cached-only' if args.cached_only else cache/'medium.sqlite'),
           ('anions',),('veto_summary',cache/'main.tsv',cache/'half.tsv'),
           ('timing_summary',cache/'time.tsv',cache/'timecheck.tsv'),('small_signal',p),
           ('inverse_summary',cache/'inverse_main.tsv',cache/'inverse_check.tsv'),
           ('censor',cache/'h1-source.jpg'),('background',m),
           ('duration_summary',*[cache/('duration_'+k+'.tsv') for k in ('main','half','alt')]),
           ('reserve_summary',cache),('finite_drive',),('scaling',u),('history',p),('pace',u),
           ('sensor',files,m),('split',m),('rebuilt_summary',cache),('partial_summary',cache),
           ('direction',),('latency',cache),('incomplete',p),('dispersion',cache),('covary',p),
           ('covariance_scale',p),('orders',args.edition),('reconcile',)]
    if args.only:
        assert set(args.only)<={s[0] for s in steps}
    with tempfile.TemporaryDirectory() as out:
        for name,*params in steps:
            if args.only and name not in args.only:continue
            print('checking',name,flush=True)
            subprocess.run([sys.executable,'-B','-c',CODE,out,ROOT/(name+'.py'),*params],cwd=ROOT,
                           env=dict(os.environ,OPENBLAS_NUM_THREADS='1'),check=True)
        generated={f.name for f in Path(out).glob('*.tsv')}
        expected={f.name for f in ROOT.glob('*.tsv')}-{'decisions.tsv'}
        if 'rate_subset.tsv' in generated:
            lines=(ROOT/'rate_control.tsv').read_text().splitlines()
            kept=[line for line in lines if line.split('\t')[2] not in ('wash','nearest') and line.split('\t')[3]!='prior_interval_s']
            assert (Path(out)/'rate_subset.tsv').read_text().splitlines()==kept
            print('rate_control checked rows',len(kept)-1,'of',len(lines)-1)
            generated.remove('rate_subset.tsv')
            expected.remove('rate_control.tsv')
        mismatch=sorted(f for f in generated if (ROOT/f).read_bytes()!=(Path(out)/f).read_bytes())
        print('checked',len(generated),'mismatches',mismatch)
        if not args.only:print('not regenerated',sorted(expected-generated))
        if mismatch or (not generated and not (Path(out)/"rate_subset.tsv").exists()) or (not args.only and generated!=expected):sys.exit(1)

if __name__=='__main__':main()
