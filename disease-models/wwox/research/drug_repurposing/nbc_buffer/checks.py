"""Numerical, overlap and source checks."""
import csv,math,re,json
from pathlib import Path
from cycles import nbc,series
P=Path(__file__).parent
def table(name):
    with (P/(name+'.tsv')).open() as f:return list(csv.DictReader(f,delimiter='\t'))
p={(x['gate'],x['group']):float(x['ratio']) for x in table('pools')}
for gate in ('full','clean','wide'):
    assert .7<p[gate,'Slc4a4']<.82
    assert math.isclose(p[gate,'Slc4a4']/p[gate,'Slc1a3'],p[gate,'Slc4a4/Slc1a3'],abs_tol=.00002)
assert p['clean','Car2']>1>p['wide','Car2']
z={(x['depth'],x['test']):int(x['lower']) for x in table('redraw') if x['correction']=='plex' and x['lower']}
assert [z[d,g] for d in ('1500','3000') for g in ('Slc4a4','Car2')]==[497,469,510,266]
for x in table('mixture'):
    if x['panel']=='astro':
        b,=[b for b in table('bulk') if b['context']==x['context'] and b['measure']==x['gene']+'/astro']
        assert math.isclose(float(b['ratio']),float(x['ratio']),abs_tol=.00006)
assert len(table('trains'))==375 and len(table('direction'))==81
for x in table('trains'):
    n=int(x['train'])
    t,b,c=[float(x[k]) for k in ('gap_tau','buffer_fraction','clearance_fraction')]
    r=math.exp(-t*c/b)
    assert abs(float(x['peak'])-(1-r**n)/(1-r)/b)<1e-6
assert nbc(12,145,-.15,1,-75)[2]=='in' and nbc(18,145,-.15,1,-75)[2]=='out'
assert len(table('reference'))==14
for f in P.glob('*.finding.json'):
    x=json.loads(f.read_text())
    assert (P/'README.md').read_text().splitlines()[x['line']-1].startswith('**')
for m in ('README.md','methods.md'):
    for path in re.findall(r'\]\(([^)]+)\)',(P/m).read_text()):
        if not path.startswith('https:'):assert (P/path).exists(),path
print('Passed all checks')
