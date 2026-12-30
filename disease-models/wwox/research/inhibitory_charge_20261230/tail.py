"""Public ATP2B2 terminal annotation cross-check. python3 tail.py CACHE OUT.
CACHE contains neural, mixed as in replay.sh. OUT already contains coding.tsv, counts.tsv, libraries.tsv.
"""
import csv,gzip,sys,hashlib
from pathlib import Path
from statistics import mean,geometric_mean as gm
from itertools import product
from isoforms import ids,read,emit

code=dict(zip(map(''.join,product('TCAG',repeat=3)),'FFLLSSSSYY**CC*W'+'LLLLPPPPHHQQRRRR'+'IIIMTTTTNNKKSSRR'+'VVVVAAAADDEEGGGG'))
def align(seq):
    # Longest complete methionine-started ORF within the transcript, sense strand.
    cand=[]
    for i in range(3):
        q=''.join(code.get(seq[k:k+3],'?')for k in range(i,len(seq)-2,3))
        for seg in q.split('*')[:-1]:
            if 'M' in seg:cand.append(seg[seg.index('M'):])
    v=max(cand,key=len,default='')
    ref='SLSNALSSPTSLPPAAAGGG' # rat immunogen in PMID 19025983
    return len(v),sum(x==y for x,y in zip(v[-20:],ref)),v.endswith('ETSL')

def models(p):
    seq={}
    with gzip.open(p,'rt')as f:
        keep=None
        for line in f:
            if line.startswith('>'):
                keep=None
                if 'GENE_SYMBOL:ATP2B2 ' in line.upper():
                    if 'transcript_biotype:protein_coding ' in line:
                        keep=line[1:].split()[0]
                        seq[keep]=''
            elif keep:seq[keep]+=line.strip().upper()
    return {k:align(t) for k,t in seq.items()}

def main(b,out):
    human=b/'neural/Homo_sapiens.GRCh38.cdna.all.fa.gz'
    mouse=b/'mixed/reference_ensembl_r92/Mus_musculus.GRCm38.cdna.all.fa.gz'
    hg,mm=models(human),models(mouse)
    assert hg and mm
    ann={t['tx']:t for t in read(out/'coding.tsv') if t['gene']=='ATP2B2'}
    rows=[]
    for species,tx in [('human',hg),('mouse',mm)]:
        for t,(aa,k,e)in sorted(tx.items()):
            i=ann.get(t.split('.')[0],{})
            rows.append([species,t,aa,k,int(e),i.get('aa'),int('10336129-10336300' in i['cds']) if i else None])
    emit(out/'pump_tail.tsv','species transcript aa_inferred match_of_20 ETSL aa_human_GTF exon172',rows)
    raw=[];ratios=[];manifest=[]
    def record(ref,met,units,g,x,y):
        for i,v in enumerate(x+y):raw.append([ref,met,units,g[i],'loss' if i>=len(x)else 'control',v])
        def stats(z,w):
            if None in z+w or min(z+w)<0:return (None,)*3
            if min(z+w)==0:return mean(z),mean(w),None
            return gm(z),gm(w),gm(w)/gm(z)
        a,c,r=stats(x,y)
        d=[stats(x[:k]+x[k+1:],y)[-1] for k in range(len(x))]+[stats(x,y[:k]+y[k+1:])[-1] for k in range(len(y))]
        if r is None:d=[]
        ratios.append([ref,met,units,len(x),len(y),a,c,r,min(d,default=None),max(d,default=None)])
    data=read(out/'counts.tsv')
    n=[int(e['reads'])/1e6 for e in read(out/'libraries.tsv')]
    # Lower coordinate pair describes the downstream junction on this minus strand gene.
    for q in ['total','q20']:
        vals={}
        for name,(u,v) in {'included_5':(10336300,10338176),'included_3':(10332037,10336129),'alternative_3':(10329125,10336129),'skip':(10329125,10338176)}.items():
            z=[e for e in data if e['key'].startswith(f'ATP2B2:3:{u}:{v}:')]
            assert len({e['key'] for e in z})==1
            r=[sum(int(e[q]) for e in z if e['library']==j) for j in ids]
            vals[name]=r
            for units,z0 in [('hits',r),('rpm',[x/y for x,y in zip(r,n)])]:
                record('organoid_'+q,name,units,ids,z0[:2],z0[2:])
        for name in ['included_3','included_5']:
            ratios0=[x/(x+y) if x+y else None for x,y in zip(vals[name],vals['skip'])]
            record('organoid_'+q,name+'_share','fraction',ids,ratios0[:2],ratios0[2:])
    inputs=[human,mouse]
    for acc,contexts in [('GSE158681',[('hip_S','S_Ctrl_','S_KO_'),('hip_N','N_Ctrl_','N_KO_'),('hip_global','WT_','KO_')]),('GSE158682',[('cortex_S','CRTX_S_Ctrl_','CRTX_S_KO_')])]:
        p=next((b/'mixed/geo'/acc).glob('*TPM*gz'))
        inputs.append(p)
        with gzip.open(p,'rt')as f:
            r=csv.reader(f,delimiter='\t')
            labels=next(r)[3:]
            val={a[0]:list(map(float,a[3:])) for a in r if a[0]in mm}
        assert set(val)==set(mm)
        for region,co,ko in contexts:
            x,y=([j for j,s in enumerate(labels) if s.startswith(t)]for t in (co,ko))
            h=x+y; names=[labels[j]for j in h]
            tot=[sum(a[j]for a in val.values()) for j in h]
            for label,tx in [('sum',mm),('exact_tail',[t for t,(aa,k,e)in mm.items()if k==20]),('ETSL',[t for t,(aa,k,e) in mm.items()if e])]:
                if not tx:continue
                z=[sum(val[t][j] for t in tx) for j in h]
                record(region,label,'TPM',names,z[:len(x)],z[len(x):])
                w=[v/a if a else None for v,a in zip(z,tot)]
                if label!='sum':record(region,label+'_share','fraction',names,w[:len(x)],w[len(x):])
    emit(out/'pump_input.tsv','region signal unit sample group value',raw)
    emit(out/'pump_summary.tsv','region signal unit control_n loss_n control loss ratio drop_min drop_max',ratios)
    with (out/'pump.sha256').open('w')as f:
        for i in inputs:
            with i.open('rb') as text:print(hashlib.file_digest(text,'sha256').hexdigest(),i.relative_to(b),sep='  ',file=f)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
