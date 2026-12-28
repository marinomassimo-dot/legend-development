"""Public cell line sequencing only. One local SRA scratch file at a time.
Supply bin/cache directory, scratch directory and run IDs from runs.tsv.
"""
import csv,hashlib,shutil,subprocess,sys,time,json
from pathlib import Path
src,tmp=map(Path,sys.argv[1:3])
def log(*a):print(time.strftime('%H:%M:%S', time.gmtime()),*a,flush=True)
def digest(p):
    with open(p,'rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
r={row['run_accession']:row for row in csv.DictReader(open('runs.tsv'),delimiter='\t')}
for key in sys.argv[3:]:
    assert key in r
    url='https://sra-pub-run-odp.s3.amazonaws.com/sra/'+key+'/'+key
    dst=tmp/(key+'.sra')
    saved=src/(key+'.candidates.gz')
    receipt=src/(key+'.checked.json')
    if receipt.exists() and saved.exists() and digest(saved)==json.loads(receipt.read_text())['subset']:continue
    for attempt in range(12):
        size=int(subprocess.check_output(['curl','-sSfIL','--retry','3',url]).decode().lower().split('content-length: ')[-1].splitlines()[0])
        have=dst.stat().st_size if dst.exists() else 0
        if have==size:break
        assert have<size and shutil.disk_usage(tmp).free>size-have+400000000
        log(key,'fetch',have,size)
        subprocess.run(['curl','-fsSL','-C','-','--max-time','420','--speed-time','30','--speed-limit','10000',url,'-o',dst])
    assert dst.stat().st_size==size
    with open(src/(key+'.validate'),'w') as f:
        subprocess.run([src/'vdb-validate',dst],check=True,stdout=f,stderr=f)
    log(key,'validated')
    totals=[0,0]
    partfiles=[]
    chunk=3000000
    filehash=digest(dst)
    for begin in range(1,int(r[key]['read_count'])+1,chunk):
        end=min(begin+chunk-1,int(r[key]['read_count']))
        piece=src/(key+'.'+str(begin)+'.part.gz')
        check=piece.with_suffix('.ok')
        if not (piece.exists() and check.exists() and check.read_text().split()[0:2]==[filehash,digest(piece)]):
            with subprocess.Popen([src/'vdb-dump','-f','fastq','-R',f'{begin}-{end}',dst],stdout=subprocess.PIPE) as runner:
                t=subprocess.check_output([src/'scan',src/'targets.fa',piece],stdin=runner.stdout).split()
                assert runner.wait()==0 and int(t[0])==end-begin+1
            check.write_text(f"{filehash} {digest(piece)} {int(t[0])} {int(t[1])}")
        t=check.read_text().split()
        totals[0]+=int(t[2])
        totals[1]+=int(t[3])
        partfiles.append(piece)
        log(key,end,'processed')
    with open(saved,'wb') as out:
        for piece in partfiles:
            with open(piece,'rb') as f:shutil.copyfileobj(f,out)
    t=totals
    assert int(t[0])==int(r[key]['read_count']) and 86*int(t[0])==int(r[key]['base_count'])
    meta=dict(id=key,url=url,sra_bytes=size,sha256=digest(dst),reads=int(t[0]),panel=int(t[1]),subset=digest(saved))
    receipt.write_text(json.dumps(meta)+'\n')
    log(key,'matched',meta['panel'],meta['reads'])
    if tmp.name=='sci_ggc_reserve' and dst.name==key+'.sra' and digest(dst)==meta['sha256']:dst.unlink()
    for piece in partfiles:
        if piece.is_file() and piece.name.startswith(key+'.') and piece.name.endswith('.part.gz'):
            piece.unlink()
