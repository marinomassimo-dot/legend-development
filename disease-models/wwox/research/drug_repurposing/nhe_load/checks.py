"""Verify matching contrasts, budget, thermodynamics, and references."""
import csv,math,json,re
from pathlib import Path
P=Path(__file__).parent
def read(name):return list(csv.DictReader((P/(name+'.tsv')).open(),delimiter='\t'))
support=read('support')
for x in support:
    a,b,c=map(float,(x['NHE'],x['A2'],x['NHE_A2']))
    if all(math.isfinite(k) for k in (a,b,c)):
        assert math.isclose(a,b*c,abs_tol=.0001,rel_tol=.005)
for x in read('states'):
    m=next(r for r in support if r['gate']==x['gate'] and r['method']==('reactive' if x['positive']=='1' else 'quiet'))
    if x['state']=='union' and x['bins']=='1' and x['offset']=='0.0' and x['mode']=='plain':
        assert x['NHE']==m['NHE']
for row in read('specificity'):
    if row['contrast']=='all':
        y=next(r for r in support if r['gate']==row['gate'] and r['method']==('depth_half' if row['width']=='2' else 'state'))
        assert row['value']==y['NHE' if row['count']=='molecules' else 'detect']
assert len(read('budget'))==81 and len(read('drive'))==64
for r in read('budget'):
    f,h,p,t,c,a,b,g,d=map(float,r.values())
    assert abs(3*a-c)<1e-6 and 0<=g<=1
    used=g*3+(g+h)*(1+f)/2
    assert used<=min(p,3*t)+1e-6 and (g==1 or abs(used-b)<1e-6)
    assert (d==0)==(g==1)
for r in read('drive'):
    n,h,v,k,d,br=map(float,r.values())
    assert math.isclose(10**(h-br),d,abs_tol=.000001)
for f in P.glob('*.finding.json'):
    x=json.loads(f.read_text())
    assert (P/'README.md').read_text().splitlines()[x['line']-1].startswith('**')
for m in ('README.md','methods.md'):
    for path in re.findall(r'\]\(([^)]+)\)',(P/m).read_text()):
        if not path.startswith('https:'):assert (P/path).exists(),path
print('Table, matching, scenario and locator checks passed')
