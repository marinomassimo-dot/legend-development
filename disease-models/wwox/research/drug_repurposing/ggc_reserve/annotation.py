"""Public transcript model audit. No assignment of RNA reads to protein."""
from pathlib import Path
import gzip,sys,csv,re,hashlib
from collections import defaultdict
base=Path(sys.argv[1])
def fasta(f):
    seq=[]
    h=None
    for line in f:
        if line.startswith('>'):
            if h: yield h,''.join(seq)
            seq=[]
            h=line[1:].strip()
        else:seq.append(line.strip())
    if h:yield h,''.join(seq)
def attr(h,k):
    m=re.search(r'\b'+k+r':(\S+)',h)
    return m[1] if m else None
def table(file,h,rows):
    with open(file,'w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(h.split())
        w.writerows(rows)
if __name__=='__main__':
    genes=set(Path('panel.txt').read_text().split())
    ref={g:next(fasta(open(base/f)))[1] for g,f in [('GSS','GSSref.fa'),('GPX1','GPXref.fa')]}
    hashes=['mouse92.fa.gz','h99.cdna.gz','h99.pep.gz','h99.gtf.gz','GSSref.fa','GPXref.fa','human110.fa.gz']
    table('sources.tsv','name sha256',[(f,hashlib.sha256((base/f).read_bytes()).hexdigest()) for f in hashes])
    prot={}
    with gzip.open(base/'h99.pep.gz','rt') as f:
        for h,s in fasta(f):
            if attr(h,'gene_symbol') in genes:prot[attr(h,'transcript')]=(h.split()[0],s)
    exons=defaultdict(list)
    names={}
    with gzip.open(base/'h99.gtf.gz','rt') as f:
        for row in f:
            if '\texon\t' not in row:continue
            g=re.search(r'gene_name "(.*?)";',row)
            if not g or g[1] not in genes:continue
            a=dict(re.findall(r'(\w+) "([^"]+)"',row))
            k=a['transcript_id']+'.'+a['transcript_version']
            c=row.split('\t')
            exons[k].append((int(a['exon_number']),int(c[3]),int(c[4])))
            names[k]=a.get('transcript_name','NA')
    rows=[]
    for h,s in fasta(open(base/'targets.fa')):
        k=h.split()[0]
        g=attr(h,'gene_symbol')
        p,pep=prot.get(k,('',''))
        ex=sorted(exons[k])
        if not ex and ":CHR_" in h:continue
        sizes=[b-a+1 for _,a,b in ex]
        assert sum(sizes)==len(s),(k,len(s),sum(sizes))
        rows.append((g,names[k],k,attr(h,'transcript_biotype'),len(s),p,len(pep),int(pep==ref[g]) if g in ref else '',','.join(map(str,sizes)),','.join(str(a)+'-'+str(b) for _,a,b in ex)))
    table('models.tsv','gene label transcript type nt protein aa exact exon_lengths exons_grch38',sorted(rows))
    for k in sorted(ref):print(k,len(ref[k]),[r[:3] for r in rows if r[0]==k and r[7]==1])
