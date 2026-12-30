"""Paired sensitivity on matched sets of reads. Original total input used for CPM."""
from pathlib import Path
import subprocess,sys,csv,json,re,os
from settings import design
def run(parent,out,order):
    d=parent/'restricted'
    d.mkdir(exist_ok=True)
    words=d/'targets.txt'
    if not words.exists():
        seq=set()
        for prefix in ('ext_compete','ext_short'):
            keep=False
            for line in (parent/prefix/'panel.fa').open():
                if line.startswith('>'):
                    if keep:seq.add(s)
                    s=''
                    keep=bool(re.search(r' gene_symbol:(SLC4A8|SLC4A10|LocalCompetitor)( |$)',line.strip()))
                elif keep:s+=line.strip()
            if keep:seq.add(s)
        assert len(seq)>3
        tmp=words.with_suffix('.'+str(os.getpid()))
        tmp.write_text('\n'.join(sorted(seq))+'\n')
        tmp.replace(words)
    samples=sorted(csv.DictReader((out/'PRJNA657175.tsv').open(),delimiter='\t'),key=lambda r:r['run_accession'])
    for n in order:
        row=samples[int(n)]
        acc=row['run_accession']
        fq=acc+'.fastq'
        result=d/(acc+'.txt')
        if not result.exists():
            log=subprocess.check_output([parent/'subset',words,parent/'reads'/(fq+'.gz'),d/fq],text=True)
            assert int(log.split()[0])==int(row['read_count'])
            result.write_text(log)
            print(acc,log.strip(),flush=True)
        for k in ('ext_short','ext_compete'):
            q=d/k/acc
            if (q/'valid').exists():
                if design(q)[2:4] != (200, 50):
                    raise ValueError(f'stale quantification in {q}')
                continue
            q.mkdir(exist_ok=True,parents=True)
            assert '0.48.0' in subprocess.check_output(['kallisto','version'],text=True)
            with (q/'log').open('w') as err:
                subprocess.run(['kallisto','quant','--single','--plaintext','-i',parent/k/'tx.idx','-l','200','-s','50','-t','1','-o',q,'--rf-stranded',d/fq],stderr=err,check=True)
            assert json.loads((q/'run_info.json').read_text())['n_processed']==int(result.read_text().split()[1])
            (q/'valid').touch()
            print(acc,k,flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3])
