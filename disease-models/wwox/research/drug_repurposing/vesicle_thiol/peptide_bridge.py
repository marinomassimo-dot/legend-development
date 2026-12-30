"""Public aggregate peptide mappings vs release 99 complete coding paths. No inferred abundance."""
from tools_vt import *
import re,json
from identity import fasta,compact
from collections import defaultdict

def run(root):
    tx=json.loads((root/'human_paths.json').read_text())
    rows=[];over=[];sources=[];candidates=defaultdict(set)
    refs={'prot':'SLC25A39','Q9BZJ4-2':'SLC25A39','P32119':'PRDX2','P48637':'GSS','P07203':'GPX1'}
    records={}
    for x,g in refs.items():
        path=root/(x+'.json')
        a=json.loads(path.read_text())
        s=a['sequence'];acc=a['accession']
        sources.append((acc,sha(path),'https://www.ebi.ac.uk/proteins/api/proteomics/'+acc,len(s),len(a['features'])))
        paths={q['pep'] for q in tx.values() if q['g']==g and q['complete']}
        assert s in paths
        for f in a['features']:
            start,end=int(f['begin']),int(f['end'])
            p=f['peptide']
            assert s[start-1:end]==p
            lens=sorted(set(len(q)for q in paths if compact(p) in compact(q)))
            ids=sorted({str(e['source'].get('id','')) for e in f['evidences']})
            records[(acc,start,end,p)]=(g,lens,ids,len(s))
            candidates[compact(p)]
    # Only scan candidate starts. Do not equate repeated positions with new observations.
    seed=5
    index=defaultdict(list)
    for p in candidates:
        assert len(p)>=seed
        index[p[:seed]].append(p)
    for h,seq in fasta(root/'pep.99.gz'):
        ids=re.search(r'gene:([^ ]+)',h)
        gene=ids.group(1).split('.')[0] if ids else 'unknown'
        s=compact(seq)
        for i in range(len(s)-seed+1):
            for p in index.get(s[i:i+seed],()):
                if s.startswith(p,i):candidates[p].add(gene)
    for (acc,b,e,p),(g,lens,ids,n) in sorted(records.items()):
        targets=candidates[compact(p)]
        local=sorted({v['gid'].split('.')[0] for v in tx.values() if v['g']==g})
        rows.append((g,acc,b,e,len(p),len(targets),int(set(local)==targets),','.join(map(str,lens)),int(lens==[n]),int(n==359 and e>=64 and b<=72),','.join(ids)))
    for acc,_,_,n,_ in sources:
        x=[r for r in rows if r[1]==acc]
        over.append((acc,n,len(x),sum(r[6] for r in x),sum(r[8] for r in x),sum(r[8] and r[6] for r in x),sum(r[9] for r in x) if n==359 else None))
    write('peptide_audit','gene acc begin end length genes only_gene compatible_aa only_length covers_A39_64_72 evidence_ids',rows)
    write('peptide_bridge','accession aa entries gene_specific length_specific both cover_A39_64_72',over)
    write('peptide_source','accession sha256 url aa n',sources)
    a39=[]
    for s in sorted({q['pep'] for q in tx.values() if q['complete'] and q['g']=='SLC25A39'},key=len):
        lead=json.loads((root/'prot.json').read_text())['sequence']
        p=0
        while p<len(s) and lead[p]==s[p]:p+=1
        tail=0
        while tail<len(s)-p and lead[-1-tail]==s[-1-tail]:tail+=1
        a39.append((len(s),p,tail,len(lead)-p-tail,len(s)-p-tail,','.join(str(i+1)for i,x in enumerate(s)if x=='C')))
    write('A39_difference','aa same_start same_end reference_delta_aa path_delta_aa cysteines',a39)
if __name__=='__main__':run(Path(sys.argv[1]))
