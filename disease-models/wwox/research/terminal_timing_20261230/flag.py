"""Direct string audit on both public first mates of a flagged sample. No read identifiers exported."""
from pathlib import Path
import gzip,sys,hashlib
from collections import Counter
from links import read,save
from reference import prefix
base=Path(__file__).parent
def rc(s):return s.translate(bytes.maketrans(b'ACGT',b'TGCA'))[::-1]
def run(d,f,o):
 with gzip.open(d/(prefix+'cdna.all.fa.gz'),'rt')as h:
    seq='';on=False
    for l in h:
        if l.startswith('>'):
            if on:break
            on=l[1:].split()[0]=='ENSMUST00000004756.13'
        elif on:seq+=l.strip()
 z=seq[224:289].encode()
 assert z[31:34]==b'CCG' and len(z)==65
 signatures=[]
 for label,codon in [('WT',b'CCG'),('P47T',b'ACC')]:
    v=z[:31]+codon+z[34:]
    signatures.append((label,v[17:48],v))
 rows=[]
 for t in read(base/'public_hpc.tsv'):
    if t['experiment_accession']!='SRX17879007':continue
    k=t['run_accession']
    path=f/(k+'_1.fastq.gz')
    assert path.stat().st_size==int(t['fastq_bytes'].split(';')[0])
    with path.open('rb') as raw:assert hashlib.file_digest(raw,'md5').hexdigest()==t['fastq_md5'].split(';')[0]
    c=Counter();starts=Counter()
    carry=b'';lines=0
    with gzip.open(path,'rb')as raw:
        while body:=raw.read(1024*1024):
            chunk=carry+body
            p=chunk.rfind(b'\n')
            n=chunk.count(b'\n')
            for _ in range(n%4):p=chunk.rfind(b'\n',0,p)
            block,carry=chunk[:p+1],chunk[p+1:]
            lines+=n-n%4
            if any(w in block or rc(w)in block for _,w,_ in signatures):
                l=block.splitlines()
                for j in range(1,len(l),4):
                    for tag,word,full in signatures:
                        u=l[j];q=l[j+2]
                        if word not in u and rc(word)not in u:continue
                        if word not in u:u=rc(u);q=q[::-1]
                        i=u.index(word);assert len(u)==101 and len(q)==101
                        starts[tag,i]+=1
                        c[tag,'hit']+=1
                        c[tag,'q20']+=min(q[i:i+31])>=53
                        c[tag,'q30_codon']+=min(q[i+14:i+17])>=63
                        c[tag,'full']+=full in u
                        a=min(i,17);b=min(len(u)-i-31,17)
                        c[tag,'supported']+=u[i-a:i+31+b]==full[17-a:48+b] and a+b>=14
    assert lines==4*int(t['read_count']) and not carry
    for tag in ('WT','P47T'):
        vals=[v for (x,i),v in starts.items()if x==tag]
        rows.append([k,tag,*[c[tag,j] for j in ['hit','q20','q30_codon','full','supported']],len(vals),max(vals,default=0)])
 save(o/'flag.tsv','srr allele n q20 codon_q30 entire_exon exact_ge45 offsets max_at_offset',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
