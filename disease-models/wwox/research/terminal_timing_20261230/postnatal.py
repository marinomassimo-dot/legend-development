"""Re-estimate allele- and tissue-specific shares, absolute TPM and centered variation. Public GEO tables."""
import sys,gzip,csv,hashlib,math
from pathlib import Path
from statistics import mean,geometric_mean as gm
from itertools import combinations
import numpy as np
from links import read,save
from collections import defaultdict
events={
 'Atp2b2':(['152831.7'],['089003.11','101044.8','101045.9','205052.2']),
 'Atp6v0a1':(['044721.12'],['092663.3','103110.9','168757.8']),
 'Nptn':(['177292.7'],['085651.11','114121.10','176557.7']),
 'Gabrg2':(['070735.9'],['070725.10']),
 'Snap25':(['028727.10'],['110098.3'])
}
def suffix(i):return str(int(i.split('.')[0][7:])).zfill(6)+'.'+i.split('.')[1]
def estimates(d,ref):
    idx=read(ref/'inventory.tsv')
    coding=defaultdict(list)
    for r in idx:
        if r['type']=='protein_coding':coding[r['gene']].append(r['transcript'])
    wanted={r['transcript'] for r in idx}
    tx={suffix(k):k for k in wanted}
    assert len(tx)==len(wanted)
    for g,(a,b)in events.items():
        assert all(tx[k]in wanted for k in a+b)
    panels={'PV':'Pvalb Syt2 Kcnc1','Inh':'Gad1 Gad2 Slc32a1','Syn':'Syp Snap25 Syn1','Imm':'Dcx Sox11 Tubb3','Exc':'Slc17a7 Camk2a','GAD':'Gad1 Gad2'}
    res=[];lookup=[];digest=[]
    for study in ('GSE158681','GSE158682'):
        src=next((d/study).glob('*TPM*gz'))
        with src.open('rb') as f:digest.append([study,src.name,hashlib.file_digest(f,'sha256').hexdigest()])
        with gzip.open(src,'rt')as f:
            a=csv.reader(f,delimiter='\t')
            names=next(a)[3:]
            counts={r[0]:list(map(float,r[3:]))for r in a if r[0] in wanted}
        assert all(tx[k] in counts for a,b in events.values()for k in a+b)
        for k,r in enumerate(names):
            group='Syn_C' if study=='GSE158682' else ('Syn_H' if r.startswith('S_')else 'Nes_H' if r.startswith('N_')else 'Global_H')
            arm='loss' if 'KO' in r else 'control'
            expr=lambda i:sum(counts[x][k]for x in coding[i]if x in counts)
            markers={u:gm(expr(i)for i in g.split()) for u,g in panels.items()}
            lookup.append((group,arm,r,*markers.values()))
            for gene,(i,j)in events.items():
                a,b=(sum(counts[tx[t]][k] for t in tags)for tags in (i,j))
                assert a>0 and b>0
                res.append([group,arm,r,gene,a,b,a+b,a/(a+b),math.log2(a/b)])
    return res,lookup,digest
def centered(rows,kind='arm'):
   a=np.array([i[-1] for i in rows],dtype=float)
   for g in {r[0] if kind=='model' else r[:2]for r in rows}:
        idx=[k for k,x in enumerate(rows) if (x[0] if kind=='model'else x[:2])==g]
        if kind!='raw':a[idx]-=a[idx].mean()
   return a
def check(v):
    ds=defaultdict(dict);rows=[]
    for group,arm,r,g,a,b,t,s,od in v:
        ds[g][group,arm,r]=od
    for g,h in combinations(ds,2):
        for sub in ['all','hip','Syn','Syn_C','Syn_H','Nes_H','Global_H']:
            keys=sorted(k for k in ds[g] if sub=='all' or (sub=='hip' and k[0].endswith('_H'))or (sub=='Syn' and k[0].startswith('Syn'))or sub==k[0])
            for kind in ['raw','model','arm']:
                def rho(ks):
                    a,b=[centered([(*k,ds[j][k])for k in ks],kind)for j in [g,h]]
                    return np.corrcoef(a,b)[0,1] if a.std()*b.std()>0 else np.nan
                z=[rho(keys[:k]+keys[k+1:]) for k in range(len(keys))]
                rows.append([g,h,sub,kind,len(keys),rho(keys),min(z),max(z)])
    return rows
def aggregate(v,markers):
 out=[]
 ref={m[2]:m for m in markers}
 for model in sorted({i[0] for i in v}):
    for g in events:
        a,b=[[r for r in v if r[0]==model and r[1]==h and r[3]==g] for h in ('control','loss')]
        def stats(u,z):
            c,k=([r[7] for r in x]for x in [u,z])
            fold=lambda f:gm(f(i)for i in z)/gm(f(i)for i in u)
            return [100*(mean(k)-mean(c)),fold(lambda i:i[4]),fold(lambda i:i[5]),fold(lambda i:i[6]),fold(lambda i:i[4]/ref[i[2]][3]),fold(lambda i:i[4]/ref[i[2]][4]),fold(lambda i:i[4]/ref[i[2]][5])]
        drops=[stats([x for x in a if x!=r],[x for x in b if x!=r])for r in a+b]
        orig=stats(a,b)
        levels=[mean(x[k] for x in rows)*(100 if k==7 else 1)for k in (4,5,6,7)for rows in (a,b)]
        out.append([model,g,len(a),len(b),*levels,*orig,min(i[0]for i in drops),max(i[0]for i in drops)])
 return out
if __name__=='__main__':
 d,ref,o=map(Path,sys.argv[1:])
 v,markers,sha=estimates(d,ref)
 save(o/'postnatal.tsv','model arm library gene path1_TPM path2_TPM sum_TPM share log2_odds',v)
 save(o/'markers.tsv','model arm library PV Inh Syn Imm Exc GAD',markers)
 save(o/'tpm_inputs.tsv','study file sha256',sha)
 save(o/'centered.tsv','event1 event2 subset centering n r min_omit max_omit',check(v))
 save(o/'changes.tsv','model gene nC nL A_C A_L B_C B_L total_C total_L percent_C percent_L pp A_fold B_fold sum_fold A_PV_fold A_Inh_fold A_Syn_fold pp_min pp_max',aggregate(v,markers))
