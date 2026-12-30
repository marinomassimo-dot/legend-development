"""Public annotation aliases for central GPX1 splice event at three k. Tests transcript specificity only."""
from tools_vt import *
import re,json,gzip,collections
def main(cache,ref):
    tx=json.loads((cache/'human_paths.json').read_text())
    hits=collections.defaultdict(set)
    probes=collections.defaultdict(set)
    focus='GPX1:3:49358027:49357747'
    for b in tx.values():
        if b['g']!='GPX1' or not b['seq']:continue
        pos=0
        for (u,v),(x,y) in zip(b['exon'],b['exon'][1:]):
            pos+=v-u+1
            if u!=49358027 or y!=49357747:continue
            for k in (25,41,61,86):
                for left in range(8,k-7):
                    word=b['seq'][pos-left:pos-left+k]
                    if len(word)==k:probes[k,left].add(word)
    assert all(len(s)==1 for s in probes.values())
    assert {q for q,g,j in map(str.split,(cache/'words.txt').read_text().splitlines())if j==focus}==set.union(*(v for (k,_),v in probes.items()if k==25))
    sample=[(k,l,next(iter(v)))for(k,l),v in probes.items()]
    flank=sorted({w[l-8:l+8]for k,l,w in sample})
    rev=lambda s:s.translate(str.maketrans('ACGT','TGCA'))[::-1]
    core=re.compile('|'.join(flank+list(map(rev,flank))))
    def process(header,s):
        if not core.search(s):return
        symbol=next((x.split(':')[1]for x in header.split()if x.startswith('gene_symbol:')),'unknown')
        typ=next((x.split(':')[1]for x in header.split()if x.startswith('gene_biotype:')),'unknown')
        for k,l,w in sample:
            if w in s:hits[k,l].add((symbol,typ,'fwd',header.split()[0][1:]))
            if rev(w) in s:hits[k,l].add((symbol,typ,'rev',header.split()[0][1:]))
    with gzip.open(ref,'rt')as f:
        title=next(f)
        seq=[]
        for line in f:
            if line.startswith('>'):
                process(title,''.join(seq));title=line;seq=[]
            else:seq.append(line.strip())
        process(title,''.join(seq))
    rows=[]
    for (k,l),items in sorted(hits.items()):
        off=[t for t in items if t[0]!='GPX1' or t[2]!='fwd']
        rows.append([k,l,len(items),len(off),','.join(':'.join(t)for t in sorted(off)) or 'none'])
    write('gpx_specificity','window left target_plus_others other_paths other_annotations',rows)
if __name__=='__main__':main(Path(sys.argv[1]),sys.argv[2])
