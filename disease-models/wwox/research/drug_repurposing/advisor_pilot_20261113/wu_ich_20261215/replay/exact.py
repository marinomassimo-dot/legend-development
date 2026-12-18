import glob,numpy as np,scipy.sparse as sp,gzip
s=0;a=0
for f in sorted(glob.glob('GSM82*features*gz')):
 g=[x.split('\t')[1].strip().upper() for x in gzip.open(f,'rt')]
 cnt=np.zeros(len(g),dtype=np.int64)
 import scipy.io as io,threadpoolctl
 with threadpoolctl.threadpool_limits(limits=3):
  x=io.mmread(glob.glob(f[:10]+'*mtx*gz')[0],spmatrix=True)
 cnt=np.bincount(x.row,minlength=len(g))
 s=s+(cnt>=3)
 y=x.T.tocsr()[:,cnt>=3]
 names=np.array(g)[cnt>=3]
 n=np.diff(y.indptr);t=y.sum(1).A1
 m=y[:,np.char.startswith(names,'MT-')].sum(1).A1/np.maximum(t,1)
 keep=(n>200)&(n<9000)&(m<.2)
 a+=keep.sum()
 print(f[:10],keep.sum(),(s>0).sum(),a,flush=True)
 np.save(f[:10]+'keep.npy',cnt>=3)
