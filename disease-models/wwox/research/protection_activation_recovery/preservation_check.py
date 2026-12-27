"""Challenge selected bulk hits with different denominators, nuclear state and mosaic comparisons."""
from pathlib import Path
import sys, gzip, hashlib, json
import numpy as np
from preservation import inputs, effect, HERE
import coupling
import branch
from pv_transfer import save, load

TEST="Mpc2 Gclm Slc1a1 Slc16a7 Mpc1 Pvalb Kcnq2 Kcnq3 Sirt3 Bdh1 Oxct1 Acat1 Kcnj11 Abcc8 Adora1 Kcnj6 Wwox Gss Kcnc1 Kcnc2".split()
CHECKS=[
 ("KCNJ10","OLIG1 OLIG2 SOX10"),("KCNJ10","ALDH1L1 SOX9 HEPACAM"),("KCNJ10","MYRF OPALIN CLDN11"),
 ("KCNQ2 KCNQ3","CNTNAP1 CNTN1 SPTBN4 ANK3 SCN8A"),("KCNQ2 KCNQ3","ANK3"),
 ("CNTNAP1","ANK3 SPTBN4 SCN8A"),("SCN8A","ANK3 SPTBN4"),
 ("SLC1A1 SLC16A7","SLC2A3 SLC12A5 SLC6A8 SLC17A7 ATP1A3"),
 ("SLC1A1 SLC16A7","GRIA2 GRIA3"),("SLC16A7","EMB"),("SLC16A1","MYRF OPALIN CLDN11"),
 ("SLC1A1 SLC16A7","SYN1 SNAP25 SYT1 MAP2"),("SLC1A1 SLC16A7","NEFL NEFM TUBB3 RBFOX3"),
 ("SLC1A1 SLC16A7","SLC2A3 SLC6A8 ATP1A3"),
 ("MAG","PLP1 MBP MOG"),("MAG","MYRF OPALIN CLDN11"),("MAG","OLIG1 OLIG2 SOX10"),
 ("MBP PLP1 MAG MOG","MYRF OPALIN CLDN11"),("MBP PLP1 MAG MOG","BCAS1 ENPP6 TCF7L2"),
 ("GCLM","GCLC"),("GCLM","GSS"),("MPC2","MPC1"),("MPC2","CS MDH2 SDHA NDUFS1 VDAC1"),
 ("SLC16A7","LDHB"),("KCNQ2 KCNQ3","ANK3 SPTBN4 SCN8A"),("KCNQ2 KCNQ3","KCNJ3 KCNJ6"),
 ("PVALB KCNC1 KCNC2 GJD2","GAD1 GAD2 SLC32A1"),("KCNJ11","ABCC8"),("PVALB","GAD1 GAD2"),
 ("SIRT3","CS MDH2 SDHA NDUFS1 VDAC1"),("SLC1A1","GCLC"),("ADORA1","KCNJ6")]
def within(cache,out):
    results=[]
    for model,x,genes,ko,sex in inputs(cache):
        values={g:np.log2(v) for g,v in zip(genes,x) if min(v)>0}
        for target,base in CHECKS:
            d=target.split()+base.split()
            if all(g in values for g in d):
                ratio=lambda gs:np.mean([values[g] for g in gs.split()],axis=0)
                y=ratio(target)-ratio(base)
                result=effect(y,ko,sex)
                for s in [0,1]:
                    mask=sex==s
                    result.append(2**(y[mask&ko].mean()-y[mask&~ko].mean()) if len(set(sex))==2 else 'NA')
            else:
                result=['NA']*7
            results.append([model,target,base,*result])
    save(out/'preservation_checks.tsv','model target reference fold omit_min omit_max finite_omissions unstratified female male',results)


