"""Generate hypotheses for C-terminal identity using observed chains on a fixed upstream ORF.
No validation of translation, NMD or N-terminal linkage.
"""
from pathlib import Path
import gzip,sys,re
from itertools import product
from collections import Counter
from paths import one,files
from links import save
from reference import prefix
code=dict(zip(map(''.join,product('TCAG',repeat=3)),'FFLLSSSSYY**CC*W'+'LLLLPPPPHHQQRRRR'+'IIIMTTTTNNKKSSRR'+'VVVVAAAADDEEGGGG'))
def run(d,b,o):
 tx='ENSMUST00000152831'
 ex=[];cds=[]
 with gzip.open(d/(prefix+'92.gtf.gz'),'rt')as f:
    for l in f:
        if tx not in l:continue
        row=l.split('\t')
        if row[2]=='exon':ex.append(tuple(map(int,row[3:5])))
        if row[2]=='CDS':cds.append(tuple(map(int,row[3:5])))
 with gzip.open(d/(prefix+'cdna.all.fa.gz'),'rt')as f:
    active=False;s=''
    for l in f:
        if l.startswith('>'):
            if active:break
            active=l.split()[0]=='>'+tx+'.7'
        elif active:s+=l.strip()
 assert len(s)==sum(y-x+1 for x,y in ex)
 start=sum(max(0,y-max(x-1,max(j for i,j in cds)))for x,y in ex)
 lens=[y-x+1 for x,y in sorted(ex,reverse=True)]
 pre=sum(lens[:-3])
 assert lens[-3:-1]==[172,127]
 rows=[];obs=[];local=[]
 for length in (0,55,58,127,-1):
    if length==-1:
        key='skip'
        t=s[start:pre]+s[pre+299:]
        chain=('113748848:113756832',)
        fin=pre-start
    else:
        key='172+'+str(length)
        t=s[start:pre+172+length]+s[pre+299:]
        if length>0:
            chain=('113748848:'+str(113751691-length),'113751690:113755217','113755388:113756832')
        else:chain=('113748848:113755217','113755388:113756832')
        fin=pre+172+length-start
    aa=''.join(code.get(t[i:i+3],'?')for i in range(0,len(t)-2,3)).split('*')[0]
    assert aa[0]=='M' and len(aa)>1100
    ref='SLSNALSSPTSLPPAAAGQG'
    rows.append([key,len(aa),sum(a==b for a,b in zip(aa[-20:],ref)),int(aa.endswith('ETSL')),fin-3*(len(aa)+1)])
    peptide='SLSNALSSPTSLPPAAAGGG'
    match=lambda r:max((sum(a==b for a,b in zip(aa[i:i+20],r)),i+20-len(aa))for i in range(len(aa)-19))
    local.append([key,*match(ref),*match(peptide),next(k for k in range(20,-1,-1)if peptide[:k]in aa),int(aa.endswith('HPRREGVP'))])
    for f in files:
        _,rr=one(b,f,'Atp2b2')
        p=[r for r in rr if r[1] and r[5]==chain]
        obs.append([f,key,len(p),sum(r[2] for r in p),len(set(r for r in p if r[2]))])
 save(o/'terminal.tsv','model ORF_aa matches_human_A_of20 ETSL last_junction_minus_stop_end_nt',rows)
 save(o/'alignment.tsv','model human_best end_rel rat_best end_rel_rat prefix_rat rat_C_last8',local)
 save(o/'chain.tsv','label model n ten patterns',obs)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
