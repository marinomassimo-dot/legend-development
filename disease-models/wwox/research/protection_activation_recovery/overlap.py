"""Descriptive fixed-margins co-detection, public P17 hippocampal nuclei."""
from pathlib import Path
import sys
import numpy as np
from activity import read, matched, save


def run(out):
    d,x,arm,flags,multi,state=read()
    rows=[]
    for hits in [2,3]:
        ix,w,b=matched(d,arm,flags,multi,state,'all',hits,'state')
        labels=['all','early','calb','prox1','wfs1','grik4']
        for k,key in enumerate(labels):
            for flag in ([1] if k==0 else [1,0]):
                select=np.ones(len(ix),bool) if not k else (state[ix,k-1]==flag)
                for yname in ['ARC','EGR1','FOS','NPAS4','SLC12A5']:
                    means=[]
                    for a in range(2):
                        choose=select&(arm[ix]==a)
                        j,v,z=ix[choose],w[choose],b[choose]
                        X,Y=x['NPTX2'][j],x[yname][j]
                        N=np.bincount(z)
                        A=np.bincount(z,weights=(X>0).astype(float))
                        B=np.bincount(z,weights=(Y>0).astype(float))
                        both=(X>0)&(Y>0)
                        # Fixed detection totals in each arm and exact matching cell.
                        # Each cell in one stratum carries the same weight.
                        pred=(v*A[z]*B[z]/N[z]**2).sum()
                        rawpred=np.sum(A[N>0]*B[N>0]/N[N>0])
                        mix=(v*(A[z]>0)*(B[z]>0)*(A[z]<N[z])*(B[z]<N[z])).sum()
                        cpm=[np.average(t*1e6/d[j],weights=v) for t in (X,Y)]
                        means.append(cpm)
                        rows.append([hits,key,flag,yname,a,len(j),round(v.sum()),int((X>0).sum()),int((Y>0).sum()),
                                     int(both.sum()),rawpred,v[both].sum(),pred,mix,*cpm])
                    assert rows[-1][6]==rows[-2][6]
                    for row in rows[-2:]:
                        row.extend([m2/m1 if m1 else 'NA' for m1,m2 in zip(*means)])
    save(out/'overlap.tsv','hits state on other loss n weight xdet ydet joint expected weighted_joint weighted_expected variable_weight x_cpm y_cpm x_fold y_fold',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
