"""Cross-check tables and anchors for the ATP1A2 report."""
from pathlib import Path
import csv,math,json,re
P=Path(__file__).parent
def table(name):
    with (P/(name+'.tsv')).open() as f:return list(csv.DictReader(f,delimiter='\t'))
p={(x['gate'],x['group']):float(x['ratio']) for x in table('pools') if x['ratio']!='NA'}
for gate in ('full','clean','wide'):
    for g in ('Slc1a2','Slc1a3','Slc4a4'):
        assert math.isclose(p[gate,'Atp1a2']/p[gate,g],p[gate,'Atp1a2/'+g],abs_tol=.00003)
d=table('redraw')
for depth in ('1500','3000'):
    for g in ('Slc1a2','Slc1a3'):
        x,=[x for x in d if x['depth']==depth and x['correction']=='plex' and x['test']=='Atp1a2/'+g]
        assert x['defined']==x['lower']=='512'
peers=table('peers')
assert not {x['peer'] for x in peers}&{x['gene'] for x in peers}
assert len(peers)==3000
for x in table('challenge'):
    if x['pair'].startswith('Atp1a2/Slc1a'):
        if x['context']=='injury':assert float(x['omit_min'])>1
        if x['reference']=='P21_':assert float(x['omit_max'])<1
for x in table('gradients'):
    if x['Na_i_o_fold']=='1.2' and float(x['d_pHi_pHo'])==-.1:
        assert float(x['SNAT3_out'])<1 and float(x['GLT1_in'])<1
for m in ('README.md','methods.md'):
    for path in re.findall(r'\]\(([^)]+)\)',(P/m).read_text()):
        if not path.startswith('https:'):assert (P/path).exists(),path
for file in P.glob('*.finding.json'):
    x=json.loads(file.read_text())
    assert (P/'README.md').read_text().splitlines()[x['line']-1].startswith('**')
print('Table, graph anchor and scenario checks passed')
