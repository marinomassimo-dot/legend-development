"""One mouse P17 pooled GSE158684 matrix per arm. Weight nuclei within common support.
No between-animal estimates. Control-gene frequencies are sensitivity checks, never p-values.
"""
from pathlib import Path
import numpy as np, gzip, hashlib, csv, sys, collections
from fraction_tables import emit

E='SLC17A7 CAMK2A SATB2 NEUROD6'.split()
I='GAD1 GAD2 SLC32A1 LHX6'.split()
CA='FOXP1 WFS1 GPR161 ADCY8 NDST3 CHRNA5 LDB2 PTPRU NTM'.split()
panel='WWOX NMNAT2 NMNAT1 NMNAT3 NAMPT SARM1 NADSYN1 NAPRT NMRK1 NMRK2 CD38 PARP1 PARP2 PNP SLC25A51 MAP3K12 SIRT1 SIRT2 QPRT NADK NADK2 ENPP1 NT5E CD157 BST1 NUDT12 NOCT SYN1 SNAP25 SYT1 RBFOX3'.split()
markers=set(panel+E+I+CA+'DCX SOX11 CALB1 PROX1 ALDH1L1 AQP4'.split())
def read(root):
    data=[]
    for arm in ['ctrl','ko']:
        def lines(name):
            p=next(root.glob('*_'+arm+'_filtered_'+name+'*.gz'))
            print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
            return gzip.open(p,'rt')
        with lines('features') as f:labels=[x.split('\t')[1].strip().upper() for x in f]
        if not data: genes=sorted(set(labels))
        else: assert ordered==labels
        ordered=labels
        idx=dict(zip(genes,range(len(genes))))
        g=np.array([idx[x] for x in labels])
        with lines('matrix') as f:
            n,m,nnz=map(int,next(x for x in f if not x.startswith('%')).split())
            assert n==len(labels)
            a=np.zeros((len(genes),m),dtype=np.int16)
            seen=0
            while b:=f.readlines(4_000_000):
                i,j,x=np.fromstring(' '.join(b),sep=' ',dtype=np.int32).reshape(-1,3).T
                assert x.max()<32000
                np.add.at(a,(g[i-1],j-1),x)
                seen+=len(x)
            assert seen==nnz and a.min()>=0
        data.append(a)
    return genes,idx,np.concatenate(data,axis=1),np.arange(sum(x.shape[1] for x in data))>=data[0].shape[1],collections.Counter(labels)

def selections(a,idx,ko):
    counts=lambda names:(a[[idx[x] for x in names]]>0).sum(axis=0)
    hit=lambda x:a[idx[x]]>0
    u=a.sum(axis=0)
    assert np.all(u>0)
    e,i,nc=map(counts,[E,I,CA])
    mature=hit('DCX')|hit('SOX11')
    state=hit('PROX1').astype(int)+2*mature+4*hit('CALB1')+8*np.minimum(nc,3)
    broad=(e>=2)&(i<2)
    for name,pick,k,features in [
        ('E_unmatched',broad,0,0),('E_depth',broad,2,0),('E_state',broad,2,state),
        ('E_fine',broad,5,state),('E_strict',(e>=3)&(i==0),2,state),
        ('E_CA',broad&~hit('PROX1')&(nc>=2),2,state),
        ('E_DG',broad&hit('PROX1'),2,state),('E_early',broad&mature,2,state),
        ('E_late',broad&~mature,2,state),
        ('I_state',(i>=2)&(e<2),2,2*mature+4*hit('CALB1')),
        ('I_strict',(i>=3)&(e==0),2,2*mature+4*hit('CALB1')),
        ('astro',hit('ALDH1L1')&hit('AQP4')&(e<2)&(i<2),2,0),
        ('others',(e<2)&(i<2),2,0),('total',u>0,0,0)]:
        code=np.floor(k*np.log2(u)).astype(int)*32+features
        nt=np.array([np.bincount(code[pick&mask],minlength=code.max()+1) for mask in [~ko,ko]])
        w=np.minimum(*nt)[code]/np.maximum(1,nt[ko.astype(int),code])*pick
        if not k:w=pick.astype(float)
        yield name,pick,code,w,u

def totals(a,m):
    return np.concatenate([a[k:k+600].astype(float)@m for k in range(0,len(a),600)])
