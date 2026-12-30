"""One sequential request per public WiBR3 library. Resume interrupted downloads. Verify before use."""
from pathlib import Path
import csv,sys,hashlib,subprocess,shutil,datetime
def md5(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'md5').hexdigest()
def download(d):
    d.mkdir(exist_ok=True,parents=True)
    with Path(__file__).with_name('PRJNA657175.tsv').open() as f:
        rows=sorted(csv.DictReader(f,delimiter='\t'),key=lambda r:r['run_accession'])
    assert [r['run_accession'] for r in rows]==['SRR1245354'+str(i) for i in range(6)]
    for i,r in enumerate(rows):
        assert r['library_layout']=='SINGLE'
        assert r['sample_title']=='Cerebral Organoids '+(('untreated '+str(i+1)) if i<2 else 'KO/WWOX '+str(i-1))
        url=r['fastq_ftp']
        assert url.startswith('ftp.sra.ebi.ac.uk/vol1/fastq/')
        out=d/(r['run_accession']+'.fastq.gz')
        assert url.endswith('/'+out.name)
        if not out.exists() or out.stat().st_size<int(r['fastq_bytes']):
            if shutil.disk_usage(d).free < 8*2**30+int(r['fastq_bytes'])-(out.stat().st_size if out.exists() else 0):raise OSError('low space')
            subprocess.run(['curl','-fsS','--connect-timeout','30','--speed-time','180','--speed-limit','4096','--retry','3','-C','-','-o',str(out),'https://'+url],check=True)
        assert out.stat().st_size==int(r['fastq_bytes']) and md5(out)==r['fastq_md5']
        print(datetime.datetime.now(datetime.timezone.utc),out.name,'verified',flush=True)
if __name__=='__main__':download(Path(sys.argv[1]))
