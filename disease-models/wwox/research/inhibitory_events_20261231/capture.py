"""One filtered GSE158684 hippocampal count matrix per arm. Same lineage panels as
glial201 except for one disclosed substitution in a sensitivity that tests Slc6a1.
"""
import numpy as np,gzip,os,sys,hashlib,csv
from pathlib import Path
from slots import dump
from collections import Counter
A={'Astro':'Aldh1l1 Slc1a3 Hepacam Sox9','Endo':'Pecam1 Cldn5 Kdr Flt1','Exc':'Slc17a7 Camk2a Satb2 Neurod6',
   'Inh':'Gad1 Gad2 Slc32a1 Dlx1','Oligo':'Sox10 Olig2 Olig1 Qk','Myeloid':'P2ry12 Cx3cr1 Tyrobp Csf1r','Mural':'Rgs5 Pdgfrb Vtn Abcc9'}
B={'Astro':'Slc1a2 Glul Gfap Clu','Endo':'Erg Cdh5 Tek Esam','Exc':'Slc17a6 Grin2b Tbr1 Slc30a3',
   'Inh':'Dlx2 Lhx6 Erbb4 Dlx5','Oligo':'Plp1 Cnp Nkx2-2 Gpr17','Myeloid':'Aif1 Hexb Ctss Trem2','Mural':'Kcnj8 Acta2 Des Mcam'}
targets='Slc6a1 Slc6a11 Gja1 Gjb6 Maob Adora1 Gabrd Gabra5 Adk Best1'.upper().split()
assert not (set(' '.join([*A.values(),*B.values()]).upper().split())&set(targets))
react='Vim Serpina3n Lcn2 C3'
extended=react+' Gfap Cd44 Osmr Timp1'
root=Path(__file__).resolve().parents[1]
def inputs(folder):
    for line in (root/'inhibitory_window_20261231'/'nuc.sha256').read_text().splitlines():
        h,f=line.split();assert hashlib.sha256((folder/f).read_bytes()).hexdigest()==h
def load(folder):
    inputs(folder)
    from scipy.sparse import csr_matrix,hstack
    data=[]
    for arm,m in [('ctrl',3182),('ko',2920)]:
        f=folder/('GSE158684_'+arm+'_filtered_features.tsv.gz')
        with gzip.open(f,'rt')as h:labels=[x.split('\t')[1].strip().upper()for x in h]
        if not data:
            ref=labels;genes=sorted(set(ref));index={k:i for i,k in enumerate(genes)}
            mapping=np.array([index[v]for v in ref])
        assert ref==labels
        with gzip.open(folder/f.name.replace('features.tsv','matrix.mtx'),'rt')as h:
            n,u,nnz=map(int,next(x for x in h if not x.startswith('%')).split())
            assert n==len(labels) and m==u
            parts=[]
            while block:=h.readlines(4000000):
                parts.append(np.fromstring(' '.join(block),sep=' ',dtype=np.int32).reshape(-1,3))
            block=np.concatenate(parts);del parts
            assert len(block)==nnz and block.min()>0
            x,y,z=block.T
            mat=csr_matrix((z,(mapping[x-1],y-1)),shape=(len(genes),m))
            assert mat.sum()==z.sum()
            data.append(mat)
    z=hstack(data,format='csr')
    return genes,z,np.arange(z.shape[1])>=3182
def arrays(genes,z):
    keys=set((' '.join([*A.values(),*B.values(),extended,*targets,'Rbfox3 Snap25 Syt1 Syn1 Dcx Sox11 Pvalb Sst Slc17a7'])).upper().split())
    lookup={g:z[genes.index(g)].toarray().ravel()for g in keys}
    def hits(s):return np.sum([lookup[k]>0 for k in s.upper().split()],axis=0)
    return z.sum(0).A1,lookup,hits
def assign(hits,legacy=False):
    b=dict(B)
    if legacy:b['Inh']=b['Inh'].replace('Dlx2','Slc6a1')
    for key,panel in [('A',A),('B',b),('AB',{g:A[g]+' '+b[g]for g in A})]:
        n=np.stack([hits(s)for s in panel.values()])
        for t in (2,3):
            passes=n>=t
            label=np.array(list(panel))[passes.argmax(0)]
            yield key+str(t),np.where(passes.sum(0)==1,label,np.where(passes.sum(0)>1,'Mixed','Other'))
