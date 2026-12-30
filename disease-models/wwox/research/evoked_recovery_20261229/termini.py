"""Audit human SLC4A8 C-terminal annotation. Inputs are the same GTF, panel and two NCBI protein FASTAs."""
from segments import Path,sys,seqs,readgtf,collections
from region import tab
import hashlib,os
TABLE=dict(zip((a+b+c for a in 'TCAG' for b in 'TCAG' for c in 'TCAG'),
               'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'))
def proteins(cache):
    rows={}
    for h,v,k in [('NP_001035049','1','long'),('NP_004849','2','short')]:
        lines=(cache/(h+'.fa')).read_text().splitlines()
        assert lines[0].split()[0]=='>'+h+'.'+v
        rows[k]=''.join(lines[1:])
    assert len(rows['long'])==1093 and len(rows['short'])==1044
    assert rows['long'][:-66]==rows['short'][:-17]
    return {k:t[1027:] for k,t in rows.items()}
def types(reads,panel,cache):
    target=proteins(cache)
    seq_by_id={}
    with panel.open() as f:
        for t in f:
            if t.startswith('>') and ' gene_symbol:SLC4A8 ' in t:seq_by_id[t.split()[0][1:].split('.')[0]]=t.split()[0][1:]
    with panel.open() as f:seq={k:s for k,s in seqs(f) if k in seq_by_id}
    tx,cds=readgtf(reads)
    for k in sorted(tx):
        g,h,c,strand,bio=k
        if g!='SLC4A8' or h not in seq:continue
        s=seq[h]
        assert c=='12' and strand=='+'
        pos=[p for a,b in sorted(tx[k]) for p in range(a,b+1)]
        assert len(pos)==len(s)
        ci=[i for i,p in enumerate(pos) if any(a<=p<=b for a,b in cds[k])]
        assert not ci or ci==list(range(ci[0],ci[-1]+1))
        coding=''.join(s[i] for i in ci)
        aa=''.join(TABLE.get(coding[i:i+3],'?') for i in range(0,len(coding),3))
        tags=[code for code,suffix in target.items() if aa.endswith(suffix)]
        assert len(tags)<=1
        tag=tags[0] if tags else 'other'
        boundary=ci[-1]+1-3*len(target[tag]) if tags else None
        yield seq_by_id[h],bio,tag,s,pos,aa,boundary,ci
def main(reads,panel,cache,out):
    info=list(types(reads,panel,cache))
    stats=[]
    for h,bio,tag,s,pos,aa,p,ci in info:
        stats.append([h,bio,tag,len(s),len(aa),int(aa.startswith('M') and '*' not in aa and '?' not in aa),
                     pos[p] if p is not None else '-',pos[ci[-1]] if ci else '-',len(s)-ci[-1]-1 if ci else '-'])
    tab(out/'terminal_map.tsv','transcript type class length amino_acids start_no_internal_stop first_cassette_chr12 end_coding_chr12 trailing',stats)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
