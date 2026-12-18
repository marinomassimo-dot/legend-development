import os,glob,gzip,time,numpy as np,scipy.io as io,scipy.sparse as sp,threadpoolctl,gc
from pathlib import Path
for k in list(range(8255341,8255349))+[8255340]+list(range(8582438,8582442)):
 id='GSM'+str(k)
 if Path(id+'.npz').exists():continue
 for i in range(120):
  files=sorted(glob.glob(id+'*.gz'))
  if len(files)==3:break
  time.sleep(3)
 b,f,m=files
 genes=[x.split('\t')[1].strip().upper() for x in gzip.open(f,'rt')]
 assert genes.count('WWOX')==1
 nb=sum(1 for _ in gzip.open(b,'rb'))
 with threadpoolctl.threadpool_limits(limits=3):
  X=io.mmread(m).T
 print(id,X.shape,X.nnz,flush=True)
 assert X.shape==(nb,len(genes)) and X.data.min()>0
 counts=np.bincount(X.row,minlength=nb)
 sel=np.flatnonzero(counts>= (201 if k<8500000 else 500))
 Z=X.tocsr()[sel].astype('int32')
 assert Z.nnz==counts[sel].sum()
 del X;gc.collect()
 sp.save_npz(id+'.npz',Z,compressed=False)
 print(id,nb,len(sel),Z.nnz,flush=True)
 del Z;gc.collect()