def weights(ok,d,g,bins,state):
    h=np.searchsorted(np.quantile(d[ok],np.arange(1,bins)/bins),d)+bins*state
    raw=np.bincount(h[ok]*2+g[ok],minlength=(1+h.max())*2).reshape(-1,2)
    overlap=raw.min(1)
    w=ok*overlap[h]/raw[h,g.astype(int)].clip(1)
    assert np.isclose(w[g].sum(),overlap.sum()) and np.isclose(w[~g].sum(),overlap.sum())
    return h,w,int(overlap.sum())
def serial(x):
    return {k:(round(float(v),8)if np.isfinite(v)else 'NA')if isinstance(v,(float,np.floating))else v for k,v in x.items()}
def ratio(a,b):return a/b if b else np.nan
def stats(v,d,sel,w):
    r=v[sel];a=w[sel];s=r>0
    return dict(n=int(sel.sum()),umi=int(r.sum()),pos=int(s.sum()),hit=np.average(s,weights=a),cpm=np.average(r*1e6/d[sel],weights=a),
            positive=np.average(r[s]*1e6/d[sel][s],weights=a[s])if s.any() else np.nan)
def co(x,y,sel,w,h):
    u=x[sel]>0;v=y[sel]>0;a=w[sel];z=h[sel]
    expected=np.average((np.bincount(z,u)*np.bincount(z,v)/np.bincount(z).clip(1)**2)[z],weights=a)
    mean=np.average(u&v,weights=a)
    return dict(both=int((u&v).sum()),joint=mean,expected=expected,extra=mean-expected)
def combine(r,s,fold):
    out={}
    for k in r:
        out['ctl_'+k]=r[k];out['ko_'+k]=s[k]
        if k in fold:out['fold_'+k]=ratio(s[k],r[k])
    return out
def run(folder,out):
    genes,z,g=load(folder);d,X,hits=arrays(genes,z)
    reference={}
    with (root/'protection_activation_recovery'/'astro217.tsv').open()as f:
        for x in csv.DictReader(f,delimiter='\t'):
            if x['gene']=='SLC6A11' and x['bins']=='5' and x['reactive']=='1':reference[x['gate']]=x
    old=[]
    reactive=(hits(react)>0).astype(int)
    for k,L in assign(hits,True):
        h,w,t=weights(L=='Astro',d,g,5,reactive)
        row=reference[k];assert t==int(row['weight'])
        for j,arm in [(0,'wt'),(1,'ko')]:
            st=stats(X['SLC6A11'],d,(w>0)&(g==j),w)
            assert st['umi']==int(row[arm+'_umi'])and st['n']==int(row[arm+'_cells'])
            assert abs(float(row[arm+'_cpm'])-st['cpm'])<1e-5
            old.append(dict(gate=k,arm=arm,weight=t,**st))
    total=[];cell=[];joint=[]
    for k,L in assign(hits):
        for j in (0,1):
            names=sorted(set(L));assert sum(np.sum((L==c)&(g==j))for c in names)==np.sum(g==j)
            for c in names:
                mask=(L==c)&(g==j)
                total.append(dict(gate=k,arm=j,cls=c,n=int(mask.sum()),all_umi=d[mask].sum(),**{u:X[u][mask].sum()for u in targets}))
        for c in ['Astro','Inh','Exc']:
            ok=L==c
            for state,add,bins in [('anchor',reactive,5),('depth',0,5),('unadjusted',0,1),('ten',reactive,10),('eight',np.minimum(2,hits(extended)),5)]:
                if not ok.any():continue
                h,w,t=weights(ok,d,g,bins,add)
                if not t:continue
                pre=dict(gate=k,cls=c,mode=state,weight=t)
                sels=[(w>0)&(g==j) for j in (0,1)]
                for u in targets:
                    st=[stats(X[u],d,sel,w)for sel in sels]
                    cell.append(dict(**pre,gene=u,**combine(*st,['hit','positive','cpm'])))
                for a,b in [('SLC6A1','SLC6A11'),('SLC6A11','GJA1'),('SLC6A1','GJA1')]:
                    st=[co(X[a],X[b],sel,w,h)for sel in sels]
                    joint.append(dict(**pre,left=a,right=b,**combine(*st,[]),delta=st[1]['extra']-st[0]['extra']))
    for name,q in [('legacy',old),('membership',total),('uptake',cell),('overlap',joint)]:
        dump(out/('capture_'+name+'.tsv'),[serial(r)for r in q])
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
