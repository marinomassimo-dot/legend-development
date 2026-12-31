"""Recompute all numerical tables without editing the saved results. See README."""
from pathlib import Path
import subprocess
import sys

home = Path(__file__).resolve().parent
cache, target = [Path(p).resolve() for p in sys.argv[1:]]
target.mkdir(exist_ok=False,parents=True)
files = set()
def run(script, params, names):
    subprocess.run([sys.executable,'-B',home/(script+'.py'),*params],cwd=home,check=True)
    for name in names.split():
        f=name+'.tsv'
        if (home/f).read_bytes() != (target/f).read_bytes():
            raise ValueError('Replay mismatch in '+f)
        files.add(f)
    print(script, 'PASS', flush=True)

run('recruitment',[cache/'elife-89317-fig7-data1.xlsx',target,cache/'figsupp3.xlsx'],
    'anchors checks demand grid joint recenter')
run('turnover',[home.parent/'ggc_reserve/thiols.tsv',target/'turnover.tsv'],'turnover')
run('flow',[cache/'f8.jpg',target],'visibility flow resolution')
run('pediatric',[cache/'IMM-6-357.pdf',target/'pediatric.tsv'],'pediatric')
run('competition',[cache/'cc1.pdf',cache/'cc2.xlsx',cache/'cc3.xlsx',target],'targets')
run('groups',[cache,target/'targets.tsv',target],'coverage scores')
run('joint_bounds',[target],'bounds overlap')
run('decisions',[target/'scenarios.tsv'],'scenarios')
run('spectroscopy',[target],'hippocampus reference')
screens=set('search.tsv screen_ids.tsv pair.tsv trials.tsv discovery.tsv metadata.tsv gse.tsv'.split())
assert files == {p.name for p in home.glob('*.tsv')}-screens
print(len(files),'matching tables and',len(screens),'dated screens excluded')
