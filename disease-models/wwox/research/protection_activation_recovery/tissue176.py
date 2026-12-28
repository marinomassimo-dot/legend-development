"""Cross-preparation check. From repository root with the pinned public files.
python3 path/to/tissue176.py OUTPUT. No offsets or inferred cell composition.
"""
# Same pinned aggregate reader as multi157, without unrelated guide metadata.
from statecell import sys, Path, np, save
from downstream import READER
from gclreserve import contrasts
from collections import defaultdict
import importlib.util
import re,csv,gzip

def readtissue(genes):
    spec=importlib.util.spec_from_file_location('public_reader',READER)
    r=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r)
    paths=r.check_inputs()
    labels={}
    with gzip.open(next(p for p in paths if p.name.endswith('.fa.gz')),'rt')as f:
        for line in f:
            if not line.startswith('>'):continue
            g=re.search(r'gene_symbol:(\S+)',line)
            if g:
                labels[line[1:].split('.')[0]]=(g[1].upper(),re.search(r'transcript_biotype:(\S+)',line)[1])
    for study,s,c,w in [('GSE158681','S_Ctrl_','S_KO_',5),('GSE158681-nestin','N_Ctrl_','N_KO_',4),
                        ('GSE158681-null','WT_','KO_',5),('GSE158682','CRTX_S_Ctrl_','CRTX_S_KO_',7),('GSE156243','cwt','cko',6)]:
        human=study=='GSE156243'
        with gzip.open(next(p for p in paths if p.name.startswith(study.split('-')[0])),'rt')as f:
            reader=csv.reader(f,delimiter='\t')
            head=next(reader)
            use=[i for i in range(1 if human else 3,len(head)) if head[i].startswith((s,c))]
            ctrl=np.array([head[i].startswith(s) for i in use])
            assert len(use)==w
            data=defaultdict(lambda:np.zeros(w))
            for line in reader:
                gene,kind=(line[0],'gene') if human else labels.get(line[0].split('.')[0],('',''))
                if not gene:continue
                data[gene,kind]+=np.array([float(line[i]) for i in use])
        for method in (['gene'] if human else ['all','coding']):
            all_genes = defaultdict(lambda:np.zeros(w))
            for (g,k),value in data.items():
                if method!="coding" or k=="protein_coding":
                    all_genes[g] += value
            mat = np.stack(list(all_genes.values()))
            t = {g:all_genes[g] for g in genes}
            yield study,method,t,ctrl,mat

PAIRS = [
    ("SLC38A5","GLUL"),("SLC38A3","SLC38A5"),("SLC38A3","ENDO"),
    ("SLC38A3","SLC1A2"),("SLC38A3","SYN"),("GLUL","SYN"),("GAD","SYN"),("GCLM","SYN"),
    ("PHGDH","ASTRO"),("SHMT2","SYN"),("SLC38A5","SYN"),("SLC38A5","ENDO"),("SLC38A5","ASTRO"),
    ("PC","GLUL"),("PC","ASTRO"),("MPC2","ASTRO"),("GLUL","ASTRO"),
    ("SLC38A3","ASTRO"),("SLC38A3","GLUL"),("SLC38A1","GAD"),
    ("GCLM","GAD"),("GCLM","GLS"),("GCLM","GCLC"),("GCLM","GSS"),
    ("GCLM","SLC38A1"),("GCLM","SLC32A1"),("GCLC","GAD"),("GSS","GAD"),
    ("OPLAH","GAD"),("GAD","SLC32A1"),("CKMT1","GAD"),("CKB","GAD")
]


def run(out):
    rows = []
    markers = ["ALDH1L1","SLC1A3","AQP4"]
    endo = ["PECAM1","CLDN5","KDR"]
    syn = ["SYN1","SNAP25","SYT1","MAP2"]
    support = []
    centered = []
    genes = sorted(({v for pair in PAIRS for v in pair}|set(markers+endo+syn)|{"GAD1","GAD2","PCX"})-{"ASTRO","GAD","SYN","ENDO"})
    for study,method,t,ctrl,mat in readtissue(genes):
        if study!="GSE156243":
            t["PC"] = t["PCX"]
        t["GAD"] = t["GAD1"]+t["GAD2"]
        for label,refs in [("SYN",syn),("ENDO",endo)]:
            t[label] = np.prod([t[m] for m in refs],axis=0)**(1/len(refs))
        t["ASTRO"] = np.prod([t[m] for m in markers],axis=0)**(1/3)
        refit = []
        for j in range(len(ctrl),-1,-1):
            use = np.arange(len(ctrl))!=j
            ref = mat[:,use]
            pos = ref[np.all(ref>0,axis=1)]
            size = np.median(pos/np.exp(np.log(pos).mean(1))[:,None],axis=0)
            refit.append((use,len(pos),size))
        for g in ["PC","GLUL","SLC38A3","SLC38A5","GAD","GCLM","SYN","ENDO","PHGDH","ASTRO","GSS","GCLC"]:
            fc = []
            if np.all(t[g]>0):
                for flag,n,scale in refit:
                    y = np.log2(t[g][flag]/scale)
                    c = ctrl[flag]
                    fc.append(2**(y[~c].mean()-y[c].mean()))
            centered.append([study,method,g,refit[0][1],*([fc[0],min(fc[1:]),max(fc[1:])] if fc else ["NA"]*3)])
            support.append([study,method,g,*[f(t[g][k]) for k in (ctrl,~ctrl) for f in (min,np.median,max)]])
        for g,b in PAIRS+[(g,k) for k in markers for g in ["PC","GLUL","SLC38A3"]]+[("SLC38A3",k) for k in endo]:
            z = contrasts(t[g]/t[b],ctrl) if min(t[b])>0 else ["NA"]*4
            rows.append([study,method,g,b,ctrl.sum(),len(ctrl)-ctrl.sum(),*z])
    save(out/"center176.tsv","study scope marker shared_positive_genes median_fold refit_lo refit_hi",centered)
    save(out/"ranges176.tsv","study scope marker ctrl_min ctrl_med ctrl_max loss_min loss_med loss_max",support)
    save(out/"tissue176.tsv","study scope numerator denominator ctrl loss ratio omit_lo omit_hi pairwise_lower",rows)


if __name__=="__main__":
    run(Path(sys.argv[1]))
