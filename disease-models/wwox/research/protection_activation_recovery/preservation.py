"""Cross-model screen. Run from this directory with Python and NumPy, CACHE OUT."""
import csv, gzip, hashlib, re, sys
from pathlib import Path
from collections import defaultdict, Counter
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[3]/".claude/skills/legend-gene-compass/scripts"))
from marker_axes import panels, summarize

# Candidate and reference axes are disjoint within each comparison.
NEU = "SYN1 SNAP25 SYT1 MAP2", "NEFL NEFM TUBB3 RBFOX3"
INH = "GAD1 GAD2 SLC32A1", "SYN1 SNAP25 SYT1 MAP2"
OL = "OLIG1 OLIG2 SOX10", "PDGFRA CSPG4 VCAN"
MIT = "CS MDH2 SDHA NDUFS1 VDAC1", "SYN1 SNAP25 SYT1 MAP2"
GL = "ALDH1L1 SOX9 HEPACAM", "SLC1A2 KCNJ10 SLC4A4"
SETS = {
 "sensor":("ABCC8 KCNJ11",NEU),
 "GIRK":("KCNJ3 KCNJ6",NEU),
 "Kv7":("KCNQ2 KCNQ3",NEU),
 "A1_gain":("ADORA1 PPP1R9A RGS4",NEU),
 "adenosine":("ADK NT5E SLC29A1 SLC29A2 PANX1",GL),
 "fast":("PVALB KCNC1 KCNC2 GJD2",INH),
 "nets":("ACAN HAPLN1 TNR",INH),
 "axonal":("CNTNAP1 CNTN1 SPTBN4 ANK3 SCN8A",NEU),
 "chloride":("SLC12A5 SLC12A2",NEU),
 "myelin":("MBP PLP1 MAG MOG",OL),
 "early":("BCAS1 ENPP6 TCF7L2",OL),
 "transport":("SLC16A7 MPC1 MPC2",NEU),
 "ketones":("BDH1 OXCT1 ACAT1",MIT),
 "CoA":("PANK2 COASY SLC25A42 SLC25A16 SIRT3",MIT),
 "carbon":("SUCLA2 SUCLG1 OGDH DLST",MIT),
 "reserve":("CKMT1 CKB SLC6A8",NEU),
 "redox":("SLC1A1 GCLC GCLM GSS GSR GPX1",NEU),
 "NAD":("NAMPT NMNAT2 SARM1 SLC25A51",NEU),
 "glia":("GJA1 SLC7A11 AQP4 SNTA1",GL),
}
# With mixed functions the individual genes are the primary readout.
MODULES = {"fast","nets","myelin","early","axonal","GIRK","Kv7","ketones"}
REGIONS = {"GSE158681":[("S_HIP","S_Ctrl_","S_KO_"),("N_HIP","N_Ctrl_","N_KO_"),("KO_HIP","WT_","KO_")],
 "GSE158682":[("S_CTX","CRTX_S_Ctrl_","CRTX_S_KO_")],
 "GSE156243":[("ORG","cwt","cko")],
 "GSE215425":[("P_"+r,r+"_WT/",r+"_P47T/") for r in ["HPC","CTX","PFC","CB"]]}


