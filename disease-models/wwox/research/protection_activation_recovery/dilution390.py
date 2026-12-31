"""Public P47T expression sensitivity, selected single-nuclear cell assumptions only. NUC OUT."""
from local388 import read,np,Path,sys,dump
from variant178 import counts,REGIONS,labels
def run(q,out):
    gs,idx,a,ko,hist=read(q)
    def hit(ls):return (a[[idx[k]for k in ls.split()]]>0).sum(0)
    inh=hit('GAD1 GAD2 SLC32A1 LHX6');exc=hit('SLC17A7 CAMK2A SATB2 NEUROD6')
    fast=hit('PVALB SYT2 KCNC1 KCNC2 ACAN')
    rows=[]
    for arm,mask in [('ctrl',~ko),('del',ko)]:
        for name,c in [('all',mask),('Pvalb',hit('PVALB')>0),('fastI',(inh>=2)&(fast>=2)&(exc<2)),('inh',(inh>=2)&(exc<2)),('exc',(inh<2)&(exc>=2))]:
            for g in ['VGF','SCG2','C3AR1','GAD2']:
                y=a[idx[g]]
                rows.append([arm,name,g,sum(mask&c),int((y[mask&c]>0).sum()),y[mask&c].sum(),y[mask].sum(),y[mask&c].sum()/max(1,y[mask].sum())])
    dump(out/'cell390.tsv','arm type gene cells positive count total observed_share',rows)
    names,z=counts()
    markers={'PV':'PVALB KCNC1 SYT2','inhib':'GAD1 GAD2 SLC32A1','exc':'SLC17A7 CAMK2A','neuron':'SYN1 SYT1 SNAP25 RBFOX3','VGF':'VGF','SCG2':'SCG2'}
    def eff(r,v):
        sel=np.array([i.startswith(r+'_')for i in names])
        _,_,w,o=labels(np.array(names)[sel])
        return np.exp(w[o]@np.log(v[sel]))
    rows=[]
    for r in REGIONS:
        raw=eff(r,z['VGF'])
        for key,gs in markers.items():
            val=np.exp(np.log(np.stack([z[k]for k in gs.split()])).mean(0))
            effect=eff(r,val)
            rows.append([r,key,effect,raw/effect,*[1+(raw-1)/s for s in [.05,.1,.25,.5,1.]]])
    dump(out/'dilution390.tsv','region reference fold VGF_relative only_source_05 only_source_10 only_source_25 only_source_50 only_source_100',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
