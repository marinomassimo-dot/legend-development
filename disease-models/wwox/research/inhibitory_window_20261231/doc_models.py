"""Audit Doc2 transcript sets and the dependence on either side of the ratio."""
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
            info[k]=(u['gene_name'],u['transcript_biotype'])
    meta=[];outcome=[]
    samples=read(out/'doc_library.tsv')
    for acc,models in [('GSE158681',['hip_S','hip_N','hip_global']),('GSE158682',['ctx_S'])]:
        with gzip.open(next(folder.glob(acc+'*gz')),'rt') as f:
            r=csv.reader(f,delimiter='\t');names=next(r)[3:]
            obs={row[0]:row[1:]for row in r if row[0]in info}
        assert {k for k in obs if info[k][1]=='protein_coding'}=={r['label']for r in read(out/'doc_tx.tsv')if r['study']==acc and r['gene']in ['DOC2A','DOC2B']}
        for model in models:
            cols=[z for z in samples if z['model']==model]
            mask=np.array([z['group']=='ko'for z in cols])
            x={k:np.array([float(w[2+names.index(z['sample'])])for z in cols]) for k,w in obs.items()}
            for k,(g,b)in sorted(info.items()):
                if k not in x:meta.append([model,k,g,b,'-','-','-']);continue
                meta.append([model,k,g,b,obs[k][0],round(x[k][~mask].mean(),6),round(x[k][mask].mean(),6)])
            for policy in ['coding','all']:
                keys=sorted(k for k in x if policy=='all'or info[k][1]=='protein_coding')
                for omit in ['none']+keys:
                    a,b=[sum([x[k]for k in keys if k!=omit and info[k][0]==g],np.zeros(len(cols)))for g in ('Doc2a','Doc2b')]
                    for score,v in [('a',a),('b',b),('ratio',a/np.where(b==0,np.nan,b))]:
                        if not np.all(np.isfinite(v)&(v>0)):
                            outcome.append([model,policy,omit,score,'-','-','-']);continue
                        d,e=[np.exp(np.log(v[m]).mean())for m in (~mask,mask)]
                        outcome.append([model,policy,omit,score,*np.round([d,e,e/d],6)])
    save(out/'doc_models.tsv','model transcript gene type bases ctrl_mean KO_mean',meta)
    save(out/'doc_leave.tsv','model policy omit score ctrl KO fold',outcome)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
