"""Cross-system sensitivity, previously deposited aggregate public data only."""
import gzip
from itertools import combinations
from overlap import Path,sys,np,save

def transfer(out):
    x={}
    with gzip.open(next(Path('files/geo/GSE156243').glob('*Salmon*gz')),'rt') as f:
        assert next(f).split()=='gene cko1 cko2 cko3 cko4 cwt1 cwt2'.split()
        for line in f:
            gene,*v=line.split()
            if gene in x:raise ValueError(gene)
            x[gene]=np.array(v,float)
    y=np.array(list(x.values()))
    v=y[y.min(axis=1)>0]
    def geo(x):
        return np.exp(np.mean(np.log(x),axis=0))
    def ref(spec):
        return geo(np.array([x[k] for k in spec.split('+')]))
    ctrl=[4,5]
    rows=[]
    for name in ['NPTX2','ARC','SLC12A5','SLC12A2','NPTX1','NPTXR','NPAS4','EGR1','FOS','GRIA4','PVALB','GAD1','KCNC1','KCNJ6','HCN2']:
        if name not in x or min(x[name])<=0:continue
        for anchor in ['library','center','SYN1+SYT1+SNAP25+MAP2','ARC','NPTX1+NPTXR','EGR1+FOS+NPAS4','SLC12A2']:
            if name in anchor.split('+'):continue
            if anchor=='center':den=np.median(v/geo(v.T)[:,None],axis=0)
            elif anchor=='library':den=y.sum(axis=0)/1e6
            else:
                if not all(g in x and x[g].min()>0 for g in anchor.split('+')):continue
                den=ref(anchor)
            z=x[name]/den
            def ratio(control,drop=None):
                a=np.array([i for i in range(6) if i!=drop])
                b=np.isin(a,control)
                return geo(z[a[~b]])/geo(z[a[b]])
            fold=ratio(ctrl)
            omitted=[ratio(ctrl,i) for i in range(6)]
            extreme=sum(abs(np.log(ratio(c)))>=abs(np.log(fold))-1e-12 for c in combinations(range(6),2))
            rows.append([name,anchor,geo(z[4:]),geo(z[:4]),fold,min(omitted),max(omitted),extreme,
                         sum(z[i]>z[j] for i in range(4) for j in ctrl)])
    save(out/'organ_transfer.tsv','gene reference wt ko fold min_omit max_omit extreme_of_15 greater_of_8',rows)

def partition(out):
    import csv
    rows=[]
    with open(Path(__file__).with_name('overlap.tsv')) as f:
        data=list(csv.DictReader(f,delimiter='\t'))
    for hits in ['2','3']:
        for group in ['early','calb','prox1','wfs1','grik4']:
            q=[r for r in data if r['state']==group and r['hits']==hits and r['other']=='ARC']
            assert len(q)==4
            for key in ['x_cpm','y_cpm']:
                def part(i):
                    a,b=q[i:i+2]
                    assert a['loss']=='0' and b['loss']=='1'
                    return int(a['weight'])*(float(b[key])-float(a[key]))/(int(q[0]['weight'])+int(q[2]['weight']))
                u,v=part(0),part(2)
                rows.append([hits,group,'NPTX2' if key=='x_cpm' else 'ARC',u,v,u+v,u/(u+v)])
    save(out/'organ_partition.tsv','hits state gene detected_delta undetected_delta total_delta signed_detected_share',rows)

if __name__=='__main__':
    transfer(Path(sys.argv[1]))
    partition(Path(sys.argv[1]))
