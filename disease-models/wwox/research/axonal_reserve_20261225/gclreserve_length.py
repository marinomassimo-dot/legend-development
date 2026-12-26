"""Count only compatible coding models, and cross-check paired stable transcript identifiers."""
from gclreserve import *

# UniProtKB reference lengths and stable Ensembl transcript stems, checked in this review.
REF={'GCLC':(637,'ENSMUST00000034905'),'GCLM':(274,'ENSMUST00000029769')}


def audit(out):
    spec=importlib.util.spec_from_file_location('public_reader',READER)
    r=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r)
    paths=r.check_inputs()
    labels={}
    with gzip.open(next(p for p in paths if p.name.endswith('.fa.gz')),'rt')as f:
        for line in f:
            if not line.startswith('>'):continue
            g=re.search(r'gene_symbol:(\S+)',line)
            if g and g[1].upper() in REF:
                labels[line[1:].split()[0]]=(g[1].upper(),re.search(r'transcript_biotype:(\S+)',line)[1])
    rows=[]
    parts=[]
    for study,s,c,w in [('GSE158681','S_Ctrl_','S_KO_',5),('GSE158681-nestin','N_Ctrl_','N_KO_',4),
                        ('GSE158681-null','WT_','KO_',5),('GSE158682','CRTX_S_Ctrl_','CRTX_S_KO_',7)]:
        with gzip.open(next(p for p in paths if p.name.startswith(study.split('-')[0])),'rt')as f:
            reader=csv.reader(f,delimiter='\t')
            head=next(reader)
            use=[i for i in range(3,len(head)) if head[i].startswith((s,c))]
            ctrl=np.array([head[i].startswith(s) for i in use])
            assert len(use)==w
            data={}
            for line in reader:
                tid=line[0]
                if tid not in labels:continue
                g,kind=labels[tid]
                n,ref=REF[g]
                length,eff=int(line[1]),float(line[2])
                coding=kind=='protein_coding'
                eligible=coding and length>=n*3
                main=coding and tid.split('.')[0]==ref
                assert not main or eligible
                x=np.array([float(line[i]) for i in use])
                data[tid]=(g,x,coding,eligible,main,eff)
                parts.append([study,g,tid,kind,length,eff,int(eligible),int(main),np.mean(x[ctrl]),np.mean(x[~ctrl])])
            assert set(data)==set(labels)
        for tag,i in [('coding',2),('length_floor',3),('xref',4)]:
            for proxy in (False,True):
                panels=[]
                for name in ['GCLM','GCLC']:
                    sub=[d[1]*(d[5] if proxy else 1) for d in data.values() if d[0]==name and d[i]]
                    assert sub and (i!=4 or len(sub)==1)
                    panels.append(sum(sub))
                z=panels[0]/panels[1]
                rows.append([study,tag,'fragment_proxy' if proxy else 'TPM',*contrasts(z,ctrl)])
    save(out/'gclreserve_transcripts.tsv','series gene id kind length effective compatible xref ctrl_mean_tpm loss_mean_tpm',parts)
    save(out/'gclreserve_length.tsv','series subset metric ratio omit_min omit_max pairwise_lower',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    audit(p.parse_args().out)
