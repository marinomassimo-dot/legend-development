"""Public acquisition pairs, without the processed counts. See acquisition_plan.md."""
from pathlib import Path
import numpy as np
from statistics import median,mean
from links import read,save
from mates import selection
import math,sys
def main(d):
    m=read(d/'qc.tsv')
    keys=sorted(set(t['gsm']for t in m))
    n={(t['gsm'],t['run_order']):int(t['reads'])for t in m}
    groups={t['gsm']:t['label']for t in m}
    assert len(keys)==10 and len(n)==20
    exc=set('Atp6v0a1 Nptn Gabrg2 Snap25 Lhfpl4 Syt1 Syt2 Gad1 Gad2 Slc32a1 Pvalb Kcnc1 Camk2a Slc17a7 Slc12a2 Slc12a5 Aqp4 Aldh1l1 Gfap Slc6a1 Wwox Atp2b2'.split())
    panel=read(d/'shared.tsv')
    genes=sorted(set(t['gene']for t in panel)-exc)
    pairs=[];drift=[];raw=[]
    for q in ['n','high']:
        matrix={(t['gsm'],t['run_order'],t['gene']):int(t[q]) for t in panel}
        split={t['gsm']:abs(float(t['standardized']))for t in read(d/'split.tsv')if t['gene']=='Atp2b2'and t['quality']==q}
        for minimum in (1,100):
            sel=[g for g in genes if all(matrix.get((*k,g),0)>=minimum for k in n)]
            a,b=[np.log2(np.array([[matrix[k,j,g]/n[k,j]for g in sel]for k in keys]))for j in ('1','2')]
            delta=b-a
            shifts=np.median(delta,axis=1)
            dist=np.median(abs(delta-shifts[:,None]),axis=1)
            assert len(set(dist))==len(dist) and len(set(split.values()))==len(keys)
            rank=lambda x:np.argsort(np.argsort(-np.array(x)))+1
            r1,r2=rank(dist),rank([split[k]for k in keys])
            rho=np.corrcoef(r1,r2)[0,1]
            for i,k in enumerate(keys):
                drift.append([q,minimum,len(sel),k,float(shifts[i]),float(dist[i]),r1[i],split[k],r2[i],float(rho)])
            for region in ('all','WT','P47T'):
                ids=[i for i,k in enumerate(keys)if region=='all' or groups[k]==region]
                def z(y):
                    x=y[ids,:]
                    assert x.std(axis=0).min()>1e-10
                    return (x-x.mean(axis=0))/x.std(axis=0)
                c=np.corrcoef(z(a),z(b))[:len(ids),len(ids):]
                assert np.isfinite(c).all()
                for direct,u in [('forward',c),('reverse',c.T)]:
                    for i,k in enumerate(ids):
                        best=max(np.delete(u[i,:],i))
                        pairs.append([q,minimum,len(sel),region,direct,keys[k],float(u[i,i]),float(best),int(1+sum(u[i]>u[i,i])),keys[ids[u[i].argmax()]]])
        for mate,src in [('R1','observed'),('R2','other_mate')]:
            obs={(t['gsm'],t['run_order'],t['role']):int(t[q]) for t in read(d/(src+'.tsv'))if t['gene']=='Atp2b2'}
            for k in selection(d):
                for j in ('1','2'):
                    x,y,u,v=[obs[k,j,r]for r in ['enter','skip','short_entry','up']]
                    s=next(t for t in read(d/'selected.tsv')if t['gsm']==k and t['mate']==mate and t['quality']==q and t['gene']=='Atp2b2')
                    assert (x,y+u)==(int(s['inc_'+j]),int(s['alt_'+j]))
                    raw.append([q,mate,k,j,n[k,j],x,y+u,v,*[1e6*count/n[k,j]for count in (x,y+u,x+y+u,v)]])
    save(d/'run_match.tsv','quality minimum genes group order gsm own best_other rank nearest',pairs)
    save(d/'run_drift.tsv','quality minimum genes gsm median_shift median_abs_centered rank_global abs_z rank_local rho',drift)
    save(d/'run_local.tsv','quality mate gsm order reads entry other upstream entry_rpm other_rpm total_rpm upstream_rpm',raw)
if __name__=='__main__':main(Path(sys.argv[1]))
