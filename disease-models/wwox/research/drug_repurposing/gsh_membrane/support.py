"""Specificity and annotation checks. Uniform random partitions are descriptive."""
from membrane import e,P,np,sys,Path
import hashlib,gzip,csv,re,itertools
from collections import defaultdict
from difflib import SequenceMatcher
F=Path(sys.argv[1])
files=[]
def op(p):
    files.append([p.name,hashlib.sha256(p.read_bytes()).hexdigest()])
    return gzip.open(p,'rt')
src=F/'coordination/GC_220_ISOFORMS_20261217/source'
with op(src/'mouse_reference.gz') as f:
    ref,=[r.rstrip().split('\t')[-1] for r in f if r.startswith('Q91Y63\tSlc13a3\t')]
with (P/'isoforms.tsv').open() as f:
    labels={r['id']:r['name'] for r in csv.DictReader(f,delimiter='\t') if r['complete_CDS']=='1'}
seq=defaultdict(str)
with op(Path(sys.argv[2])) as f:
    for r in f:
        if r.startswith('>'):
            a=re.search(r'transcript:(\S+)',r)
            t=a[1] if a else ''
        elif t in labels:seq[t]+=r.strip()
out=[]
for k,v in sorted(seq.items()):
    change=','.join(f'{o}:{a+1}-{b}' for o,a,b,c,d in SequenceMatcher(None,ref,v,autojunk=False).get_opcodes() if o!='equal')
    out.append([labels[k],len(v),int(v==ref),change or '-',hashlib.sha256(v.encode()).hexdigest()])
e.save('proteins','model length Q91Y63_exact changes_from_Q91Y63 sha256',out)
ann={}
with op(src/'r92.gtf.gz') as f:
    for s in f:
        if '\ttranscript\t' not in s or 'transcript_biotype "protein_coding"' not in s or 'cds_start_NF' in s or 'cds_end_NF' in s:continue
        a=dict(re.findall(r'(\w+) "([^"]+)"',s))
        ann[a['transcript_id']+'.'+a['transcript_version']]=a.get('gene_name',a['gene_id'])
rows=[]
for acc,pre in [('GSE158681','S_'),('GSE158682','CRTX_S_')]:
    with op(next((F/'geo'/acc).glob('*TPM_Table.txt.gz'))) as f:
        r=csv.reader(f,delimiter='\t')
        labs=next(r)[3:]
        ix=[i for a in ('Ctrl_','KO_') for i,l in enumerate(labs) if l.startswith(pre+a)]
        n=sum('Ctrl_' in labs[i] for i in ix)
        z=defaultdict(lambda:np.zeros(len(ix)))
        for row in r:
            if row[0] in ann:z[ann[row[0]]]+=np.array(row[3:],float)[ix]
    x=z['Slc13a3']
    def fold(x):
        return x[n:].mean()/x[:n].mean()
    perms=[x[list(i)].mean() for i in itertools.combinations(range(len(ix)),n)]
    for group in ('all','Slc'):
        for window in (1.5,2):
            pool=[y for g,y in z.items() if g!='Slc13a3' and (group=='all' or re.match(r'^Slc\d',g)) and x[:n].mean()/window<=y[:n].mean()<=x[:n].mean()*window]
            rows.append([acc,n,len(x)-n,group,window,round(fold(x),5),len(pool),sum(fold(y)<=fold(x) for y in pool),sum(a>=x[:n].mean() for a in perms),len(perms),int(max(x[n:])<min(x[:n]))])
e.save('specificity','series control loss universe factor ratio peers at_least_as_low allocations_as_low allocations full_order',rows)
e.save('support_inputs','file sha256',files)
