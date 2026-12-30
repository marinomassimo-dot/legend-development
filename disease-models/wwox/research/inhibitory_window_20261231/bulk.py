"""Public GEO processed summaries. Reuse reference from terminal_timing_20261230."""
import numpy as np,sys,gzip,csv,hashlib,re
from pathlib import Path
genes='CPLX1 CPLX2 CPLX3 SYN2 SYN1 SYT1 SYT2 SYT7 PVALB CCK GAD1 GAD2 SLC32A1 SLC6A1 SNAP25 SYP SV2A KCNC1 KCNC2 LHX6 CNR1 WWOX ATP2B2 PPARGC1A GABRD GABRA5'.split()
ref={'total':['total'],'inhib':['GAD1','GAD2','SLC32A1'],'vesicle':['SYN1','SYP','SV2A'],'alternative':['CPLX2'],'fast':['PVALB','KCNC1','KCNC2']}
def gm(a,axis=0):return np.exp(np.mean(np.log(a),axis=axis))
def save(p,header,rows):
    with p.open('w')as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(header.split())
        out.writerows(rows)

def run(folder,out):
    tx={}
    with gzip.open(next(folder.glob('Mus*cdna*.gz')),'rt')as f:
        for l in f:
            if l.startswith('>') and 'transcript_biotype:protein_coding ' in l:
                g=re.search(r'gene_symbol:(\S+)',l)
                if g and g[1].upper() in genes:tx[l[1:].split()[0]]=g[1].upper()
    rows=[];obs=[];maps=[]
    for acc,groups in [('GSE158681',[('hip_S','S_Ctrl_','S_KO_'),('hip_N','N_Ctrl_','N_KO_'),('hip_global','WT_','KO_')]),('GSE158682',[('ctx_S','CRTX_S_Ctrl_','CRTX_S_KO_')]),('GSE156243',[('org','cwt','cko')])]:
        j=1 if acc=='GSE156243' else 3
        with gzip.open(next(folder.glob(acc+'*gz')),'rt')as f:
            r=csv.reader(f,delimiter='\t')
            names=next(r)[j:]
            data={g:np.zeros(len(names)) for g in genes+['total']}
            used=set()
            for row in r:
                vec=np.array(row[j:],float)
                data['total']+=vec
                g=tx.get(row[0]) if j==3 else row[0]
                if g in genes:
                    assert row[0] not in used
                    used.add(row[0]); data[g]+=vec
                    maps.append([acc,g,row[0]])
        for name,c,k in groups:
            a,b=[[i for i,s in enumerate(names) if s.startswith(t)] for t in (c,k)]
            for i in a+b:
                obs.append([name,names[i],'ctrl' if i in a else 'ko',*[round(data[g][i],7) for g in genes+['total']]])
            for g in genes:
                for denom,listg in ref.items():
                    if g in listg:continue
                    y=np.array([data[t][a+b] for t in listg])
                    x=data[g][a+b]
                    if min(x)<=0 or np.min(y)<=0:continue
                    frac=x/gm(y)
                    def fold(n):
                        return gm(frac[len(a):][n[len(a):]])/gm(frac[:len(a)][n[:len(a)]])
                    m=np.arange(len(x))
                    z=[fold(m!=h) for h in m]
                    rows.append([name,g,denom,len(a),len(b),*[round(v,6)for v in [fold(m>=0),min(z),max(z)]]])
    save(out/'library.tsv','model sample group '+' '.join(genes+['total']),obs)
    save(out/'bulk.tsv','model gene ref ctrl ko fold min_leave max_leave',rows)
    save(out/'tx.tsv','study gene label',maps)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
