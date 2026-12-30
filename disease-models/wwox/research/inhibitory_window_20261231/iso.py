"""Competing explanations of the author/TPM difference. Compare full coding, all and length-weighted estimates."""
from pathlib import Path
import numpy as np,gzip,csv,sys,re
from collections import defaultdict
from bulk import save,gm
def run(folder,out):
    tx={}
    for path in ['cdna.all.fa','ncrna.fa']:
        f=next(folder.glob('Mus*'+path+'.gz'),None)
        if not f:continue
        with gzip.open(f,'rt')as h:
            sel=None
            for line in h:
                if line.startswith('>'):
                    sel=None
                    g=re.search(r'gene_symbol:(Syn2|Cplx2|Cplx1) ',line)
                    if g:
                        sel=line[1:].split()[0]
                        tx[sel]=[g[1].upper(),re.search('transcript_biotype:(\\w+)',line)[1],'']
                elif sel:tx[sel][-1]+=line.strip()
    rows=[];obs=[];words=[];sites=[]
    for t,(g,b,s) in tx.items():
        others=[x for q,(k,_,x) in tx.items() if q!=t and k==g]
        if g=='SYN2':
            for length in (31,75,101,150):
                unique=set(s[j:j+length] for j in range(len(s)-length+1))
                sizes=len(unique)
                for seq in others:unique.difference_update(seq[j:j+length] for j in range(len(seq)-length+1))
                words.append([g,t,b,len(s),length,sizes,len(unique),','.join(q for q,(k,_,x) in tx.items() if q!=t and k==g and s in x) or '-'])
        sites.append([t,g,b,len(s)])
    report=list(csv.DictReader((out/'normalized.tsv').open(),delimiter='\t'))
    for acc,groups in [('GSE158681',[('hip_S','S_Ctrl_','S_KO_'),('hip_N','N_Ctrl_','N_KO_'),('hip_global','WT_','KO_')]),('GSE158682',[('cortex_S','CRTX_S_Ctrl_','CRTX_S_KO_')])]:
        with gzip.open(next(folder.glob(acc+'*gz')),'rt')as f:
            r=csv.reader(f,delimiter='\t')
            names=next(r)[3:];data={}
            for t,length,eff,*v in r:
                if t in tx:
                    assert int(length)==len(tx[t][2]) and t not in data
                    data[t]=(float(eff),np.asarray(v,float))
                    for sample,x in zip(names,v):
                        obs.append([acc,sample,tx[t][0],t,length,eff,x])
            assert set(data)==set(tx)
        for name,c,k in groups:
            a,b=[[i for i,s in enumerate(names) if s.startswith(t)] for t in (c,k)]
            for g in ('SYN2','CPLX1'):
                authored=float(next(r['fold']for r in report if r['model']==name and r['reference']=='CPLX2' and r['gene']==g and (r['file']=='13' or name=='cortex_S')))
                for mode in ('coding','all','weighted','weighted_coding'):
                    y,z=[sum(v*(ell if mode.startswith('weighted') else 1) for t,(ell,v) in data.items() if tx[t][0]==gene and (not mode.endswith('coding') or tx[t][1]=='protein_coding')) for gene in (g,'CPLX2')]
                    r=y/z
                    fold=gm(r[b])/gm(r[a])
                    rows.append([name,g,mode,authored,*np.round([fold,100*(fold/authored-1),100*(authored/fold-1)],6)])
    for fn,title,tab in [('scale','model gene estimate published rel_cplx2 pct_diff pct_reverse',rows),('words','gene model type span word distinct specific containing_models',words),('specific','accession sample gene transcript length effective tpm',obs),('models','model gene biotype span',sites)]:
        save(out/(fn+'.tsv'),title,tab)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
