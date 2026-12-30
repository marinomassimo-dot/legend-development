"""Denominator checks with held-out alternate marker identities, across inherited RNA estimates."""
from broad import *
import hnoca
names=symbols[:7]+['GAD2','SLC32A1']
def input_data(d):
    import hashlib,json
    ix=json.loads((d/'index.json').read_text())
    tag=[a for a in ix if a.split('|')[-1]=='GAD2']
    assert len(tag)==1
    f=hnoca.get(d,'GAD2.bin',hnoca.root+'exprMatrix.bin',ix[tag[0]])
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='bb9fb8090a35d64a1f088318d6fddccfc4f29227903b893a6cfd936c6df9277f'
    for k,x,r in means(d,names,details=True):
        if k[4]=='glia' and k[5]==5:yield k,x,r
def panels():
    for g in [[],[4],[7],[8],[7,8],[4,7,8]]:
        name='+'.join(names[k] for k in g) or 'none'
        yield name,[0,1,2,3]+g
def target(out):
    rows={}
    for l in csv.DictReader((out/'quant_genes.tsv').open(),delimiter='\t'):
        if l['gene'] in names:
            key=(l['setting'],l['type'])
            rows.setdefault(key,{})[l['gene']]=[float(l[z]) for z in ('omit_lo','omit_hi')]
    for key,v in rows.items():
        lo,hi=np.array([v[g] for g in names]).T
        assert np.min(lo)>0
        yield key,lo,hi
def evaluate(x,b,lo,hi,floor,widen=1.25):
    return [measure(x[:,z],lo[z]/widen,hi[z]*widen,floor) for z in
           (b,b+[5],b+[6],b+[5,6])]
def main(d,out):
    inputs=list(input_data(d))
    assert len(inputs)==21
    rows=[]
    for key,lo,hi in target(out):
        for g,b in panels():
            for floor in [0.01,.05]:
                for width in [1.0,1.25,1.5]:
                    y=np.array([evaluate(x,b,lo,hi,floor,width) for k,x,r in inputs])
                    ok=~np.isnan(y[:,-1])
                    assert not np.any((y[:,-1:]<=.3000001)&(y[:,:-1]>.3000001))
                    rows.append([*key,g,floor,width,len(y),ok.sum(),*(y[ok]<=.3000001).sum(0),np.isfinite(y[:,-1]).sum()])
    tab(out/'marker_sweep.tsv','setting transcripts panel floor width strata valid base plus8 plus10 joint unlimited',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
