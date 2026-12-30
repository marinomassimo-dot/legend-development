"""Public P17 mouse bulk sensitivity controls. python3 context.py CACHE OUT."""
import sys,gzip,csv,hashlib,re
from statistics import median, geometric_mean as gm
from pathlib import Path
from collections import defaultdict
from math import log2
from isoforms import read,emit
from itertools import combinations
def annotate(p):
    db={};lens=defaultdict(int)
    with gzip.open(p,'rt')as f:
        for l in f:
            if '\ttranscript\t' not in l and '\texon\t' not in l:continue
            u=l.rstrip().split('\t')
            x=dict(re.findall(r'(\w+) "([^"]+)"',u[8]))
            k=x['transcript_id']+'.'+x['transcript_version']
            if u[2]=='transcript':db[k]=(x['gene_id'],x.get('gene_name',x['gene_id']),x['transcript_biotype'])
            if u[2]=='exon':lens[k]+=int(u[4])-int(u[3])+1
    return db,lens
panels={'PV_broad':'Pvalb Kcnc1 Kcnc2 Syt2 Tac1','PV_subset':'Pvalb Syt2 Tac1','inhibitory':'Gad1 Gad2 Slc32a1','lineage':'Lhx6 Sox6','synaptic':'Syn1 Snap25 Syt1 Map2'}
def run(b,out):
    r=b/'mixed/reference_ensembl_r92'
    p=r/'Mus_musculus.GRCm38.92.gtf.gz'
    ann,ln=annotate(p)
    key='ENSMUST00000152831.7'
    assert ann[key][1]=='Atp2b2' and ln[key]==7326
    support=[];controls=[];markers=[];quality=[]
    for acc,contexts in [('GSE158681',[('hip_S','S_Ctrl_','S_KO_'),('hip_N','N_Ctrl_','N_KO_'),('hip_global','WT_','KO_')]),('GSE158682',[('cortex_S','CRTX_S_Ctrl_','CRTX_S_KO_')])]:
        path=next((b/'mixed/geo'/acc).glob('*TPM*gz'))
        gene=defaultdict(list);pc=defaultdict(list);nmd={};count=exact=length=0
        with gzip.open(path,'rt')as f:
            rr=csv.reader(f,delimiter='\t')
            labels=next(rr)[3:]
            for l in rr:
                count+=1
                t=l[0]
                if t not in ann:continue
                exact+=1
                if ln[t]!=int(l[1]):continue
                length+=1
                k,g,y=ann[t];v=list(map(float,l[3:]))
                if y=='protein_coding':
                    pc[k].append(v)
                    gene[g].append(v)
                elif y=='nonsense_mediated_decay':
                    nmd[t]=v
        def pool(rows):return {k:[sum(a) for a in zip(*v)]for k,v in rows.items()}
        pc=pool(pc);gene=pool(gene)
        quality.append([acc,count,exact,length,len(pc),len(nmd)])
        for label,co,ko in contexts:
            ix,iy=([j for j,s in enumerate(labels) if s.startswith(t)]for t in (co,ko))
            h=ix+iy;n=len(ix)
            def fold(x,drop=-1):
                return gm(x[i]for i in iy if i!=drop)/gm(x[i]for i in ix if i!=drop)
            def div(a,b):return [x/y if y else 0 for x,y in zip(a,b)]
            def mirror(z):return [gm(z[k][i]for k in z)if min(z[k][i]for k in z)>0 else 0 for i in range(len(labels))]
            at=nmd[key]
            for name,words in dict(panels,**{j:j for s in panels.values() for j in s.split()}).items():
                refs={j:gene[j]for j in words.split()}
                x=mirror(refs)
                if min(x[i]for i in h)<=0:
                    markers.append([label,name,n,len(iy),fold(at),*([None]*6)])
                    continue
                z=div(at,x)
                leave=[fold(z,i)for i in h]
                omit=[fold(div(at,mirror({j:v for j,v in refs.items() if j!=a})))for a in refs]if len(refs)>1 else []
                markers.append([label,name,n,len(iy),fold(at),fold(x),fold(z),min(leave),max(leave),min(omit,default=None),max(omit,default=None)])
            for basis,ind in [('controls',ix),('pooled',h)]:
                ref=gm(at[i]for i in ind)
                for unit in ('TPM','to_coding'):
                    target=fold(at if unit=='TPM' else div(at,pc[ann[key][0]]))
                    db=defaultdict(list);empty=defaultdict(int)
                    for t,v in nmd.items():
                        g=ann[t][0]
                        if g==ann[key][0]:continue
                        if min(v[i]for i in ind)<=0:continue
                        shift=abs(log2(gm(v[i]for i in ind)/ref))
                        if unit=='to_coding' and g not in pc:continue
                        obs=v if unit=='TPM' else div(v,pc[g])
                        if min(obs[i]for i in h)<=0:
                            if shift<=1:empty['dose']+=1
                            continue
                        delta=fold(obs)
                        # one closest transcript per distinct gene and screen
                        for mask,keep in [('positive',True),('twofold',shift<=1),('similar',shift<=1 and abs(log2(ln[t]/ln[key]))<=1),('tight',shift<=.5 and abs(log2(ln[t]/ln[key]))<=.5)]:
                            if keep:db[mask,g].append((shift,t,delta))
                    for mask in ('positive','twofold','similar','tight'):
                        comp=[min(z)for (m,g),z in sorted(db.items()) if m==mask]
                        ds=[z[2]for z in comp]
                        controls.append([label,basis,unit,mask,len(ds),target,median(ds)if ds else None,sum(x<=target for x in ds),sum(x<=target for x in ds)/len(ds)if ds else None,empty['dose']if mask=='twofold' else None])
                        if mask in ('similar','tight'):
                            for _,t,z in comp:support.append([label,basis,unit,mask,t,ann[t][1],ln[t],z])
    emit(out/'context_map.tsv','source rows exact_ID length_match coding_genes NMD_tx',quality)
    emit(out/'context_ref.tsv','region panel n_control n_loss tail_fold ref_fold normalized omit_library_min omit_library_max omit_marker_min omit_marker_max',markers)
    emit(out/'context_rank.tsv','region selection unit mask peer_genes target_fold peer_median at_or_below proportion zero_excluded_tx',controls)
    emit(out/'context_support.tsv','region selection unit mask tx gene length fold',support)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
