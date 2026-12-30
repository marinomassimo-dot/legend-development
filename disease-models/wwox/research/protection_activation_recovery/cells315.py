"""Public mouse cerebellar reference, expression and composition controls.
Run cells315.py CACHE OUT with meta.tsv and exprMatrix.tsv.gz from
https://cells.ucsc.edu/mouse-nervous-system/cerebellum/ . Use aggregate outputs only.
"""
from feasible314 import np,csv,Path,sys,HERE,counts,FAMILIES,dump
from collections import Counter
import gzip,hashlib
PROBES='NPTN BSG EMB ATP2B1 ATP2B2 ATP2B3 ATP2B4 SLC16A1 SLC16A7 GAD1 GAD2 SLC32A1 SLC38A1 SLC38A2 SLC1A1 SLC1A2 SLC1A3 GABRG2 SLC12A5'.split()
AUX='CBLN1 GABRA6 GRM4 SLC17A7 PCP2 GRID2 PDGFRB RGS5'.split()
MARKERS={'Granule':['CBLN1','GABRA6','GRM4','SLC17A7'],'Inhibitory':['GAD1','GAD2','SLC32A1'],
         'Endothelial':['CLDN5','PECAM1','ESAM','KDR'],'Mural':['PDGFRB','RGS5']}
def load(cache):
    for line in (Path(__file__).parent/'input315.sha256').read_text().splitlines():
        h,n=line.split()
        assert hashlib.sha256((cache/n).read_bytes()).hexdigest()==h
    rows=list(csv.DictReader(open(cache/'meta.tsv'),delimiter='\t'))
    n=len(rows)
    h={k:np.array([r[k]for r in rows])for k in ['Age','Subclass','Outliers','SampleID','cellID','_Total','DonorID']}
    assert n==12276 and len(set(h['cellID']))==n and len(set(h['DonorID']))==2
    assert len(set(zip(h['DonorID'],h['Age'])))==2
    genes=set(PROBES+AUX+' '.join(FAMILIES).split())
    genes.remove('ITGAM')  # two source IDs carry the same symbol
    genes.add('P2RY12')
    mat={};depth=np.zeros(n,int)
    with gzip.open(cache/'exprMatrix.tsv.gz','rt')as f:
        assert list(h['cellID'])==next(f).rstrip().split('\t')[1:]
        for j,line in enumerate(f):
            name,row=line.rstrip().split('\t',1)
            gene=name.split('|')[-1].upper()
            x=np.fromstring(row,dtype=int,sep='\t')
            assert len(x)==n
            depth+=x
            if gene in genes:
                assert gene not in mat,gene
                mat[gene]=x
    assert j==27997 and np.array_equal(h['_Total'].astype(float),depth)and min(depth)>0
    assert not genes-set(mat),genes-set(mat)
    return h,mat,depth

def populations(h,m):
    tab={k:sum((m[g]>0).astype(int)for g in gs)for k,gs in MARKERS.items()}
    for tag in ['primary','loose','retain_outliers']:
        keep=np.ones(len(h['Age']),bool) if tag=='retain_outliers' else h['Outliers']=='0'
        positive={k:x>=(1 if tag=='loose' else 2)for k,x in tab.items()}
        for lab in ['Neurons','Bergmann-glia','Astrocyte','Oligos','Immune','Vascular']:
            yield tag,lab,keep&(h['Subclass']==lab)
        for group,rival,source in [('Granule','Inhibitory','Neurons'),('Inhibitory','Granule','Neurons'),
             ('Endothelial','Mural','Vascular'),('Mural','Endothelial','Vascular')]:
            yield tag,group,keep&(h['Subclass']==source)&positive[group]&~positive[rival]

def calculate(h,m,d,out):
    measure=[];panels=[]
    for tag,g,x in populations(h,m):
        for age in ['p19','p25']:
            a=x&(h['Age']==age)
            samples=sorted(set(h['SampleID'][a]))
            assert len(samples)>0,(age,g)
            for name in sorted(m):
                raw=m[name][a];cp=raw*1e6/d[a]
                pools=[cp[h['SampleID'][a]==s].mean()for s in samples]
                if name in PROBES:measure.append([tag,g,age,name,sum(a),len(samples),sum(raw),sum(raw>0),raw.sum()*1e6/d[a].sum(),cp.mean(),np.mean(pools),min(pools),max(pools)])
                if tag=='primary' and g in ['Neurons','Bergmann-glia','Astrocyte','Oligos','Immune','Vascular']:
                    panels.append([g,age,name,raw.sum(),d[a].sum(),cp.mean()])
    dump(out/'cell315.tsv','gate group age gene cells samples counts detected pooled_cpm mean_cpm equal_sample min_sample max_sample',measure)
    dump(out/'broad315.tsv','group age gene counts total mean_cpm',panels)
if __name__=='__main__':calculate(*load(Path(sys.argv[1])),Path(sys.argv[2]))
