import concurrent.futures as cf,requests,gzip,os,time,pathlib
def get(u):
 f=u.split('/')[-1]; part=f+'.part'
 if os.path.exists(f):return
 for i in range(10):
  try:
   n=os.stat(part).st_size if os.path.exists(part) else 0
   with requests.get(u,headers={'Range':f'bytes={n}-'} if n else {},stream=True,timeout=45) as r:
    r.raise_for_status()
    if r.status_code==200:n=0
    if n:assert r.headers['Content-Range'].startswith(f'bytes {n}-')
    t=time.time()
    with open(part,'ab' if n else 'wb') as o:
     for block in r.iter_content(2**16):
      o.write(block)
      if time.time()-t>90 and o.tell()-n<1024*1024: raise TimeoutError('stalled')
    if 'Content-Length' in r.headers:assert os.stat(part).st_size==int(r.headers['Content-Length'])+n
    os.rename(part,f); print(f,os.stat(f).st_size,flush=True);return
  except Exception as e:print(f,str(e)[:80],flush=True);time.sleep(i+2)
urls=[[line.strip().split(' = ')[1].replace('ftp://','https://') for line in gzip.open(a+'.soft.gz','rt') if line.startswith('!Sample_supplementary_file')] for a in ('266873','279874')]
with cf.ThreadPoolExecutor(4) as pool:list(pool.map(get,urls[0][3:9]+urls[1][:3]+urls[0][9:]+urls[1][3:]+urls[0][:3]))