def nuclei(cache,out):
    paths=[]
    for line in (HERE/'preservation_nuclei.sha256').read_text().splitlines():
        sha,name=line.split()
        assert hashlib.sha256((cache/name).read_bytes()).hexdigest()==sha
        paths.append(cache/name)
    gates={"exc":"SLC17A7 CAMK2A SATB2 RBFOX3","inh":"GAD1 GAD2 SLC32A1","astro":"AQP4 ALDH1L1 SLC1A3 GLUL","ol":"OLIG1 OLIG2 SOX10"}
    states={"exc":["DCX SOX11","CALB1","PROX1","WFS1","GRIK4"],"ol":["MYRF OPALIN CLDN11","PDGFRA CSPG4 VCAN","BCAS1 ENPP6 TCF7L2"]}
    subjects=[g.upper() for g in TEST]+['MAG','MOG','PLP1','MBP','GCLC','KCNJ10','ANK3','SPTBN4','SCN8A','CNTNAP1','CNTN1','GRIA2','GRIA3','SLC16A1']
    names=sorted(set(subjects+"SLC2A3 SLC12A5 SLC6A8 SLC17A7 ATP1A3 GRIA2 GRIA3 SYN1 SNAP25 SYT1 MAP2".split()+' '.join(list(gates.values())+sum(states.values(),[])).split()))
    d0,a=load(paths,'ctrl',names)
    d1,b=load(paths,'ko',names)
    d,v=np.r_[d0,d1],np.vstack([a,b])
    ko=(np.arange(len(d))>=len(d0)).astype(int)
    def hits(nameset):
        return v[:,[names.index(g) for g in nameset.split()]]>0
    flags={k:hits(s) for k,s in gates.items()}
    multi=np.sum([f.sum(1)>=2 for f in flags.values()],axis=0)
    records=[]
    joint=[]
    for label,f in flags.items():
        for minimum in [2,3]:
            keep=(f.sum(1)>=minimum)&(multi==1)&(d>=500)
            y=ko[keep]
            cuts=np.quantile(d[keep],np.arange(1,11)/10)[:-1]
            bands=np.searchsorted(cuts,d[keep],side="right")
            identity=np.c_[bands,f[keep]]
            designs={"identity":identity}
            if label in states:
                stage=np.column_stack([hits(state).any(1)[keep] for state in states[label]])
                designs["state"]=np.c_[identity,stage]
            for design,keys in designs.items():
                _,idx=np.unique(keys,axis=0,return_inverse=True)
                idx=idx.ravel()
                ns=np.bincount(2*idx+y,minlength=2*(idx.max()+1)).reshape(-1,2)
                w=ns.min(1)[idx]/ns[idx,y]
                if w.sum()==0:
                    continue
                if label=="exc":
                    for sub,subset in [("all",np.ones(len(y),bool)),("Prox1_detected",hits("PROX1").any(1)[keep]),("other",~hits("PROX1").any(1)[keep])]:
                        if sub!="all" and design!="state":
                            continue
                        # Partition only on a matched marker.
                        u=w*subset
                        W=np.bincount(y,weights=u)
                        assert np.isclose(*W)
                        q=v[keep][:,[names.index(g) for g in ("SLC1A1","SLC16A7")]]
                        both=(q>0).all(1)
                        rates=np.bincount(y,weights=u*both)/W
                        expect=[]
                        for i in [0,1]:
                            ix=(y==i)&(u>0)
                            _,stratum=np.unique(np.c_[bands[ix],hits("PROX1").any(1)[keep][ix]],axis=0,return_inverse=True)
                            stratum=stratum.ravel()
                            den=np.bincount(stratum,weights=u[ix])
                            p=[np.bincount(stratum,weights=u[ix]*b)/den for b in (q[ix]>0).T]
                            expect.append((p[0]*p[1]*den).sum()/W[i])
                        for base in ["SLC2A3 SLC12A5 SLC6A8 SLC17A7 ATP1A3","GRIA2 GRIA3","SYN1 SNAP25 SYT1 MAP2","SLC2A3 SLC6A8 ATP1A3"]:
                            def fold(g):
                                val=v[keep,names.index(g)]
                                m=np.bincount(y,weights=u*val*1e6/d[keep])
                                return m[1]/m[0]
                            f1,f2=fold("SLC1A1"),fold("SLC16A7")
                            den=np.exp(np.mean([np.log(fold(g)) for g in base.split()]))
                            joint.append([minimum,design,sub,base,int(round(W[0])),*rates,f1,f2,den,(f1*f2)**.5/den,*expect])
                for gene in subjects:
                    q=v[keep,names.index(gene)]
                    raw=np.bincount(y[w>0],weights=q[w>0]).astype(int)
                    cpm=np.bincount(y,weights=w*q*1e6/d[keep])/(w.sum()/2)
                    pooled=np.bincount(y,weights=w*q)/np.bincount(y,weights=w*d[keep])
                    folds=[z[1]/z[0] if min(z)>0 else 'NA' for z in [cpm,pooled]]
                    records.append([label,minimum,design,gene,*np.bincount(y[w>0]),int(ns.min(1).sum()),*raw,*folds])
    save(out/'preservation_joint.tsv','min scheme subset reference weight detected_both_ctrl detected_both_loss SLC1A1 SLC16A7 denominator pair_over_ref independent_ctrl independent_loss',joint)
    save(out/'preservation_nuclei.tsv','cell min scheme gene ctrl_n loss_n weight ctrl_UMI loss_UMI fold pooled',records)


def mosaic(folder,out):
    branch.inputs(folder)
    idx=json.loads((folder/'index.json').read_text())
    for line in (HERE/'preservation_extra.sha256').read_text().splitlines():
        digest,name=line.split()
        if not (folder/name).exists():
            branch.get(folder,name,'exprMatrix.bin',idx[name[:-4]])
        assert hashlib.sha256((folder/name).read_bytes()).hexdigest()==digest
    branch.PANEL=TEST
    x,cat,lit,depth,arms,targets,hip,pv,cortex,_,_=branch.data(folder)
    results=[]
    for name,region in [('HIP',hip),('CTX',cortex),('CTX_PV',pv)]:
        use=region&((arms==0)|(arms>=len(targets)-2))
        a=np.where(arms[use]==0,0,arms[use]-len(targets)+3)
        for nb in (3,5,10):
            band=np.searchsorted(np.quantile(depth[use],np.arange(1,nb)/nb),depth[use])
            _,s=np.unique(np.column_stack([cat[use],band]),axis=0,return_inverse=True)
            s=s.ravel()
            sizes=np.bincount(3*s+a,minlength=3*(s.max()+1)).reshape(-1,3)
            w=sizes.min(1)[s]/sizes[s,a]
            for i,g in enumerate(TEST):
                z=x[use,i]
                avg=np.bincount(a,weights=w*z*1e6/depth[use])/(w.sum()/3)
                total=np.bincount(a[w>0],weights=z[w>0]).astype(int)
                results.append([name,nb,g,int(sizes.min(1).sum()),*total,avg[0]/avg[1:].mean() if min(avg[1:])>0 else 'NA'])
    save(out/'preservation_mosaic.tsv','region bands gene weight guide_UMI non_UMI safe_UMI fold',results)


if __name__=="__main__":
    cache,folder,out=map(Path,sys.argv[1:])
    out.mkdir(exist_ok=True,parents=True)
    within(cache,out)
    nuclei(cache,out)
    mosaic(folder,out)