def fmt(x):return round(float(x),6) if np.isfinite(x) else ''
def ratio(x,y):return fmt(x/y) if y>0 else ''
def run(root):
    genes,idx,a,ko,copies=read(root)
    single=np.array([x not in markers and copies[x]==1 for x in genes])
    stats=[]; res=[]; peer=[]; shifts=[]; rel=[]
    sels=list(selections(a,idx,ko))
    ws=np.stack([w*group for _,_,_,w,_ in sels for group in (~ko,ko)],axis=1)
    allcounts=totals(a,ws)
    for j,(name,pick,code,w,u) in enumerate(sels):
        use=w>0
        m=ws[:,2*j:2*j+2]
        n=m.sum(axis=0)
        pool=u@m
        assert np.all(n>0)
        stats.append([name,*[int(sum(pick&group))for group in [~ko,ko]],*[int(sum(use&group))for group in [~ko,ko]],*map(fmt,n),*map(fmt,n*n/(m*m).sum(0)),*map(fmt,pool/n),len(set(code[use]))])
        c=allcounts[:,2*j:2*j+2]
        y=1e6*c/pool
        base=(y[:,0]+y[:,1])/2
        asym=np.divide(y[:,1]-y[:,0],2*base,out=np.zeros(len(y)),where=base>0)
        if name in ['E_state','I_state','E_fine','E_depth','E_strict']:
            mp=np.stack([m[:,0]/n[0],m[:,1]/n[1]],axis=1)
            freq=totals(a>0,mp)
        for g in panel:
            if g not in idx:continue
            k=idx[g]
            x=a[k]
            pos=(x>0)@m
            raw=[x[use&group].sum() for group in [~ko,ko]]
            detected=[sum((x>0)&use&group) for group in [~ko,ko]]
            res.append([name,g,copies[g],*raw,*detected,*map(fmt,c[k]),*map(fmt,y[k]),ratio(y[k,1],y[k,0]),ratio(pos[1]/n[1],pos[0]/n[0]),*[ratio(c[k,t],pos[t]) for t in (0,1)]])
            if min(raw)<5:continue
            if name in ['E_state','I_state','E_fine','E_depth','E_strict']:
                detected_mean=freq.mean(axis=1)
                for scale in [1.1,1.25,1.5]:
                    eligible=single&(base>=base[k]/scale)&(base<=base[k]*scale)&(detected_mean>=detected_mean[k]/scale)&(detected_mean<=detected_mean[k]*scale)
                    peer.append([name,g,scale,sum(eligible),sum(eligible&(asym<=asym[k]+1e-12)),sum(eligible&(asym>=asym[k]-1e-12))])
        for g,h in [('NAMPT','NMNAT2'),('SARM1','NMNAT2'),('NADSYN1','NMNAT2'),('NADSYN1','NAMPT'),('NMNAT2','SYN1'),('NMNAT2','SARM1')]:
            t,b=idx[g],idx[h]
            if np.all(c[[t,b]]>0):rel.append([name,g,h,*map(fmt,y[t]/y[b]),fmt((y[t,1]/y[b,1])/(y[t,0]/y[b,0]))])
        for g in ('NAMPT','NMNAT2','NADSYN1','SARM1'):
            ranges=[]
            for stratum in set(code[use]):
                keep=use&(code!=stratum)
                if not keep.any():continue
                z=(a[idx[g],keep]@m[keep])/(u[keep]@m[keep])
                if z[0]>0:ranges.append(z[1]/z[0])
            if ranges:shifts.append([name,g,len(ranges),fmt(min(ranges)),fmt(max(ranges))])
    emit('overlap','subset allCtrl allKO usedCtrl usedKO massCtrl massKO essCtrl essKO meanDepthCtrl meanDepthKO strata',stats)
    emit('genecheck','subset symbol rows ctrlUMI koUMI ctrlPos koPos wtCtrlUMI wtKoUMI CPMctrl CPMko FC ratioDetection ctrlConditional koConditional',res)
    emit('context_genes','subset symbol factor matched lessOrEqual greaterOrEqual',peer)
    emit('pair_shift','subset numerator denominator ctrl ko ratio',rel)
    emit('omit_stratum','subset symbol omissions min max',shifts)
if __name__=='__main__':run(Path(sys.argv[1]))
