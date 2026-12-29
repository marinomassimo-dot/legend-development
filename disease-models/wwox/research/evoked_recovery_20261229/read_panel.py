"""Public cell-line run QC and splice read counts. Optional --follow accepts obtain_reads.py log."""
import csv, subprocess, sys, time, hashlib
from pathlib import Path
def run(d,follow=None):
    rows=sorted(csv.DictReader(Path(__file__).with_name('PRJNA657175.tsv').open(),delimiter='\t'),key=lambda r:r['run_accession'])
    markers=(d/'accepted.tsv').read_text().splitlines()
    for label,flag in [('cds',(':1:0',':1:1')),('strict',(':1:1',))]:
        (d/(label+'.tsv')).write_text(''.join(i+'\n' for i in markers if i.split()[0].endswith(flag)))
    for r in rows:
        acc=r['run_accession']
        fq=acc+'.fastq.gz'
        if follow:
            end=time.monotonic()+5400
            while fq+' verified' not in follow.read_text():
                if time.monotonic()>end:raise TimeoutError(fq)
                time.sleep(20)
        with (d/fq).open('rb') as f:assert hashlib.file_digest(f,'md5').hexdigest()==r['fastq_md5']
        for label in ('accepted','cds','strict'):
            dest=d/(acc+'.'+label+'.counts')
            res=subprocess.check_output([d/'scan','scan',d/(label+'.tsv'),d/fq],text=True)
            head,reads,bases,mixed=res.splitlines()[0].split()
            assert (head,reads,bases)==('TOTAL',r['read_count'],r['base_count'])
            print(acc,label,reads,bases,mixed,flush=True)
            dest.write_text(res)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
