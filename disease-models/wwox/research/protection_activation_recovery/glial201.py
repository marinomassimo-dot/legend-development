"""Source and state sensitivity in the two published P17 hippocampal pools.
From repository root, python3 /path/to/glial201.py OUTPUT
"""
from panel200 import *
import importlib.util
import glia176 as original
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
targets="Kcnj10 Slc2a1 Slc16a1 Gjc2 Gja1 Gjb6 Slc2a3 Slc16a7 Slc16a3 Ckb Slc25a25 Kcnj16 Aqp4 Bsg Gjb1".upper().split()
a={'Astro':'Aldh1l1 Slc1a3 Hepacam Sox9','Endo':'Pecam1 Cldn5 Kdr Flt1','Exc':'Slc17a7 Camk2a Satb2 Neurod6',
   'Inh':'Gad1 Gad2 Slc32a1 Dlx1','Oligo':'Sox10 Olig2 Olig1 Qk','Myeloid':'P2ry12 Cx3cr1 Tyrobp Csf1r','Mural':'Rgs5 Pdgfrb Vtn Abcc9'}
b={'Astro':'Slc1a2 Glul Gfap Clu','Endo':'Erg Cdh5 Tek Esam','Exc':'Slc17a6 Grin2b Tbr1 Slc30a3',
   'Inh':'Slc6a1 Lhx6 Erbb4 Dlx5','Oligo':'Plp1 Cnp Nkx2-2 Gpr17','Myeloid':'Aif1 Hexb Ctss Trem2','Mural':'Kcnj8 Acta2 Des Mcam'}
mix={k:a[k]+' '+b[k]for k in a}
stage={'early':'Pdgfra Vcan Bcas1 Enpp6','late':'Myrf Mag Mog Opalin','reactive':'Vim Serpina3n Lcn2 C3','vascular':'Mfsd2a Abcb1a Slco1a4 Slc7a5'}
annot=' '.join(list(mix.values())+list(stage.values())).upper().split()
assert not set(targets)&set(annot)and len(set(annot))==len(annot)
def extract():
    spec=importlib.util.spec_from_file_location('public_reader',original.READER)
    r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
    paths=r.check_inputs()
    ori=original.TARGETS,original.PANELS
    try:
        original.TARGETS=targets+annot
        original.PANELS={}
        x,y=[original.read(paths,arm)for arm in ('ctrl','ko')]
    finally:original.TARGETS,original.PANELS=ori
    d=np.r_[x[0],y[0]]
    group=np.arange(len(d))>=len(x[0])
    z=np.concatenate((x[1],y[1]),axis=1).T
    return d,group,z
def classify(z):
    def hits(s):
        ii=[(annot.index(g)+len(targets))for g in s.upper().split()]
        return np.sum(z[:,ii]>0,axis=1)
    states={k:hits(s)for k,s in stage.items()}
    for key,panel in [('A',a),('B',b),('AB',mix)]:
        cnt=np.stack([hits(s)for s in panel.values()])
        for threshold in (2,3):
            passes=cnt>=threshold
            classes=np.array(list(panel))[passes.argmax(0)]
            label=np.where(passes.sum(0)==1,classes,np.where(passes.sum(0)>1,'Mixed','Other'))
            yield key+str(threshold),label,states
def compare(d,g,z,out):
    sig=z[:,:len(targets)]
    mean=1e6*sig/d[:,None]
    det=sig>0
    source=[];by=[];state=[]
    for rules,level,s in classify(z):
        for cell in list(a)+['Mixed','Other','All']:
            mask=(level==cell)if cell!='All'else np.ones(len(d),bool)
            for i in [0,1]:
                sel=mask&(g==i)
                num=sig[sel].sum(0);tot=sig[g==i].sum(0)
                c=mean[sel].mean(0) if sel.any() else np.full(len(targets),np.nan)
                for k,v in enumerate(targets):
                    source.append([rules,cell,i,sel.sum(),v,int(num[k]),det[sel,k].sum(),int(tot[k]),num[k]/tot[k]if tot[k]else np.nan,c[k]])
            if cell not in ('Astro','Endo','Oligo')or not mask.any():continue
            local={'Oligo':(s['early']>0)+2*(s['late']>0),'Astro':s['reactive']>0,'Endo':s['vascular']>0}[cell]
            for t in np.unique(local):
                for i in (0,1):
                    ix=(local==t)&mask&(g==i)
                    for k,v in enumerate(targets):
                        state.append([rules,cell,int(t),i,ix.sum(),v,int(sum(sig[ix,k])),mean[ix,k].mean()if ix.any()else np.nan])
            for bins in (1,5,10):
                q=np.searchsorted(np.quantile(d[mask],np.arange(1,bins)/bins),d)
                for split in (0,1):
                    strata=q+bins*local*split
                    count=np.bincount(2*strata[mask]+g[mask],minlength=bins*8).reshape(-1,2)
                    w=count.min(1)
                    if w.sum()==0:continue
                    rows=[]
                    for i in (0,1):
                        ix=np.flatnonzero(mask&(g==i))
                        v=w[strata[ix]]/count[strata[ix],i]
                        cpm=np.average(mean[ix],weights=v,axis=0)
                        pooled=np.dot(v,sig[ix])/np.dot(v,d[ix])*1e6
                        rows.append((cpm,pooled,sig[ix[v>0]].sum(0)))
                    for k,name in enumerate(targets):
                        u,v=rows
                        by.append([rules,cell,bins,split,w.sum(),name,int(u[2][k]),int(v[2][k]),u[0][k],v[0][k],
                                   v[0][k]/u[0][k]if u[0][k]>0 else np.nan,v[1][k]/u[1][k]if u[1][k]>0 else np.nan])
    save(out,'origin','panel group loss size gene UMI detected total share mean_CPM',source)
    save(out,'support','panel group bins split weight gene counts_control counts_loss control_CPM loss_CPM ratio pooled_ratio',by)
    save(out,'stage','panel group state loss n gene UMI mean_CPM',state)
if __name__=='__main__':compare(*extract(),Path(sys.argv[1]))
