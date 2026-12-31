"""One ENA project. R2 recovery path. Use separate folder for R2. Write verified aggregate public mouse observations only into scratch.
python3 -Bu resume.py DIR public_hpc.tsv [SRR...]
"""
from pathlib import Path
import datetime,subprocess,csv,hashlib,shutil,os,sys,requests,time
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
def fetch(t,d,action,mate=1):
 assert mate in (1,2)
 acc=t['run_accession']
 n=int(t['read_count'])
 assert t['library_layout']=='PAIRED' and int(t['base_count'])==202*n
 path=d/(acc+(''if mate==1 else '.r2')+'.counts')
 dest=d/(acc+f'_{mate}.fastq.gz')
 u='https://'+t['fastq_ftp'].split(';')[mate-1]
 assert u.startswith('https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR218/') and u.endswith('/'+acc+'/'+dest.name)
 expected=int(t['fastq_bytes'].split(';')[mate-1]); token=t['fastq_md5'].split(';')[mate-1]
 sig=['TOTAL',str(n),str(n*101)]
 if path.exists():
    assert path.read_text().splitlines()[0].split()[:3]==sig
    return
 if action=='fetch' and dest.exists():return
 start=dest.with_suffix('.partial')
 fresh=not dest.exists()
 if fresh and action!='scan':
    if shutil.disk_usage(d).free<2*2**30+expected-(start.stat().st_size if start.exists() else 0):raise OSError('low space')
    for retry in range(3):
        last=start.stat().st_size if start.exists() else 0
        print(now(),acc,'read',mate,last,expected,flush=True)
        if last==expected:break
        assert last<expected
        r=subprocess.run(['curl','-fsSL','--connect-timeout','45','--speed-time','120','--speed-limit','4096','--max-time','1300','-C','-','-o',str(start),u])
        if r.returncode==0:break
        if retry>=3 and (not start.exists() or last==start.stat().st_size):r.check_returncode()
        time.sleep(2)
    assert start.stat().st_size==expected
    with start.open('rb') as src:assert hashlib.file_digest(src,'md5').hexdigest()==token
    os.link(start,dest);start.unlink()
    print(now(),acc,'verified file',flush=True)
    if action=='fetch':return
 else:
    assert dest.stat().st_size==expected
    with dest.open('rb') as src:assert hashlib.file_digest(src,'md5').hexdigest()==token
 tmp=path.with_suffix('.counting')
 with tmp.open('w')as f:subprocess.run([d/'scan','scan',d/'combined.tsv',dest],stdout=f,check=True)
 assert tmp.read_text().splitlines()[0].split()[:3]==sig
 tmp.replace(path)
 dest.unlink()
 print(now(),acc,'verified aggregate',flush=True)
if __name__=='__main__':
 d=Path(sys.argv[1]).resolve()
 for t in csv.DictReader(open(sys.argv[2]),delimiter='\t'):
    if len(sys.argv)>3 and t['run_accession'] not in sys.argv[3:]:continue
    fetch(t,d,'both',mate=2)
