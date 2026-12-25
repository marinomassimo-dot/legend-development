"""Audit the download subset and the acquisition boundary. No read mapping."""
import csv,sys,gzip,hashlib,collections,concurrent.futures,glob
from pathlib import Path
src,out=map(Path,sys.argv[1:])
rows=list(csv.DictReader(open(src/'ENA'),delimiter='\t'))
raw=sum(int(n) for row in rows for n in row['submitted_bytes'].split(';'))
assert len(set(l['run_accession']for l in rows))==len(rows)==627
print('ENA submitted',len(rows),raw,collections.Counter(l['sample_title'].split('_')[0] for l in rows))
assert raw==1438375513607
def check(t):
    k,name,uri,md,n=t
    f=src/(k+'_'+Path(uri).name)
    digest=hashlib.md5()
    with f.open('rb') as r:
        for chunk in iter(lambda:r.read(2**20),b''):digest.update(chunk)
    assert digest.hexdigest()==md and f.stat().st_size==int(n)
    lines=0
    with gzip.open(f,'rb') as r:
        for chunk in iter(lambda:r.read(2**20),b''):lines+=chunk.count(b'\n')
    assert lines>0 and lines%4==0
    return [k,name,uri,md,n,lines//4]
jobs=[]
for row in rows:
    acc=row['run_accession']
    if int(acc[3:]) in [*range(15695059,15695063),*range(15695223,15695227)]:
        assert '_Chr3-46Mb_APH_1st_rep' in row['sample_title']
        for info in zip(*[row['submitted_'+k].split(';') for k in ('ftp','md5','bytes')],strict=True):
            jobs.append((acc,row['sample_title'],*info))
with concurrent.futures.ThreadPoolExecutor(4) as pool:
    checked=list(pool.map(check,sorted(jobs)))
assert len(checked)==16 and all(x[0]==y[0] and x[-1]==y[-1] for x,y in zip(checked[::2],checked[1::2]))
with (out/'ena_subset.tsv').open('w')as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('run sample file md5 bytes reads'.split());w.writerows(checked)
print('Verified bytes / pairs',sum(int(r[4])for r in checked),sum(r[-1]for r in checked[::2]))
