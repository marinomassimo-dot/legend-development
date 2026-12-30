"""Centered paths using Ensembl release 113 and public hESC organoid reads. No sequence output in the report."""
from pathlib import Path
import collections,subprocess,re,gzip,sys,csv,shutil,hashlib,datetime
from readcheck import src,targets,now
def build(d):
    tx=collections.defaultdict(list)
    with gzip.open(d/'Homo_sapiens.GRCh38.113.gtf.gz','rt') as f:
        for l in f:
            if '\tCDS\t' not in l or 'transcript_biotype "protein_coding"' not in l:continue
            u=l.split('\t')
            if u[0] not in targets.chrom:continue
            g=re.search(r'gene_name "([^"]+)',u[8])
            if not g or ':' in g[1] or ' ' in g[1]:continue
            k=(g[1],u[0],u[6],re.search(r'transcript_id "([^"]+)',u[8])[1])
            tx[k].append(tuple(map(int,u[3:5])))
    links=set()
    possible=collections.defaultdict(set)
    for (g,ch,s,t),blocks in tx.items():
        b=sorted(blocks)
        for i,((a,l),(r,v)) in enumerate(zip(b,b[1:])):
            if l-a>=15 and v-r>=15:links.add((g,ch,s,l,r))
            if i+2<len(b) and v-r+1 in range(3,22,3) and l-a>=15 and b[i+2][1]-b[i+2][0]>=15:
                possible[g,ch,s,l,b[i+2][0]].add((r,v))
    eligible={k:next(iter(v)) for k,v in possible.items() if k in links and len(v)==1}
    del tx,links,possible
    print(now(),'candidate microexons',len(eligible),flush=True)
    signatures={}
    def add(ch,sequence):
        for (g,c,s,l,r),(a,b) in eligible.items():
            if c!=ch:continue
            name=f'{g}:{c}:{l}:{a}:{b}:{r}:{s}'
            n=(31-(b-a+1))//2
            seq=sequence[l-n:l]+sequence[a-1:b]+sequence[r-1:r-1+31-n-(b-a+1)]
            signatures[name+':in']=seq
            signatures[name+':out']=sequence[l-15:l]+sequence[r-1:r-1+16]
        if ch=='17':
            for end,t in [(42477639,'in'),(42477660,'out')]:
                signatures['ATP6V0A1:17:42470218:42477639:42477659:42477660:N:'+t]=sequence[42470218-15:42470218]+sequence[end-1:end+15]
    with gzip.open(d/'Homo_sapiens.GRCh38.dna.primary_assembly.fa.gz','rb') as f:
        ch=None
        seq=bytearray()
        for row in f:
            if row.startswith(b'>'):
                if ch in targets.chrom:add(ch,seq.decode().upper())
                ch=row.split()[0][1:].decode()
                seq=bytearray()
            elif ch in targets.chrom:seq.extend(row.strip())
        if ch in targets.chrom:add(ch,seq.decode().upper())
    with (d/'short_tags.tsv').open('w') as f:
        for k,v in sorted(signatures.items()):
            assert len(v)==31
            if set(v)<=set('ACGT'):print(k,v,sep='\t',file=f)
    with (d/'short_filter.tsv').open('w') as f:
        subprocess.run([d/'scan','filter',d/'short_tags.tsv',d/'Homo_sapiens.GRCh38.cdna.all.fa.gz',d/'Homo_sapiens.GRCh38.ncrna.fa.gz',d/'Homo_sapiens.GRCh38.dna.primary_assembly.fa.gz'],check=True,stdout=f)
    retained={x.split()[0] for x in (d/'short_filter.tsv').read_text().splitlines()}
    with (d/'short.tsv').open('w') as f:
        for k in sorted(retained):
            name=k.rsplit(':',1)[0]
            if {name+':in',name+':out'}<=retained:print(k,signatures[k],sep='\t',file=f)
    assert 'ATP6V0A1:17:42507627:42508572:42508589:42513861:+:in' in retained
    print(now(),'paired markers',len((d/'short.tsv').read_text().splitlines())//2,flush=True)

if __name__=='__main__':
    from readcheck import run
    d=Path(sys.argv[1]).resolve()
    if sys.argv[2]=='build':build(d)
    elif sys.argv[2]=='scan':
        p=Path(__file__).with_name('short.sha256')
        if p.exists():subprocess.run(['sha256sum','-c',p],cwd=d,check=True)
        run(d,('short',))
    else:raise ValueError('use build or scan')
