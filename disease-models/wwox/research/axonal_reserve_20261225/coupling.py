"""Public mosaic. Predicted subclass, guide and read-depth sensitivity, no connectivity inferred."""
import sys
import json
import gzip
from pathlib import Path
import numpy as np
from receiver import read
from resolution import feature_columns
from pv_transfer import save


def load(cache):
    arm, cell, region, m, x = read(cache)
    fields = {v['name']: v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    def restrict(field, options):
        v = np.frombuffer(gzip.decompress((cache/(field+'.gz')).read_bytes()), fields[field]['arrType'].lower())
        labels = [s for s,n in fields[field]['valCounts']]
        return np.isin(v,[labels.index(s) for s in options])
    keep = (restrict('gene_target',['Wwox','Non_target','Safe_target']) &
            restrict('region_level2',['HIP','Isocortex']) & restrict('neuron_type',['Glut','GABA']))
    genes, extra = feature_columns(cache,keep,m['numRNAUMIs'].astype(float),
                                   ['Kcnc1','Kcnc2','Pvalb','Slc32a1','Gad1'],'pv.sha256')
    x.update(dict(zip(genes,extra.T)))
    assert fields['predicted_subclass']['valCounts'][122][0]=='051 Pvalb chandelier Gaba'
    assert fields['predicted_subclass']['valCounts'][1][0]=='052 Pvalb Gaba'
    return arm,cell,region,m,x


def compare(idx, group, labels, tag, m, x, bins, rows, stability):
    a=group[idx]
    d=m['numRNAUMIs'][idx].astype(float)
    cols=[m['source'][idx],m['batch'][idx],np.searchsorted(np.quantile(d,np.arange(1,bins)/bins),d)]
    k=np.unique(np.column_stack(cols),axis=0,return_inverse=True)[1].ravel()
    t=len(labels)
    n=np.bincount(k*t+a,minlength=t*(k.max()+1)).reshape(-1,t)
    w=n.min(1)[k]/n[k,a]
    assert np.allclose(np.bincount(a,weights=w,minlength=t),n.min(1).sum())
    if not w.sum():
        return
    g,s,u,v=[x[q][idx]>0 for q in ['Gjd2','Sarm1','Kcnc1','Kcnc2']]
    ys={'depth':d,'Gjd2':g,'Sarm1':s,'Kcnc1':u,'Kcnc2':v,'Kv':u|v,'joint':g&s,
        'joint_Kv':g&s&(u|v),'joint_Kcnc1':g&s&u,'joint_Kcnc2':g&s&v,
        'joint_bothKv':g&s&u&v,'joint_Kv_Nmnat2':g&s&(u|v)&(x['Nmnat2'][idx]>0)}
    for gene in ['Wwox','Gjd2','Sarm1','Nmnat2','Kcnc1','Kcnc2','Pvalb','Slc32a1','Gad1']:
        ys[gene+'_CPM']=x[gene][idx]*1e6/d
    fam=m['lit'][idx]
    lit=np.unique(fam[w>0])
    leave=[w>0]+[(w>0)&(fam!=f) for f in lit] if len(lit)>1 else [w>0]
    for metric,y in ys.items():
        means=[]
        for j,label in enumerate(labels):
            pick=(a==j)&(w>0)
            values=np.array([np.average(y[q],weights=w[q]) for flag in leave for q in [flag&(a==j)]])
            means.append(values)
            rows.append([*tag,bins,label,metric,int(pick.sum()),round(w[pick].sum()),
                         len(np.unique(m['source'][idx][pick])),len(lit),values[0]])
        for i in range(1,t):
            delta=means[0]-means[i]
            stability.append([*tag,bins,labels[0],labels[i],metric,delta[0],
                              min(delta[1:],default='NA'),max(delta[1:],default='NA')])


def main(cache,out):
    a,c,r,m,x=load(cache)
    sub=m['predicted_subclass']
    groups=['Wwox','NT','safe']
    raw,rows,delta=[],[],[]
    for ri,region in enumerate(['Isocortex','HIP']):
        pop=(r==ri)&(c==1)
        for code in [1,122,7]:
            sel=pop&(sub==code)
            lab={1:'052',122:'051',7:'053'}[code]
            for j,name in enumerate(groups):
                ix=sel&(a==j)
                g,s,u,v=[x[q][ix]>0 for q in ['Gjd2','Sarm1','Kcnc1','Kcnc2']]
                raw.append([region,lab,name,ix.sum(),g.sum(),s.sum(),(g&s).sum(),(g&s&(u|v)).sum(),(g&s&u&v).sum()])
            if code!=1:
                continue
            for b in [3,5,10]:
                compare(sel,a,groups,[region,'guide_052'],m,x,b,rows,delta)
        for j in [1,2]:
            for code,lab in [(122,'051'),(7,'053')]:
                sel=pop&(a==j)&np.isin(sub,[1,code])
                for b in [3,5,10]:
                    compare(sel,(sub==code).astype(int),['052',lab],[region,groups[j]+'_052_'+lab],m,x,b,rows,delta)
    save(out/'coupling_census.tsv','region subclass arm n Gjd2 Sarm1 joint joint_Kv joint_bothKv',raw)
    save(out/'coupling_matched.tsv','region comparison bands arm metric n weight mice litters mean',rows)
    save(out/'coupling_omit.tsv','region comparison bands first second metric delta omit_min omit_max',delta)


if __name__=='__main__':
    main(Path(sys.argv[1]),Path(sys.argv[2]))
