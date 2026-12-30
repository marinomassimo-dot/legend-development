"""Preflight local evidence identifiers, link targets, review series and optional exported graph."""
import csv
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT=Path(__file__).resolve().parent

def check(export=None):
    records={}
    links=set()
    for path in ROOT.glob('*.finding.json'):
        node=json.loads(path.read_text())
        key='finding:'+node['id']
        assert key not in records
        records[key]=node
        src=ROOT/node['source']
        assert node['source_blob']==subprocess.check_output(['git','hash-object',str(src)],cwd=ROOT,text=True).strip(),src
        assert src.read_text().splitlines()[node['line']-1].strip(),path
        ids=node['evidence_sets']
        assert 0<len(ids)==len(set(ids))<=32,path
        assert all(re.fullmatch(r'[a-z0-9][a-z0-9-]{0,95}',k) for k in ids),path
        links.update((key,target) for target in node['related'])
    assert all(t in records for _,t in links if t.startswith('finding:inhibition-return-'))
    for src in ROOT.glob('*.md'):
        for loc in re.findall(r'\]\(([^)]+)\)',src.read_text()):
            if not loc.startswith(('http','#')):assert (ROOT/loc.split('#')[0]).exists(),(src,loc)
    def rows(name):
        with (ROOT/(name+'.tsv')).open() as f:return list(csv.DictReader(f,delimiter='\t'))
    cycles=rows('decisions')
    assert [r['cycle'] for r in cycles]==['IR'+str(i+1) for i in range(len(cycles))]
    pairs=rows('paired')
    assert len(pairs)==73*len(cycles)==len({(r['cycle'],r['id']) for r in pairs})
    assert len(rows('single_review'))==232 and len(rows('reconciled'))==84
    print(len(records),'findings',len(links),'declared references',len(cycles),'cycle reviews')
    if export:
        s=Path(export).read_text().split('<script id="graph-data" type="application/json">')[1].split('</script>')[0]
        g=json.loads(s)
        nodes=g['nodes']
        edges={(a,b) for a,b,*_ in g['edges'] if a in records or b in records}
        for key,node in records.items():
            assert key in nodes,key
            assert nodes[key]['line']==node['line'] and nodes[key]['label']==node['finding'],key
            assert sorted(node['evidence_sets'])==nodes[key]['details']['evidence_sets'],key
        missing=[(a,b) for a,b in links if (a,b) not in edges and (b,a) not in edges]
        assert not missing,missing[:4]
        print('verified',g['commit'],len(edges),'incident pairs')

if __name__=='__main__':check(*sys.argv[1:])
