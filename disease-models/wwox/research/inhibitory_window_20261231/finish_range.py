"""Complete a partial transfer by bounded HTTP ranges. Recheck full file, not just the tail."""
import csv,sys,requests,time
from pathlib import Path
from resume import fetch,now
def complete(folder,table,run,mate=2):
    assert mate in (1,2)
    t=next(r for r in csv.DictReader(table.open(),delimiter='\t') if r['run_accession']==run)
    f=folder/(run+f'_{mate}.fastq.partial')
    target=int(t['fastq_bytes'].split(';')[mate-1])
    url='https://'+t['fastq_ftp'].split(';')[mate-1]
    assert url.startswith('https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR218/') and url.endswith('/'+run+'/'+run+f'_{mate}.fastq.gz')
    if not (folder/(run+('.r2.counts' if mate==2 else '.counts'))).exists() and f.exists():
        while f.stat().st_size<target:
            start=f.stat().st_size
            end=min(start+48*1024**2,target)
            for attempt in range(3):
                try:
                    r=requests.get(url,headers={'Range':f'bytes={start}-{end-1}','Accept-Encoding':'identity'},timeout=100)
                    r.raise_for_status()
                    assert r.status_code==206 and r.headers['Content-Range']==f'bytes {start}-{end-1}/{target}' and len(r.content)==end-start
                    with f.open('ab') as h:h.write(r.content)
                    print(now(),run,'range',start,end,flush=True)
                    break
                except requests.RequestException:
                    if attempt==2:raise
                    time.sleep(3)
    fetch(t,folder,'both',mate=mate)
if __name__=='__main__':complete(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3])
