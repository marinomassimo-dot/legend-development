"""Public Allen Brain Cell Atlas means only, no cell counts. Run adult325.py CACHE OUT.
Use release 20241130. Set stats.h5 to mapmycells/WMB-10X/20240831/precomputed_stats_ABC_revision_230821.h5
and gene.csv to metadata/WMB-10X/20241115/gene.csv from https://allen-brain-cell-atlas.s3.us-west-2.amazonaws.com/
"""
import h5py,json,hashlib,sys,csv
import numpy as np
from pathlib import Path
genes='Kcnc1 Kcnc2 Kcnc3 Kcnc4 Pvalb Grid2 Pcp2 Gad1 Slc6a1 Hcn1 Clcn2 Slc12a5 Nptn Gabra1 Gabrb2 Gabrg2 Wwox'.split()
hashes={'gene.csv':'ec5a211c23fab5cce8a06f01bb0a68af087fb979b647ab42d635201f98de2f69',
        'stats.h5':'b21ca985652fb25f9608f99005139a40757133a76fbe845ae5b175c5c26a447b'}
def read(cache,targets):
    for k,v in hashes.items():
        with (cache/k).open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==v
    with (cache/'gene.csv').open()as f:
        ids=[row for row in csv.DictReader(f)if row['gene_symbol']in targets]
    aliases={u['gene_symbol']:u['gene_identifier'] for u in ids}
    assert len(aliases)==len(ids)==len(targets),set(targets)-set(aliases)
    with h5py.File(cache/'stats.h5')as f:
        obj=lambda k:json.loads(f[k][()])
        j=obj('taxonomy_tree');levels=j['hierarchy']
        assert obj('metadata')['src'].endswith('cl.means.freeze.csv')
        assert np.all(f['n_cells'][()]==1)
        cols=obj('col_names');a=obj('cluster_to_row')
        assert len(cols)==len(set(cols))==32285 and len(a)==5322
        order=[cols.index(aliases[g])for g in targets]
        mat=f['sum'][:,sorted(order)][:,np.argsort(np.argsort(order))]
        assert np.all(np.isfinite(mat))and np.min(mat)>=0
        groups={}
        c,s,t,k=levels
        for ck,sub in j[c].items():
            for sk in sub:
                sl=j['name_mapper'][s][sk]['name']
                assert sl not in groups
                groups[sl]=[a[x]for u in j[s][sk]for x in j[t][u]]
        assert sorted(sum(groups.values(),[]))==list(range(5322))
        return mat,groups
def run(cache,out):
    mat,groups=read(cache,genes)
    with (out/'adult325.tsv').open('w',newline='')as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n')
        wr.writerow('subclass clusters gene nonzero minimum median peak median_percentile peak_percentile'.split())
        for k,r in sorted(groups.items()):
            if int(k.split()[0])not in {51,52,250,308,309,310,311,312,313,314,315,317}:continue
            for i,g in enumerate(genes):
                x=mat[r,i];v=mat[:,i]
                pct=lambda q:100*(np.mean(v<q)+np.mean(v==q)/2)
                wr.writerow([k,len(x),g,int(sum(x>0)),*[round(float(z),7)for z in [min(x),np.median(x),max(x),pct(np.median(x)),pct(max(x))]]])
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
