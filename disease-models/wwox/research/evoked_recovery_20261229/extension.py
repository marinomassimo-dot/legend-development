"""Add public short transcript and optional genomic competitor. No translational inference."""
import gzip
from terminal_reads import fasta,Path,sys
from targets import genes
extra=set('SLC38A1 SLC38A2 SLC38A3 SLC38A5 GLS GLUL SLC6A1 SLC6A11 ABAT ALDH5A1 GABRB2 GABRB3 CA2 CA4 CA5A CA5B CA9 CA12 CA13 CA8 ATP6V1A ATP6V0A1 ATP6V0C ATP6V1B2 ATP6V1G2 SLC9A6 SLC9A9'.split())
def make(d,cache,mode):
    fasta(cache)
    a=''.join((cache/'NM_004858.2.fa').read_text().splitlines()[1:])
    b=(cache/'region.txt').read_text()
    assert mode in ('short','compete')
    data=[('NM_004858.2','SLC4A8','protein_coding',a)]
    if mode=='compete':
        data.append(('hg38_12_51497005_51504148','LocalCompetitor','unspliced',b[7004:14148]))
    d.mkdir(exist_ok=True,parents=True)
    (d/'genes').write_text(' '.join(sorted(genes|extra|{r[1] for r in data}))+'\n')
    with gzip.open(d/'add.fa.gz','wt') as f:
        for acc,g,k,s in data:
            print('>'+acc,'gene_symbol:'+g,'transcript_biotype:'+k,file=f)
            for i in range(0,len(s),70):print(s[i:i+70],file=f)
if __name__=='__main__':make(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3])
