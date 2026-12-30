"""Public P47T expression contrasts and sparse sequencing read checks.
Run sensor299.py OUT [cycle for second cortex run]. Do not treat runs as mice.
"""
import numpy as np
from pathlib import Path
import math,csv,sys
from interaction249 import dump
from variant178 import counts,labels,REGIONS
from region298 import estimate,fetch,combine
refs={'PV':'PVALB','vesicle':'SV2A SYT1','I':'GAD1 GAD2 SLC32A1','E':'SLC17A7 CAMK2A SATB2',
      'input':'SLC17A6','fast':'KCNC1 KCNC2 CPLX1','other':'SYT7','none':''}
def pattern(names,d,out):
    info=[]
    # Only unique symbols in the deposited matrix. Condition on nonzero whole-ensemble counts.
    samples=[(s.split('_',1)[1],i)for i,s in enumerate(names)]
    cortex={k for k,i in samples if names[i].startswith('CB_')}
    panels={reg:{k:i for k,i in samples if names[i].startswith(reg+'_')}for reg in REGIONS}
    assert len(cortex)==7 and all(cortex<=p.keys()for p in panels.values())
    for reg,p in panels.items():
        for label,idx in [('all',sorted(p)),('common',sorted(cortex))]:
            sel=[p[k]for k in idx]
            m,r,w,q=labels(idx)
            mix=np.array(list(d.values()))[:,sel]
            stable=np.all(mix>0,axis=1)
            ln=np.log2(mix[stable])
            lib=np.median(ln-ln.mean(1)[:,None],axis=0)
            for gene in 'SYT2 SYT1 SYT7 PVALB SLC17A6 SLC17A7 GAD1 CPLX1 KCNC1 NPTN GABRG2 SCN8A FGF14'.split():
                for ref,genes in refs.items():
                    if gene in genes.split():continue
                    y=d[gene][sel]
                    if np.min(y)<=0:continue
                    z=np.log2(y)-(np.mean([np.log2(d[k][sel]) for k in genes.split()],axis=0) if genes else lib)
                    a,b,l,h=estimate(z,m,r,w,q)
                    info.append([reg,label,gene,ref,len(sel),int(min(y)),sum(stable),2**a,2**l,2**h,b,len(w)])
    dump(out/'sensor299.tsv','region group gene ref n least positive_set ratio low high extreme allocations',info)
def aggregate(out,names,d,second):
    # Discrepancy relative to complete counts. No test of random sequencing or transcript efficiency.
    a=fetch(out,'298')
    blocks=[('one',a)]
    if second:
        b=fetch(out,second)
        blocks.extend([('two',b),('sum',combine(a,b))])
    ret=[]
    for reg in ['CTX','CB']:
        temp=blocks if reg=='CTX'else [('one',fetch(out,'294')),('two',fetch(out,'295')),('sum',combine(fetch(out,'294'),fetch(out,'295')))]
        for label,table in temp:
            slots=sorted(table)
            sel=[names.index(reg+'_'+k)for k in slots]
            m,r,w,q=labels(slots)
            lib=np.vstack(list(d.values()))[:,sel].sum(0)
            for gene in ['Syt2','Sv2a','Syt1','Wwox','Fgf14_shared']:
                y=d[gene.split('_')[0].upper()][sel]/lib
                raw=np.array([int(table[k][gene])for k in slots])
                ctrl=sum(raw[~m]);loss=sum(raw[m]);total=ctrl+loss
                f=y[m].sum()/y.sum()
                # Repeated labels compared with the same per-sample full gene relative abundance.
                # This sign check is a sampling illustration, not calibrated for selection or clustering.
                cf=-w[q,~m]@raw[~m];lf=w[q,m]@raw[m]
                sr=-w[q,~m]@y[~m];sl=w[q,m]@y[m]
                ret.append([reg,label,gene,ctrl,loss,cf,lf,lf/cf if cf else 'NA',sl/sr,loss/total if total else 'NA',
                            f,total*f,math.sqrt(total*f*(1-f)),np.sum(raw==0)])
    dump(out/('capture'+(second or '299')+'.tsv'),'region block tag c_total m_total c_mean m_mean ratio full_ratio m_fraction expected expected_m nominal_sd zeros',ret)
if __name__=='__main__':
    out=Path(sys.argv[1]);n,d=counts();second=sys.argv[2] if len(sys.argv)>2 else None
    if not second:pattern(n,d,out)
    aggregate(out,n,d,second)
