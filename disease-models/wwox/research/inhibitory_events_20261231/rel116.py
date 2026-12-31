"""Exact within-locus compatibility on two pinned cDNA references, no liftover inferred."""
from choices import out,rows
from ordinals import save
from pathlib import Path
import gzip,csv,re,sys,hashlib
from collections import defaultdict,Counter
def reference(d,new=False):
    for line in ((out/'ref116.sha256')if new else (out.parent/'inhibitory_window_20261231'/'bulk.sha256')).read_text().splitlines():
        h,f=line.split();assert hashlib.sha256((d/f).read_bytes()).hexdigest()==h
    paths=defaultdict(list)
    t='39' if new else '38'
    with gzip.open(next(d.glob(f'Mus*GRCm{t}*gtf.gz')),'rt')as f:
        for l in f:
            if 'gene_name "Gabbr1"'not in l:continue
            u=l.strip().split('\t')
            if u[2]!='CDS':continue
            attr=dict(re.findall(r'(\w+) "([^"]+)"',u[8]))
            k=attr['transcript_id']+'.'+attr['transcript_version']
            paths[k].append((int(u[3]),int(u[4])))
    dna=defaultdict(str)
    with gzip.open(next(d.glob(f'Mus*GRCm{t}*cdna*.gz')),'rt')as f:
        for l in f:
            if l.startswith('>'):k=l[1:].split()[0]if 'gene_symbol:Gabbr1 'in l else None
            elif k:dna[k]+=l.strip()
    labels={k:sum(b-a+1 for a,b in paths[k])for k in dna}
    return dna,labels
def sets(ref,n):
    own=defaultdict(set)
    rc=str.maketrans('ACGT','TGCA')
    for k,s in ref.items():
        for i in range(len(s)-n+1):
            w=s[i:i+n]
            own[w].add(k);own[w.translate(rc)[::-1]].add(k)
    return own
def run(ref,other):
    old,l=reference(ref);new,m=reference(other,True)
    versions={k.partition('.')[0]:k for k in new}
    changes=[];compat=[];audit=[]
    for accession in ['GSE158681','GSE158682']:
        with gzip.open(next(ref.glob(accession+'*gz')),'rt')as f:
            sizes={r['Name']:int(r['Length'])for r in csv.DictReader(f,delimiter='\t') if r['Name']in old}
        for k,w in sorted(old.items()):audit.append([accession,k,len(w),sizes.get(k,'NA'),int(len(w)==sizes.get(k))])
    for k,w in sorted(old.items()):
        h=versions.get(k.partition('.')[0])
        b=new[h].find(w)if h else -1
        changes.append([k,l[k],len(w),h or 'NA',m.get(h,0),len(new[h])if h else 'NA',b,len(new[h])-b-len(w)if b>=0 else 'NA'])
    for n in [31,50,75]:
        a=sets(old,n);b=sets(new,n)
        for k,w in sorted(old.items()):
            if l[k]not in [2880,2532,687]:continue
            for window,idc in [('full',range(len(w)+1-n)),('last1000',range(len(w)+1-n-1000,len(w)+1-n))]:
                z=[w[i:i+n]for i in idc if len(a[w[i:i+n]])==1]
                def classes(t):return {m[j]for j in b[t]}
                compat.append([n,k,window,len(z),sum(not b[t]for t in z),sum(len(b[t])==1 for t in z),sum(classes(t)=={l[k]}for t in z),sum(2532 in classes(t) and 2880 in classes(t)for t in z)])
    save('GB_reference.tsv','old nt_CDS old_size new new_CDS new_size extra5 extra3',changes)
    save('GB_compat.tsv','len model window old_unique absent unique_same_locus same_size_only shared_long',compat)
    save('GB_lengths.tsv','series model old tabulated equal',audit)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
