"""Reconcile local cards with the actual line and blob, expose repeated evidence identifiers."""
from choices import out
from ordinals import save
from collections import defaultdict
import hashlib,json
links=defaultdict(list);m=[]
cards={r['id']:r for r in (json.loads(f.read_bytes())for f in sorted(out.glob('gaba-echo-*.finding.json')))}
for name,r in cards.items():
    p=out/r['source'];b=p.read_bytes()
    assert hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==r['source_blob']
    assert b.decode().splitlines()[r['line']-1].strip()
    assert r['limits'].strip()==r['limits'] and r['limits'] and r['show_limits']
    for k in r['evidence_sets']:links[k].append(name)
    for k in r['related']:
        t=k.removeprefix('finding:')
        if t not in cards:
            assert t=='gaba-gap-arrival'
            continue
        overlap=sorted(set(r['evidence_sets'])&set(cards[t]['evidence_sets']))
        m.append([name,t,len(overlap),','.join(overlap)or 'NA'])
save('evidence_use.tsv','evidence n cards',[[k,len(v),','.join(v)]for k,v in sorted(links.items())])
save('evidence_overlap.tsv','start end n_shared common_identifiers',m)
print(len(cards),len(m),sum(v[2]>0 for v in m))
