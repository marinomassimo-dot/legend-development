"""Verify the processed expression-to-guide link before interpreting any gene contrast."""
import h5py, numpy as np
from tools_vt import *
from slice_check import read
from scipy.sparse import csr_matrix
def readv(group):
    c=group['codes'][:];assert min(c)>=0
    return group['categories'][:].astype(str)[c]
def mat(g,shape):
    x=csr_matrix((g['data'][:].astype(np.int32),g['indices'][:],g['indptr'][:]),shape=shape)
    assert np.all(x.data>0) and np.all(g['data'][:]==x.data)
    return x
def run(d):
 t=d/'tian';src=t/'tian_2021_crispri.h5ad'
 records=[[src.name,src.stat().st_size,sha(src),'https://exampledata.scverse.org/pertpy/tian_2021_crispri.h5ad']]
 with h5py.File(src,'r')as h:
    genes=h['var/ensembl_id'][:].astype(str)
    symbol=h['var/_index'][:].astype(str)
    bec=h['obs/_index'][:].astype(str)
    lane=readv(h['obs/batch']).astype(int)
    target=readv(h['obs/perturbation'])
    guide=readv(h['obs/guide_id'])
    one=h['obs/nperts'][:]
    assert np.array_equal(one,(target!='control').astype(int))
    assert h['X'].attrs['encoding-type']=='csc_matrix'
    x=mat(h['X'],tuple(h['X'].attrs['shape'][::-1])).T.tocsr()
    assert np.array_equal(h['obs/ncounts'][:],np.ravel(x.sum(1)))
    assert np.array_equal(h['obs/ngenes'][:],x.getnnz(axis=1))
    mt=h['obs/percent_mito'][:]
 out=[];qc=[];allmatch=[]
 for j,num in enumerate([22,23,25,26],start=1):
    g='GSM46320'+str(num)
    f=t/(g+'_CRISPRi_filtered_feature_bc_matrix_lib'+str(j)+'.h5')
    records.append([f.name,f.stat().st_size,sha(f),'https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM4632nnn/'+g+'/suppl/'+f.name])
    with h5py.File(f,'r')as lib:
        a=lib['matrix']
        assert np.array_equal(a['features/id'][:].astype(str),genes)
        assert np.unique(a['features/feature_type'][:]).tolist()==[b'Gene Expression']
        y=mat(a,a['shape'][:][::-1])
        bc=a['barcodes'][:].astype(str)
    # Use only technical identifiers in memory. Keep no individual keys in results.
    lookup={k.split('-')[0]:i for i,k in enumerate(bc)}
    assert len(lookup)==len(bc)
    sub=np.flatnonzero(lane==j)
    link=np.array([lookup.get(bec[i].split('-')[0],-1)for i in sub])
    linked=link>=0
    ids=sub[linked]
    err=np.asarray((y[link[linked]]-x[ids]).getnnz(1))
    ix=ids[err==0]
    allmatch.extend(ix.tolist())
    out.append([g,j,len(bc),len(sub),linked.sum(),len(set(link[linked])),len(ix),np.sum(target[ix]=='WWOX'),np.sum(target[ix]=='control')])
    print(out[-1],flush=True)
 write('human_mapping','GSM lane GEO scPerturb linked distinct exact WWOX control',out)
 write('human_input','file bytes sha256 source',records)
 assert len(set(allmatch))==len(lane)
 n=np.ravel(x.sum(axis=1));k=x.getnnz(axis=1)
 ix=np.char.startswith(symbol,'MT-')
 calc_mt=100*np.ravel(x[:,ix].sum(1))/n
 assert np.max(abs(calc_mt-mt))<.001
 s,d0=next(read(d/'number.xlsx',[1]))
 counts={v:int(d0['B'+a[1:]])for a,v in d0.items()if a.startswith('A')and a!='A1'}
 for g in np.unique(guide):
    i=guide==g
    assert len(set(target[i]))==1
    qc.append([g,target[i][0],counts.get(g),i.sum(),(i&(k>2000)&(mt<15)).sum(),(i&(k>2000)&(mt<.15)).sum(),int(np.median(k[i])),int(np.median(n[i])),np.median(mt[i]),*[np.sum(i&(lane==j))for j in range(1,5)]])
 write('human_guide_totals','guide group published mapped qc15 qc015 median_genes median_UMI median_mt_pct lane1 lane2 lane3 lane4',qc)
if __name__=='__main__':run(Path(sys.argv[1]))
