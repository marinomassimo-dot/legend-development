"""Human GSS and GPX1 read compatibility. No transcript abundance fitting."""
from annotation import *
import ahocorasick,json
from collections import Counter
models={r['transcript']:r['label'] for r in csv.DictReader(open('models.tsv'),delimiter='\t') if r['gene'] in ['GSS','GPX1']}
cdna={models[h.split()[0]]:s for h,s in fasta(open(base/'targets.fa')) if h.split()[0] in models}
assert cdna['GPX1-202'][219:222]=='TGA' and cdna['GPX1-204'][224:245]==cdna['GPX1-202'][222:243]
L=86
swap=str.maketrans('ACGT','TGCA')
rev=lambda z:z.translate(swap)[::-1]
labels=defaultdict(set)
t=defaultdict(set)
for lab,seq in cdna.items():
    for i in range(len(seq)-L+1):
        window=seq[i:i+L]
        labels[window].add(lab)
        for label,lo,hi,name in [
           ('GPX1-202',219,222,'Sec49_TGA'),('GPX1-204',224,224,'Sec49_gap'),
           ('GPX1-202',327,327,'GPX_common'),('GPX1-205',161,161,'GPX205'),
           ('GSS-205',158,169,'GSS205_first_start'),('GSS-217',920,931,'GSS217_first_start'),
           ('GSS-228',80,91,'GSS228_first_start'),('GSS-203',1366,1366,'GSS203_end'),
           ('GSS-205',1467,1467,'GSS_canon_end'),('GSS-205',235,238,'GSS_D24'),
           ('GSS-205',289,292,'GSS_S42'),('GSS-205',814,817,'GSS_center')]:
            if lab==label and i<=lo-10 and i+L>=hi+10:t[window].add(name)
def bank():
    return (base/'specific86.json')
if sys.argv[2]=='scan':
    a=ahocorasick.Automaton()
    for s in labels:
        a.add_word(s,s)
        a.add_word(rev(s),s)
    a.make_automaton()
    assert all(a.get(s)==s for s in labels)
    gene_sets=defaultdict(set)
    for filename in ['h99.cdna.gz','human110.fa.gz']:
        with gzip.open(base/filename,'rt') as f:
            for h,seq in fasta(f):
                gene=attr(h,'gene_symbol') or attr(h,'gene')
                for i,key in a.iter(seq):
                    gene_sets[key].add(gene)
    bank().write_text(json.dumps({k:sorted(v) for k,v in gene_sets.items()}))
    assert set(labels)==set(gene_sets)
    for s in labels:
        gene=next(iter(labels[s])).split('-')[0]
        if len(gene_sets[s])==1:assert gene_sets[s]=={gene}
    hits=[]
    for name in sorted({v for z in t.values() for v in z}):
        exists=[s for s in labels if name in t[s]]
        hits.append([name,len(exists),sum(len(gene_sets[s])==1 for s in exists),sum(len(labels[s])==1 for s in exists),','.join(sorted(set.union(*(labels[s] for s in exists))))])
    table('locality.tsv','marker windows unique_gene unique_r99_isoform compatible',hits)
    sys.exit(0)
genes=json.loads(bank().read_text())
ref={'GSS':{'GSS-205','GSS-217','GSS-228'},'GPX1':{'GPX1-202'}}
measured=[]
for run in sys.argv[2:]:
    path=base/(run+'.candidates.gz')
    data=json.loads((base/(run+'.checked.json')).read_text())
    with open(path,'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==data['subset']
    with gzip.open(path,'rt') as f:
        observed=Counter()
        for i,s in enumerate(f,1):
            next(f)
            s=s.strip()
            if s in labels:observed[s]+=1
            elif rev(s) in labels:observed[rev(s)]+=1
        assert i==data['panel']
    for gene in ref:
        scopes=defaultdict(list)
        for s in labels:
            if gene not in genes[s]:continue
            scopes['all'].append(s)
            for tag in t[s]:scopes[tag].append(s)
            if ref[gene]&labels[s]:
                scopes['matches_product'].append(s)
                if labels[s]<=ref[gene]:scopes['only_product_in_99'].append(s)
            else:scopes['other_models_only'].append(s)
        for tag,seqs in sorted(scopes.items()):
            specific=[s for s in seqs if genes[s]==[gene]]
            n=sum(observed[s] for s in seqs)
            u=sum(observed[s] for s in specific)
            measured.append([run,gene,tag,n,u,len(set(observed)&set(specific)),len(specific),round(u*1e6/data['reads'],6)])
table('complete_reads.tsv','run gene region all_exact specific distinct_seen distinct_possible RPM',measured)
