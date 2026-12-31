"""One-based negative-strand initiation offsets vs all same-strand annotated starts."""
import gzip,sys,re,csv,hashlib
from collections import defaultdict, Counter
from pathlib import Path
from choices import rows,out
def run(d,iso):
    t={int(r['start1']) for r in rows('start_models.tsv')if r['gene']=='GABBR2'}
    assert min(abs(i-j)for i in t for j in t if i!=j)>1000
    z=defaultdict(set)
    with gzip.open(iso/'Homo_sapiens.GRCh38.113.gtf.gz','rt') as f:
        for l in f:
            if not l.startswith('9\t') or '\ttranscript\t' not in l:continue
            u=l.split('\t')
            if u[6]!='-' or min(abs(int(u[4])-s)for s in t)>1500:continue
            a=dict(re.findall(r'(\w+) "([^"]+)"',u[8]))
            z[int(u[4])].add(a.get('gene_name',a['gene_id']))
    files=out.parent/'drug_repurposing'/'ethosuximide_20261123'/'results'/'raw_inputs.sha256'
    h=[]
    for i in [0,1]:
        fn,=d.glob(f'GSM359095{i}*.bed.gz')
        with fn.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest() in files.read_text()
        c=Counter()
        with gzip.open(fn,'rb')as f:
            for row in f:
                if not row.startswith(b'chr9\t'):continue
                _,_,x,_,_,s=row.rstrip().split(b'\t')
                if s!=b'-':continue
                x=int(x)
                if any(abs(x-i)<=500 for i in t):c[x]+=1
        h.append(c)
    with open('offsets.tsv','w')as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow('pos1 coding_TSS relative_offset nearest_start gene control KD'.split())
        for x in sorted(set(h[0])|set(h[1])):
            a=min(t,key=lambda p:(abs(x-p),p))
            b=min(z,key=lambda p:(abs(x-p),p))
            w.writerow([x,a,a-x,b,','.join(sorted(z[b])),*[c[x] for c in h]])
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