def inputs(cache):
    paths={}
    for line in (HERE/"preservation.sha256").read_text().splitlines():
        digest,name=line.split()
        path=cache/name
        if hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
            raise ValueError(name)
        paths[name.split("_")[0]]=path
    coding={}
    with gzip.open(paths["Mus"],"rt") as f:
        for line in f:
            if line.startswith(">") and "transcript_biotype:protein_coding " in line:
                g=re.search(r"gene_symbol:(\S+)",line)
                if g:
                    coding[line[1:].split(".")[0]]=g[1].upper()
    for study,regions in REGIONS.items():
        with gzip.open(paths[study],"rt") as f:
            t=csv.reader(f,delimiter="\t")
            start={"GSE215425":2,"GSE156243":1}.get(study,3)
            ids=next(t)[start:]
            rows=defaultdict(lambda:np.zeros(len(ids)))
            count=Counter()
            for row in t:
                g=row[start-1].upper() if start<3 else coding.get(row[0].split(".")[0])
                if g:
                    rows[g]+=np.array(row[start:],float)
                    count[g]+=1
            X=np.array([v for g,v in rows.items() if start==3 or count[g]==1])
            genes=[g for g in rows if start==3 or count[g]==1]
        for name,c,k in regions:
            take=[j for j,s in enumerate(ids) if s.startswith((c,k))]
            ko=np.array([ids[i].startswith(k) for i in take])
            sex=np.array([int("_M" in ids[i]) if start==2 else 0 for i in take])
            assert min(ko.sum(),(~ko).sum())>=2
            yield name,X[:,take],genes,ko,sex


def effect(v,ko,sex):
    def fit(ix):
        c=[]
        for s in np.unique(sex):
            a=ix&(sex==s)
            if not (a&ko).any() or not (a&~ko).any():
                return np.nan
            c.append(v[a&ko].mean()-v[a&~ko].mean())
        return np.mean(c)
    loo=np.array([fit(np.arange(len(ko))!=i) for i in range(len(ko))])
    return [2**fit(np.ones(len(ko),bool)),2**np.nanmin(loo),2**np.nanmax(loo),
            np.isfinite(loo).sum(),2**(v[ko].mean()-v[~ko].mean())]


def run(cache,out):
    out.mkdir(exist_ok=True,parents=True)
    stats=[]
    by={}
    for model,x,genes,ko,sex in inputs(cache):
        log=np.log2(x[x.min(axis=1)>0])
        center=np.log2(np.median(2**(log-log.mean(1,keepdims=True)),axis=0))
        data={g:np.log2(v)-center for g,v in zip(genes,x) if min(v)>0}
        for fam,(members,refs) in SETS.items():
            tests={g:[g] for g in members.split()}
            if fam in MODULES:
                tests["panel_"+fam]=members.split()
            for label,targets in tests.items():
                sets=panels(targets,refs[0].split(),refs[1].split())
                use=[g for gs in sets.values() for g in gs]
                gap=",".join(g for g in use if g not in data)
                y=np.mean([data[g] for g in targets],axis=0) if all(g in data for g in targets) else None
                for axis in ("center","lineage","state"):
                    marker=[] if axis=="center" else sets[axis]
                    ok=y is not None and all(g in data for g in marker)
                    if ok:
                        z=np.array(summarize(marker,data)[0]) if marker else 0
                        values=effect(y-z,ko,sex)
                        by[model,label,axis]=values
                    else:
                        values=["NA"]*5
                    stats.append([model,fam,label,axis,(~ko).sum(),ko.sum(),len(log),*values,gap or "-"])
    def save(filename,header,rows):
        with (out/filename).open("w") as f:
            print(*header.split(),sep="\t",file=f)
            for row in rows:
                print(*[round(float(x),6) if isinstance(x,(float,np.floating)) else x for x in row],sep="\t",file=f)
    save("preservation.tsv","model family target axis ctrl altered scale_rows fold omit_min omit_max finite_omissions unstratified missing_any_axis",stats)
    pairs=[]
    for g in sorted(set(k[1] for k in by)):
        for ax in ("center","lineage","state"):
            for reg,a,b in [("hip","S_HIP","P_HPC"),("ctx","S_CTX","P_CTX")]:
                if (a,g,ax) not in by or (b,g,ax) not in by:
                    continue
                q,t=by[a,g,ax],by[b,g,ax]
                pairs.append([g,ax,reg,q[0],t[0],t[0]/q[0],t[1]/q[2],t[2]/q[1],
                              int(q[0]<0.8 and 0.8<=t[0]<=1.25 and t[1]>q[2])])
    save("preservation_pairs.tsv","target axis region deletion P47T relative lower_omit upper_omit flag",pairs)


if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
