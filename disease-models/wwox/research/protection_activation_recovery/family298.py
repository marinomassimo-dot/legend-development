"""Public P17 deletion. Run family298.py OUT. No inference of actual splice reads from TPM."""
import numpy as np
from pathlib import Path
import sys,csv
from branch276 import design,pinned
from interaction249 import dump
def changes(u,z,c):
    if (u+z<=0).any():return ['NA']*7
    y=u/(u+z);d=lambda i:y[i&~c].mean()-y[i&c].mean()
    sub=[d(k)for k in ~np.eye(len(c),dtype=bool)]
    return [y[c].mean(),y[~c].mean(),y[~c].mean()-y[c].mean(),min(sub),max(sub),
            u[~c].mean()/u[c].mean()if u[c].mean()>0 else 'NA',z[~c].mean()/z[c].mean() if z[c].mean()>0 else 'NA']

def main(out):
    ids={r['tag']:set(r['ids'].split(','))for r in csv.DictReader(open(out/'probe292.tsv'),delimiter='\t')}
    arms=[(g,ids[g+'_left']&ids[g+'_right'],ids[g+'_skip'])for g in ['Nptn','Gabrg2']]
    arms.append(('Fgf14',ids['Fgf14_247'],ids['Fgf14_252']))
    for g in ['Scn8a','Scn2a']:
        arms.append((g,ids[g+'_D_L']&ids[g+'_D_R'],ids[g+'_N_L']&ids[g+'_N_R']))
    refs=['GAD1','GAD2','SLC32A1','SLC17A7','CAMK2A','SATB2','PVALB','GABRG2','SYT2','SV2A','SYT1','NPTN','FGF14','SCN8A','SCN2A']
    rows=[];ratios=[]
    for study,c,data in design(pinned()[1],refs):
        for g,a,b in arms:
            assert not a&b
            assert all(data[x][0]==g.upper() for x in a|b)
            for typ in ('all','coding'):
                include=lambda u:{x for x in u if typ=='all'or data[x][1]=='protein_coding'}
                l=include(a);r=include(b)
                for scale in ('TPM','effective'):
                    agg=lambda ids:sum((data[x][-1]*(1 if scale=='TPM'else data[x][2])for x in sorted(ids)),np.zeros(len(c)))
                    test=agg(l);alt=agg(r)
                    whole=agg(include([x for x in data if data[x][0]==g.upper()]))
                    checked=100*np.mean((test+alt)/whole)if min(whole)>0 else 'NA'
                    rows.append([study,g,typ,scale,len(l),len(r),checked,*changes(test,alt,c)])
        def coding(g):
            return sum((u[-1]for u in data.values()if u[0]==g and u[1]=='protein_coding'),np.zeros(len(c)))
        for g in refs[7:]:
            for code,keys in [('I',refs[0:3]),('E',refs[3:6]),('PV',['PVALB']),('vesicle',['SV2A','SYT1']),('none',[])]:
                u=coding(g)
                if keys:u=u/np.power(np.prod([coding(x)for x in keys],axis=0),1/len(keys))
                if not(np.isfinite(u)&(u>0)).all():continue
                q=lambda k:np.exp(np.log(u[k&~c]).mean()-np.log(u[k&c]).mean())
                sub=[q(k)for k in ~np.eye(len(c),dtype=bool)]
                ratios.append([study,g,code,q(np.ones(len(c),bool)),min(sub),max(sub)])
    dump(out/'family298.tsv','region gene scope scale inc_n other_n percent_modelled control loss diff low high inc_fold other_fold',rows)
    dump(out/'ref298.tsv','region gene ref relative low high',ratios)
if __name__=='__main__':main(Path(sys.argv[1]))
