"""Disk-light equivalent of acquire.py, no persistent FASTQ. Check byte size, checksum and counts before accepting."""
import csv,datetime
def now():
 return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
def chosen(table):
 with open(table) as h:return list(csv.DictReader(h,delimiter='\t'))
import sys,hashlib,time,requests,subprocess
from pathlib import Path
def run(d,t):
 acc=t['run_accession']
 dest=d/(acc+'.r2.counts')
 n=int(t['read_count'])
 assert t['library_layout']=='PAIRED' and int(t['base_count'])==202*n
 sig=['TOTAL',str(n),str(n*101)]
 if dest.exists():
    assert dest.read_text().splitlines()[0].split()[:3]==sig
    return
 assert not list(d.glob(acc+'_2*'))
 expected=int(t['fastq_bytes'].split(';')[1]); token=t['fastq_md5'].split(';')[1]
 u='https://'+t['fastq_ftp'].split(';')[1]
 assert u.startswith('https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR218/') and u.endswith('/'+acc+'/'+acc+'_2.fastq.gz')
 tmp=d/(acc+'.stream')
 pos=0;h=hashlib.md5()
 with tmp.open('w')as f,subprocess.Popen([d/'scan','scan',d/'combined.tsv','/dev/stdin'],stdin=subprocess.PIPE,stdout=f)as proc:
    try:
        for i in range(10):
            print(now(),acc,'stream',pos,expected,flush=True)
            try:
                with requests.get(u,headers={'Range':f'bytes={pos}-','Accept-Encoding':'identity'},stream=True,timeout=140)as r:
                    assert (r.status_code==200 and pos==0)or(r.status_code==206 and r.headers['Content-Range']==f'bytes {pos}-{expected-1}/{expected}')
                    for chunk in r.raw.stream(2**19,decode_content=False):
                        written=proc.stdin.write(chunk)
                        assert len(chunk)==written
                        h.update(chunk);pos+=written
            except (requests.RequestException, OSError,requests.packages.urllib3.exceptions.HTTPError) as e:
                if isinstance(e,BrokenPipeError):raise
                print(now(),type(e).__name__,flush=True)
            if pos==expected:break
            time.sleep(2)
        assert pos==expected and h.hexdigest()==token
        proc.stdin.close()
        assert proc.wait()==0
    except BaseException:
        proc.kill()
        raise
 assert tmp.read_text().splitlines()[0].split()[:3]==sig
 tmp.replace(dest);print(now(),acc,'verified aggregate',flush=True)
if __name__=='__main__':
 d=Path(sys.argv[1]).resolve()
 for t in chosen(sys.argv[2]):
    if len(sys.argv)>3 and t['run_accession'] not in sys.argv[3:]:continue
    try: run(d,t)
    except Exception as e: print(now(),t['run_accession'],'failed',repr(e),flush=True)
