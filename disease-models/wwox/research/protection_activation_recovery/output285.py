"""Directed tissue RNA comparison, output285.py TABLE_DIR OUT from root.
Rename PMID 40669459 Tables S2 and S3 40669459_S2.xlsx and 40669459_S3.xlsx.
All crossed contexts descriptive. No re-export of published supplement rows.
"""
import sys
from pathlib import Path
import numpy as np
from openpyxl import load_workbook
from geo285 import check
from tissue176 import readtissue
from interaction249 import dump
from stress282 import normalize
from variant178 import counts,REGIONS

def groups(cache):
    s={}
    for i,h in [(2,'9bdb4b4626c964d09c88bf20da1a30a88f39440110f39b53c0267b0ecd313425'),(3,'a7bcee246fe6230fd4f8b18c493eed91624e33251c0d491c2145a7265fe26af5')]:
        p=cache/f'40669459_S{i}.xlsx'
        check(p,h)
        b=load_workbook(p,read_only=True,data_only=True)
        s[i]={r[1].upper():r for r in list(b.active.values)[3:]}
        b.close()
    assert len(s[2])==499 and s[2].keys()==s[3].keys()
    assert all(s[2][k][7]==s[3][k][7] for k in s[2])
    sets=dict(timing=['SYT2','CPLX1','NEFH'],metabolic='NCEH1 AK1 INPP5J ATP5PO PHYH ATP5F1A'.split(),identity=['PVALB'],pan='GAD1 GAD2 SLC32A1'.split(),cofactor=['PPARGC1A','ESRRG','MEF2C'])
    for key,sign in [('down','DOWN_in_MUT'),('up','UP_in_MUT')]:
        pool=[k for k,r in s[2].items() if r[7]==sign]
        sets[key]=pool
        sets[key+'PV']=[k for k in pool if s[2][k][8]=='PV' and k!='PVALB']
        sets[key+'met']=[k for k in pool if s[3][k][15]=='Yes']
        sets[key+'bound']=[k for k in pool if s[3][k][12]=='Yes']
    return sets

def main(cache,out):
    sets=groups(cache);genes=sorted(set(sum(sets.values(),[]))|{'ATP5O','ATP5A1'})
    def cases():
        yield from readtissue(genes)
        names,data=counts();mat=np.stack(list(data.values()))
        for region in REGIONS:
            keep=np.array([k.startswith(region+'_')for k in names])
            ctrl=np.array(['P47T/P47T' not in s for s in np.array(names)[keep]])
            t={g:data[g][keep]if g in data else np.zeros(sum(keep))for g in genes}
            yield 'GSE215425',region,t,ctrl,mat[:,keep]
    rows=[];units=[]
    for name,method,data,ctrl,mat in cases():
        for dest,alias in [('ATP5PO','ATP5O'),('ATP5F1A','ATP5A1')]:
            if not np.any(data[dest]):data[dest]=data[alias]
        scale=normalize(mat)
        with np.errstate(divide='ignore'):
            refs={'library':np.log2(scale),'GAD':np.mean([np.log2(data[k])for k in sets['pan']],axis=0),'PV':np.log2(data['PVALB'])}
        m=[np.arange(len(ctrl))!=i for i in range(-1,len(ctrl))]
        for label,panel in sets.items():
            present=[k for k in panel if np.all(data[k]>0)]
            if not present:continue
            log=np.stack([np.log2(data[k]) for k in present])
            for ref,v in refs.items():
                if not np.all(np.isfinite(v)):continue
                z=log-v
                changes=np.stack([z[:,i&~ctrl].mean(1)-z[:,i&ctrl].mean(1)for i in m])
                f=2**np.median(changes,axis=1)
                rows.append([name,method,label,ref,sum(ctrl),sum(~ctrl),len(panel),len(present),sum(changes[0]<0),f[0],min(f[1:]),max(f[1:])])
                if label in ['timing','metabolic','cofactor','identity','pan']and ref=='library':
                    for k,g in enumerate(present):
                        units.append([name,method,g,2**changes[0,k],2**min(changes[1:,k]),2**max(changes[1:,k])])
    dump(out/'panel285.tsv','dataset mode panel ref ctrl mut genes available lower median omit_low omit_high',rows)
    dump(out/'individual_genes285.tsv','dataset mode gene ratio omit_low omit_high',units)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
