"""Read-only inventory of the two published working orders. No scores or change to ranking."""
from pathlib import Path
import json
from choices import out
from ordinals import save
p=out.parent/'resilience_combinations';v='2026-12-31.19.json'
a=json.loads((p/v).read_bytes());d=json.loads((p/'delivery'/v).read_bytes())['rows']
by={r['id']:r for r in d}
assert len(by)==len(d)==len(a)==90 and set(by)=={r['id']for r in a}
fields='protection activation endurance recovery stability'.split()
table=[]
for r in a:
    k=r['id'];b=by[k];u=r['functional_profile']
    assert b['base_rank']==r['rank'] and b['components']==r['components']
    assert all(u[f]['note'] and u[f]['basis'] for f in fields)
    assert u['timing'] and u['comparison']
    table.append([k,len(r['components']),r['rank']or 'NA',b['rank']or 'NA',*[u[f]['basis']for f in fields],u['group']])
save('portfolio.tsv','id components mechanism_rank delivery_rank '+' '.join(fields)+' group',table)
