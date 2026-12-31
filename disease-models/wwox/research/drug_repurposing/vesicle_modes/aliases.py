"""Repair three mismatches between perturbation and matrix naming. Keep original calibration for audit."""
from tian_benchmark import *
import calibrate
def rerun(d):
    t=d/'tian';cache=t/'corrected';cache.mkdir(exist_ok=True)
    a=loadsum(d)
    ids={'ATP5C1':('ATP5F1C','ENSG00000165629',833),'ATP5H':('ATP5PD','ENSG00000167863',845),'TMEM55A':('PIP4P2','ENSG00000155099',25452)}
    with h5py.File(t/'tian_2021_crispri.h5ad','r')as h:
        names=h['var/_index'][:].astype(str)
        ens=h['var/ensembl_id'][:].astype(str)
        x=mat(h['X'],tuple(h['X'].attrs['shape'][::-1]))
    missing=set(a['group'])-set(names)-{'control'}
    assert set(ids)==missing,missing
    result=[];key=[];rev=[]
    for old,(new,en,num) in ids.items():
        i=np.flatnonzero(names==new)
        assert i.size==1 and ens[i[0]]==en,(new,ens[i])
        key.append([old,new,en,num,'https://rest.genenames.org/fetch/symbol/'+new])
        names[i]=old
    for r in tsv('tian_benchmark.tsv'):
        gene=r['target']
        if gene in ids:
            row,j=trial(a,names,x,gene,32768,cache)
            result.append(row);rev+=j
            print(gene,row[:20],flush=True)
        else:result.append(list(r.values()))
    write('corrected_benchmark',head,result)
    write('alias_lookup','old current ensembl HGNC url',key)
    write('alias_reverse','target feature detected d1 d2 dpool z1 z2 zpool concord family_both family_pooled',rev)
    calibrate.run('corrected_benchmark','calibration_fixed')
if __name__=='__main__':rerun(Path(sys.argv[1]))
