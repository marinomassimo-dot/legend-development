"""Observability of a possible VGLUT3 population. Do not equate transcript detection with co-release."""
from common import *
import gzip,sys,json,zlib
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'axonal_reserve_20261225'))
from fetch import get
from nuclear_balance import groups
genes='Cck Cnr1 Slc17a8 Gad1 Gad2 Slc32a1 Syt2 Pvalb'.split()
def count(rows,src,label,c,subset,unit):
    # Co-detection only, no imputation.
    v=c['Slc17a8']>0
    cc=(c['Cck']>0)&(c['Cnr1']>0)
    s=(c['Gad1']>0)&(c['Gad2']>0)
    num=lambda m:np.count_nonzero(m&subset)
    rows.append([src,label,subset.sum(),len(set(unit[subset])),c['Slc17a8'][subset].sum(),
                 num(v),num(v&s),num(cc),num(v&cc),num(v&cc&s),num(v&(c['Pvalb']>0)),num(v&(c['Syt2']>0))])
def main(cache):
    mat=np.load(cache/'nuclear.npz')
    z,d,names,arm=(mat[g] for g in ('z','d','names','arm'))
    names=names.tolist()
    def gene(g):
        assert names.count(g.upper())==1,g
        return z[names.index(g.upper())]
    c={g:gene(g) for g in genes}
    general=lambda s:sum((gene(g)>0).astype(int) for g in s.split())>=2
    keep=(d>=500)&general(groups['inh'])&~np.any([general(s) for k,s in groups.items() if k!='inh'],0)
    rows=[]
    for group,mask in [('nuclear_all',d>0),('nuclear_inhib',keep)]:
        for i,k in enumerate(['control','loss']):count(rows,group,k,c,mask&(arm==i),arm)
    p=cache/'mosaic'
    idx=json.loads((p/'index.json').read_text())
    meta={i['name']:i for i in json.loads((p/'dataset.json').read_text())['metaFields']}
    def load(k):return np.frombuffer(gzip.decompress((p/(k+'.gz')).read_bytes()),meta[k]['arrType'].lower())
    def labels(k):return [a for a,n in meta[k]['valCounts']]
    tag=load('gene_target')
    region=load('region_level2')
    inh=load('neuron_type')==labels('neuron_type').index('GABA')
    cells=(tag>=2)&inh&np.isin(region,[labels('region_level2').index(k) for k in ('Isocortex','HIP')])
    d=load('numRNAUMIs')[cells].astype(float)
    obs=load('source')[cells]
    tag=tag[cells]
    info=[]
    c={}
    for g in genes:
        path=p/(g+'.bin')
        if not path.exists():get(p,g+'.bin','exprMatrix.bin',idx[g])
        b=zlib.decompress(path.read_bytes())
        pos=2+int.from_bytes(b[:2],'little')
        assert b[2:pos].decode()==g
        v=np.expm1(np.frombuffer(b,dtype='<f4',offset=pos)[cells].astype(float))*d/10000
        assert np.max(abs(v-np.rint(v)))<.001
        c[g]=np.rint(v).astype(int)
        info.append([path.name,digest(path)])
    save('cotransmit_inputs.tsv','file sha256',info)
    for k in ('Isocortex','HIP'):
        local=region[cells]==labels('region_level2').index(k)
        used=np.zeros(len(d),bool)
        for group in ('Non_target','Safe_target','Wwox'):
            arm=local&(tag==labels('gene_target').index(group))
            count(rows,k,group,c,arm,obs)
            used|=arm
        count(rows,k,'other_guides',c,local&~used,obs)
    save('cotransmit.tsv','sample arm profiles units Slc17a8_UMI detected with_both_Gad Cck_and_Cnr1 with_Cck_Cnr1 with_Cck_Cnr1_both_Gad with_Pvalb with_Syt2',rows)
if __name__=='__main__':main(Path(sys.argv[1]))
