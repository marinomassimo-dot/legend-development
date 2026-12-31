"""Public M1, same overlap and leave-one-animal comparison as 363. CACHE SCRATCH OUT.
Use one BLAS thread. Estimates effective capacitance, not morphometric cell size."""
import join265 as src
from current363 import col,subset,features,extend,score,Path,np,sys,csv,MODE
from direction363 import predict
from interaction249 import dump
from collections import Counter
import json

OTHER=['Trpm4','Kcnj8','Abcc9']
TEST=['Abcc8','Kcnj11','Trpm4','Kcnj8','Abcc9','Kcnq5','Acan','Pvalb']

def load(q,b):
    # Room-temperature matrix only. No raw ephys or additional download required.
    files={}
    src.glist[:0]=[k for k in OTHER if k not in src.glist]
    src.labels.update(tau='Membrane time constant (ms)')
    idx={}
    for p in sorted(q.glob('data8*.json')):
        for x in json.load(open(p))['results']:
            idx[x['asset_id']]=x['path'].split('cell-')[-1].split('_icephys')[0].replace('-','_')
    ref=dict(t.split()[::-1] for t in Path(src.__file__).with_suffix('.sha256').read_text().splitlines())
    for mode in MODE:
        dd=src.matrix(q,'room',files,mode)
        assert all(v==ref[k]for k,v in files.items())
        for group in ('Pvalb','IT','Sst'):
            r=subset(b,mode,100,group,joint=True)
            out=[]
            for row in r:
                rec=dd[idx[row['asset']]]
                assert abs(row['r']-rec['r'])<1e-8 and row['mouse']==rec['mouse']
                if not 0<rec['tau']<np.inf:continue
                row.update({g:rec[g] for g in OTHER})
                row.update(lt=np.log(rec['tau']),lc=np.log(1000*rec['tau']/row['r']))
                out.append(row)
            yield group,mode,len(r),out

def main(q,b,out):
    d=[];v=[];t=[]
    for group,mode,n,r in load(q,b):
        a,bx,c=[col(r,k)>0 for k in ('Abcc8','Kcnj11','Trpm4')]
        ids,g=np.unique(col(r,'mouse'),return_inverse=True)
        pre=[group,mode,n,len(g),len(ids)]
        counts=[int(sum(z))for z in [a,bx,c,a&bx,a&c,a&c&bx]]
        d.append([*pre,*counts,*np.percentile(np.exp(col(r,'lc')),[10,50,90])])
        for feature in ['lt','lc','r','initial']:
            y=col(r,feature)
            loss=predict(r,y,None)[0]
            for k in TEST:
                err,slopes=predict(r,y,k)
                v.append([*pre,feature,k,int(sum(col(r,k)>0)),100*(1-err/loss),np.median(slopes)])
        y=(col(r,'initial')>0).astype(float)
        for label,terms in [('identity',[]),('C',['lc']),('tau',['lt']),('R',['log_neg','inverse_neg']),
                            ('RC',['log_neg','inverse_neg','lc']),('Kcnj11',['Kcnj11']),('Trpm4',['Trpm4'])]:
            x,s=features(r,'identity')
            mats=[extend(r,x,s,terms+z)for z in [[]]+[[k]for k in TEST]]
            result=score(mats,g,y,np.ones(len(ids)))
            t.append([*pre,label,*result])
    dump(out/'partner364.tsv','group mode initial eligible mice Sur Kir Trpm4 SurKir SurTrpm4 all3 p10_pF median_pF p90_pF',d)
    dump(out/'sur364.tsv','group mode initial eligible mice phenotype gene detected gain_percent slope',v)
    dump(out/'added364.tsv','group mode initial eligible mice baseline loss '+' '.join(TEST),t)

if __name__=='__main__':main(*map(Path,sys.argv[1:]))
