"""Public aggregate only. python3 harvest.py PRIMARY SECOND OUTPUT [first]
Fail on missing acquisitions, incomplete counts or different study keys.
"""
from pathlib import Path
import sys,hashlib
from links import read,save
from reference import panel
base=Path(__file__).parent
def run(p,s,o,early=False):
 meta=[];data=[];genes=[]
 labels=read(base/'panel.tsv')
 for n,folder in enumerate((p,) if early else (p,s),1):
    tagfile=folder/'combined.tsv'
    h='combined.sha256' if n==1 else 'second.sha256'
    assert hashlib.sha256(tagfile.read_bytes()).hexdigest()==(base/h).read_text().split()[0]
    tags={r.split()[0] for r in tagfile.read_text().splitlines()}
    for v in read(base/'mapping.tsv'):
        run=v['first'if n==1 else 'second']
        f=folder/(run+'.counts')
        a=[l.split() for l in f.read_text().splitlines()]
        k,reads,bases,mixed=a[0]
        assert k=='TOTAL' and int(bases)==101*int(reads) and reads==v['reads'+str(n)]
        m={k:tuple(int(x)if x!='NA'else None for x in (count,high,plus))for k,count,high,plus in a[1:]}
        assert len(m)==len(a)-1 and {t for t in m if ':'in t}==tags
        assert all(0<=q<=t<=int(reads)and (z is None or 0<=z<=t)for t,q,z in m.values())
        key=[v['gsm'],v['label'],v['sex_label'],n,run]
        qc=['NA']*4 if n==1 else [j for x in ('WT','P47T')for j in m['Wwox:QC47:'+x][:2]]
        meta.append([*key,reads,bases,mixed,*qc,hashlib.sha256(f.read_bytes()).hexdigest()])
        for t in labels:
            assert t['passed']==t['designed']
            data.append([*key,t['gene'],t['role'],*m[t['label']]])
        if n==2:
            for length in (55,58):
                data.append([*key,'Atp2b2','exit'+str(length),*m['Atp2b2:6:113748848:'+str(113751691-length)+':-']])
        for g in panel:
            if g in ('Atp2b2','Wwox'):continue
            entries=[t for t in tags if t.startswith(g+':')]
            if entries:genes.append([*key,g,len(entries),*m.get(g,(0,0,None))[:2]])
 header='gsm label sex run_order srr '
 save(o/'qc.tsv',header+'reads bases conflict WT WT_high mutant mutant_high hash_counts',meta)
 save(o/'observed.tsv',header+'gene role n high plus',data)
 save(o/'shared.tsv',header+'gene sites n high',genes)
if __name__=='__main__':run(*map(Path,sys.argv[1:4]),early=len(sys.argv)>4 and sys.argv[4]=='first')
