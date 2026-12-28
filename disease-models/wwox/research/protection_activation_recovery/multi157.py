"""Cross-preparation check on previously pinned WWOX public series. No offsets."""
from identity150 import sys,Path,np,save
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
            if g and g[1].upper() in genes:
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
                if gene not in genes:continue
                data[gene,kind]+=np.array([float(line[i]) for i in use])
        for method in (['gene'] if human else ['all','coding']):
            t={g:sum((v for (name,k),v in data.items() if name==g and (method!='coding' or k=='protein_coding')),np.zeros(w)) for g in genes}
            yield study,method,t,ctrl

def run(out):
    rows=[]
    panel='ARL6IP5 SLC1A1 RAB11A ARL6IP1 SLC1A2 SLC1A3 ABCC1 GGT1 GGT5 GCLM GCLC GAD1 GAD2 SLC32A1 SYN1 SNAP25 SYT1 MAP2 RAB11B'.split()
    for study,method,t,ctrl in readtissue(panel):
        t['NEUR']=np.prod([t[g] for g in 'SYN1 SNAP25 SYT1 MAP2'.split()],axis=0)**.25
        for g,b in [('SLC1A1','NEUR'),('ARL6IP5','NEUR'),('RAB11A','NEUR'),('RAB11A','RAB11B'),('ARL6IP5','SLC1A1'),('RAB11A','SLC1A1'),('ARL6IP5','RAB11A'),('ARL6IP5','SLC1A2'),('SLC1A2','SLC1A3'),('GCLM','GCLC'),('ABCC1','GCLC')]:
            z=contrasts(t[g]/t[b],ctrl) if min(t[b])>0 else ['NA']*4
            rows.append([study,method,g,b,ctrl.sum(),len(ctrl)-ctrl.sum(),*z])
    save(out/'multi157.tsv','study scope numerator denominator ctrl loss ratio omit_lo omit_hi pairwise_lower',rows)
if __name__=='__main__':run(Path(sys.argv[1]))
