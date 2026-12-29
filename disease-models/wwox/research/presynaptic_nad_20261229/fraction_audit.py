"""Count supporting spectra by fractions, region and pool. Processed data, no raw MS."""
from pathlib import Path
from collections import defaultdict,Counter
import re,sys
from fraction_data import stream
from fraction_tables import emit,labels,panel

def run(root):
    meta=labels(root)
    rows=Counter()
    allp=defaultdict(set)
    peptides=defaultdict(set)
    for i,line in enumerate(stream(root,'synaptosomes')):
        if not i:
            names=line.decode().strip().split('\t')
            assert [names[j] for j in [1,5,14,17,19,21,22,25,26]]==['Run','Genes','Stripped.Sequence','Q.Value','Global.Q.Value','PG.Q.Value','Global.PG.Q.Value','Proteotypic','Precursor.Quantity']
            continue
        r=line.split(b'\t',27)
        key=r[1].decode()
        if key not in meta:raise RuntimeError('unmapped run')
        group=meta[key]
        rows[group]+=1
        g=r[5].decode().upper()
        if not g or ';' in g:continue
        allp[group].add(g)
        if g not in panel:continue
        seq=r[14]
        peptides[g,group,'listed'].add(seq)
        if r[25]!=b'1' or float(r[26])<=0:continue
        if not all(float(r[j])<=0.01 for j in (17,19,21,22)):continue
        peptides[g,group,'strict'].add(seq)
    bygroup=defaultdict(list)
    for name in sorted(meta.values()):
        region,gate,rep=name.split('_')
        bygroup[region,gate].append(name)
    emit('run_link','region gate linked annotated precursors medianDistinctGenes',
        [[a,b,sum(x in rows for x in v),len(v),sum(rows[x] for x in v),sorted(len(allp[x]) for x in v)[2] if all(x in rows for x in v) else ''] for (a,b),v in bygroup.items()])
    out=[]
    for g in panel:
        for crit in ['listed','strict']:
            for (region,gate),v in bygroup.items():
                linked=[x for x in v if x in rows]
                if not linked:continue
                seqs=[peptides[g,x,crit] for x in linked]
                out.append([g,region,gate,crit,len(seqs),len(set.union(*seqs)),sum(bool(x) for x in seqs),sum(len(x)>=2 for x in seqs),min(map(len,seqs)),max(map(len,seqs))])
    emit('dia_panel','symbol region gate filter runs unique_sequences runs_pos runs_2plus min_seq max_seq',out)
if __name__=='__main__':run(Path(sys.argv[1]))
