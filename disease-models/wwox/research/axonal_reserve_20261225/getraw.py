import hashlib,subprocess,re,time,shutil
from pathlib import Path
def download(rec,folder):
 run=rec['run_accession']
 assert re.fullmatch('SRR1245354[0-5]',run)
 url=rec['fastq_ftp']
 assert re.fullmatch(r'ftp\.sra\.ebi\.ac\.uk/vol1/fastq/SRR124/04[0-5]/'+run+'/'+run+r'\.fastq\.gz',url)
 size=int(rec['fastq_bytes'])
 assert size < 2500000000 and rec['library_layout']=='SINGLE'
 folder.mkdir(exist_ok=True,parents=True)
 dest=folder/(run+'.fastq.gz')
 start=time.monotonic()
 for step in range(20):
  if not dest.exists() or dest.stat().st_size<size:
   if shutil.disk_usage(folder).free < size+2000000000:
    raise IOError('Check space before downloading')
   rc=subprocess.run(['curl','-fsSL','--connect-timeout','20','--speed-time','90','--speed-limit','4096','-C','-','-o',str(dest),'https://'+url])
   if rc.returncode: print(run,'transfer interrupted',rc.returncode,flush=True)
  if dest.exists() and dest.stat().st_size==size:
   with dest.open('rb') as f:md5=hashlib.file_digest(f,'md5').hexdigest()
   if md5!=rec['fastq_md5']:raise ValueError(run+' integrity error')
   print(run,round(time.monotonic()-start,1),'s',size,'verified',flush=True)
   return dest
 raise RuntimeError(run+' incomplete')
