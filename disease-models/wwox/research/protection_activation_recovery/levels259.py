"""Descriptive transfer of aggregate total expression. Distinct from event support."""
from pathlib import Path
from collections import defaultdict
import numpy as np
from pt259 import rows,targets
from align259 import effects,check
from interaction249 import dump
import sys,gzip,csv
def main(src,cache,o):
    check(cache)
    it=rows(src,'TPM_CPM');h=next(it)[1:]
    ix=[h.index(t) for t in ['WT_F_1','WT_F_2','WT_F_3','KO_F_1','KO_M_3','KO_M_4']]
    values={k:np.array(obs,float)[ix]for k,*obs in it}
    ids={};names={}
    with gzip.open(cache/'gtf.gz','rt')as f:
        for line in f:
            if '\ttranscript\t' not in line or 'gene_name "'not in line:continue
            k=line.split('gene_id "')[1].split('"')[0]
            if k not in values:continue
            ids[line.split('transcript_id "')[1].split('"')[0]]=k
            names[k]=line.split('gene_name "')[1].split('"')[0]
    detail=[];panel=[]
    for study,cohorts in [('158681',{'S_H':('S_Ctrl_','S_KO_'),'N_H':('N_Ctrl_','N_KO_'),'whole_H':('WT_','KO_')}),('158682',{'S_C':('CRTX_S_Ctrl_','CRTX_S_KO_')})]:
        with gzip.open(next(cache.glob('GSE'+study+'_*.gz')),'rt')as f:
            it=csv.reader(f,delimiter='\t');h=next(it)[3:];m=defaultdict(lambda:np.zeros(len(h)))
            for row in it:
                t=row[0].split('.')[0]
                if t in ids:m[ids[t]]+=np.array(row[3:],float)
        for group,(ctrl,loss)in cohorts.items():
            first=[j for j,x in enumerate(h)if x.startswith(ctrl)]
            second=[j for j,x in enumerate(h)if x.startswith(loss)]
            assert min(len(first),len(second))>=2
            g=[k for k in sorted(m)if min(values[k])>0 and min(m[k][first+second])>0]
            xa=np.array([values[k]for k in g])
            ya=np.array([m[k][first+second]for k in g])
            for i,k in enumerate(g):
                if names[k].upper()in targets:
                    detail.append([group,names[k],k,min(xa[i]),min(ya[i]),*effects(*np.split(np.log2(xa[i]),[3])),*effects(*np.split(np.log2(ya[i]),[len(first)]))])
            for cutoff in (1,10):
                fit=(xa.min(1)>=cutoff)&(ya.min(1)>=cutoff)
                x,y=np.log2(xa[fit]),np.log2(ya[fit]);n=len(first)
                for shift in ('none','median'):
                    a=x[:,3:].mean(1)-x[:,:3].mean(1);b=y[:,n:].mean(1)-y[:,:n].mean(1)
                    if shift=='median':a-=np.median(a);b-=np.median(b)
                    for block in ('retain','omit_three'):
                        selected=np.array([block=='retain' or names[k]not in ('Ppp3ca','Nptn','Slc4a4')for k in g])[fit]&(a*b!=0)
                        a1=a[selected];b1=b[selected]
                        same=(a1*b1>0).sum();exp=np.mean(a1>0)*np.mean(b1>0)+np.mean(a1<0)*np.mean(b1<0)
                        panel.append([group,cutoff,shift,block,len(a1),same,same/len(a1),exp,np.corrcoef(a1,b1)[0,1]])
    dump(o/'tally259.tsv','model gene id min_sorted min_bulk dLog_sorted sorted_omit_low sorted_omit_high dLog_bulk bulk_omit_low bulk_omit_high',detail)
    dump(o/'levels259.tsv','model min_TPM centering block genes same fraction independent_margins pearson',panel)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
