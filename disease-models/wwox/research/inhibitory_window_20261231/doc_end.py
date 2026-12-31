"""Specific words among Doc2a models and coding-end annotation, aggregate TPM only."""
from pathlib import Path
import numpy as np,csv,sys,gzip,re
from bulk import save
from mates import read
def run(folder,out):
    info={}
    with gzip.open(next(folder.glob('Mus*92.gtf.gz')),'rt')as f:
        for l in f:
            if '\ttranscript\t' not in l or not ('gene_name "Doc2a"'in l or 'gene_name "Doc2b"'in l):continue
            u=dict(re.findall(r'(\w+) "([^"]+)"',l))
            k=u['transcript_id']+'.'+u['transcript_version']
            info[k]=(u['gene_name'],u['transcript_biotype'],int('cds_start_NF'in l),int('cds_end_NF'in l),u.get('transcript_support_level','-'))
    seq={}
    with gzip.open(next(folder.glob('Mus*cdna.all.fa.gz')),'rt') as h:
        for line in h:
            if line.startswith('>'):
                k=line[1:].split()[0]
                if k in info:seq[k]=''
            elif k in info:seq[k]+=line.strip()
    assert set(seq)==set(info)
    windows=[];res=[]
    for k,s in sorted(seq.items()):
        others=[w for j,w in seq.items()if j!=k and info[j][0]==info[k][0]]
        for size in (31,75,101,150):
            tags={s[j:j+size] for j in range(len(s)-size+1)}
            windows.append([k,*info[k],len(s),size,len(tags),sum(not any(t in w for w in others)for t in tags),sum(s in w for w in others)])
    save(out/'doc_words.tsv','id gene biotype start_nf end_nf support length k words specific contains_full',windows)
    samples=read(out/'doc_library.tsv')
    for acc,models in [('GSE158681',['hip_S','hip_N','hip_global']),('GSE158682',['ctx_S'])]:
        with gzip.open(next(folder.glob(acc+'*gz')),'rt') as f:
            r=csv.reader(f,delimiter='\t');names=next(r)[3:]
            obs={row[0]:row[1:]for row in r if row[0]in info}
        assert set(info)==set(obs)
        for model in models:
            cols=[z for z in samples if z['model']==model]
            mask=np.array([z['group']=='ko'for z in cols])
            x={k:np.array([float(w[2+names.index(z['sample'])])for z in cols]) for k,w in obs.items()}
            for policy in ['coding','ends','all']:
                keys=[k for k in info if policy=='all'or (info[k][1]=='protein_coding'and (policy=='coding'or not any(info[k][2:4])))]
                for weight in ['TPM','effective']:
                    a,b=[sum(x[k]*(float(obs[k][1]) if weight=='effective'else 1)for k in keys if info[k][0]==g) for g in ('Doc2a','Doc2b')]
                    share=x['ENSMUST00000205938.1']*(float(obs['ENSMUST00000205938.1'][1])if weight=='effective'else 1)/a if policy!='ends'else np.zeros(len(a))
                    assert np.all(a>0) and np.all(b>0)
                    gm=lambda v: np.exp(np.mean(np.log(v[mask]))-np.mean(np.log(v[~mask])))
                    res.append([model,policy,weight,*np.round([gm(a),gm(b),gm(a/b),np.mean(share[~mask]),np.mean(share[mask])],6)])
    save(out/'doc_end.tsv','model policy weight a b ratio share_ctrl share_ko',res)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
