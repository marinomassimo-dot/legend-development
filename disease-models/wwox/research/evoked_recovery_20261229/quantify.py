"""Public WIbr3 model. Serial per-setting cross-method challenge.
Use Kallisto 0.48.0 index from decoys.cpp output (k=31).
Run with PATH containing kallisto, inputs as in read_panel.py and an optional obtain_reads.py log.
"""
from pathlib import Path
import csv, subprocess, sys, hashlib, json, shutil, datetime, os
def run(reads,out,follow=None):
    rows=sorted(csv.DictReader(Path(__file__).with_name('PRJNA657175.tsv').open(),delimiter='\t'),key=lambda r:r['run_accession'])
    assert '0.48.0' in subprocess.check_output(['kallisto','version'],text=True)
    for r in rows:
        acc=r['run_accession']
        fq=acc+'.fastq.gz'
        if os.getenv('ONLY_RUN') and acc!=os.getenv('ONLY_RUN'):continue
        if follow and fq+' verified' not in follow.read_text():break
        if all((out/acc/z/'valid').is_file() for z in ('raw','crop','short','long','both')):continue
        with (reads/fq).open('rb') as f:assert hashlib.file_digest(f,'md5').hexdigest()==r['fastq_md5']
        for setting,width,rf,length in [('raw',86,True,200),('crop',75,True,200),('short',75,True,140),('long',75,True,300),('both',75,False,200)]:
            if os.getenv('ONLY_SETTING') and setting!=os.getenv('ONLY_SETTING'):continue
            if (out/acc/setting/'valid').is_file():continue
            if shutil.disk_usage(out).free<5*2**30:raise OSError('low space')
            result=out/acc/setting
            result.mkdir(parents=True,exist_ok=True)
            meta=result/'run_info.json'
            if not (meta.exists() and (result/'abundance.tsv').exists() and (result/'valid').is_file()):
                cmd=['kallisto','quant','--single','--plaintext','-i',out/'tx.idx','-l',str(length),'-s',str(length//4),'-t',os.getenv('THREADS','2'),'-o',result]
                if rf:cmd.append('--rf-stranded')
                with (result/'log').open('w') as log:
                    if width==86:subprocess.run(cmd+[reads/fq],check=True,stderr=log)
                    else:
                        # Keep only first 75 bases and matching quality, using FASTQ with a single line per sequence.
                        with subprocess.Popen(['gzip','-cd',reads/fq],stdout=subprocess.PIPE) as unzip:
                            with subprocess.Popen(['cut','-b','1-75'],stdin=unzip.stdout,stdout=subprocess.PIPE) as cut:
                                unzip.stdout.close()
                                subprocess.run(cmd+['/dev/stdin'],stdin=cut.stdout,check=True,stderr=log)
                                cut.stdout.close()
                                assert cut.wait()==0 and unzip.wait()==0
            data=json.loads(meta.read_text())
            assert data['n_processed']==int(r['read_count']) and data['n_pseudoaligned']>0
            print(datetime.datetime.now(datetime.timezone.utc),acc,setting,data['n_processed'],data['n_pseudoaligned'],flush=True)
            (result/'valid').touch()
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
