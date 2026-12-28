"""Count exact anchors within the checksum-verified targeted read subset.
uv run --with pyahocorasick==2.3.1 python -B anchors.py CACHE reference|reads RUN ...
"""
from annotation import *
import ahocorasick as ac,json
from collections import Counter
motifs=list(csv.DictReader(open('anchors.tsv'), delimiter='\t'))
rc=str.maketrans('ACGT','TGCA')
A=ac.Automaton()
for seq in sorted({m['motif'] for m in motifs}):
    A.add_word(seq,(seq,1))
    A.add_word(seq.translate(rc)[::-1],(seq,-1))
A.make_automaton()
assert all(A.get(m['motif'])[0]==m['motif'] for m in motifs)
if sys.argv[2]=='reference':
    evidence=[]
    for source in ['h99.cdna.gz','human110.fa.gz']:
        seen=defaultdict(set)
        with gzip.open(base/source,'rt') as f:
            for h,s in fasta(f):
                g=attr(h,'gene_symbol') or attr(h,'gene')
                for i,(motif,d) in A.iter(s):
                    seen[motif].add(g)
        for m in motifs:
            names=seen[m['motif']]
            evidence.append([m['id'],m['width'],source,len(names),','.join(sorted(names)),int(names=={m['gene']})])
    table('specificity.tsv','id width reference n_genes genes specific',evidence)
    sys.exit(0)
assert sys.argv[2]=='reads'
for key in sys.argv[3:]:
    record=json.loads((base/(key+'.checked.json')).read_text())
    path=base/(key+'.candidates.gz')
    with path.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==record['subset']
    n=0
    hits=Counter()
    qhits=Counter()
    plus=Counter()
    strains=defaultdict(set)
    for_label=defaultdict(list)
    for m in motifs:
        if m['gene']=='GSS' and m['width']=='14':for_label[m['motif']].append(m['id'])
    duos=Counter()
    with gzip.open(path,'rt',encoding='ascii') as f:
        for line in f:
            quality=next(f)
            n+=1
            r={}
            for i,(seq,strand) in A.iter(line.strip()):
                start=i+1-len(seq)
                value=min(quality[start:i+1])>='5'
                if seq not in r or value:r[seq]=(start,strand,value)
            for s,(i,d,hq) in r.items():
                hits[s]+=1
                plus[s]+=d>0
                qhits[s]+=hq
                strains[s].add(i if d==1 else 86-i-len(s))
            if r:
                combo=sorted(x for s in r if s in for_label for x in for_label[s])
                if combo:duos[','.join(combo)]+=1
    assert n==record['panel']
    outrows=[]
    for m in motifs:
        s=m['motif']
        outrows.append([key,m['id'],m['width'],hits[s],qhits[s],plus[s],len(strains[s])])
    table(key+'.tsv','run id width count q20 plus distinct_offsets',outrows)
    table(key+'.co.tsv','markers reads',sorted(duos.items()))
    print(key,n,flush=True)
