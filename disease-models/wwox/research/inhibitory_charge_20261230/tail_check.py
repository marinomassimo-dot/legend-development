"""Audit the scope of an annotation filter. Same paths as tail.py."""
import sys,gzip,csv,hashlib,re
from statistics import geometric_mean as gm
from pathlib import Path
from collections import defaultdict
from itertools import combinations
from isoforms import read,emit
from tail import align,code

def calc(b,out):
    r=b/'mixed/reference_ensembl_r92'
    p=r/'Mus_musculus.GRCm38.92.gtf.gz'
    ann={};cy=defaultdict(list);cds=defaultdict(list);stop={}
    with gzip.open(p,'rt')as f:
        for l in f:
            if 'gene_name "Atp2b2"' not in l:continue
            u=l.strip().split('\t')
            if u[2]=='gene':continue
            x=dict(re.findall(r'(\w+) "([^"]+)"',u[8]))
            k=x['transcript_id']+'.'+x['transcript_version']
            if u[2]=='transcript':ann[k]=x['transcript_biotype']
            if u[2]=='exon':cy[k].append(tuple(map(int,u[3:5])))
            if u[2]=='CDS':cds[k].append(tuple(map(int,u[3:5])))
            if u[2]=='stop_codon':stop[k]=int(u[3])
    print('GTF',len(ann))
    assert len(ann)==8
    incl=[k for k in ann if (113755217,113755388)in cy[k]]
    assert incl==['ENSMUST00000152831.7']
    key=incl[0]
    h={};aa={}
    for path in [r/'Mus_musculus.GRCm38.cdna.all.fa.gz',b/'neural/Homo_sapiens.GRCh38.cdna.all.fa.gz']:
        with gzip.open(path,'rt')as f:
            for l in f:
                if l.startswith('>'):
                    tx=l.split()[0][1:]
                    keep=tx==key or tx in ('ENST00000352432.9','ENST00000643662.1','ENST00000644807.2')
                    if keep:h[tx]=''
                elif keep:h[tx]+=l.strip().upper()
    rows=[]
    for t,s in sorted(h.items()):
        n,match,e=align(s)
        a=[seg[seg.index('M'):] for i in range(3)
            for seg in ''.join(code.get(s[j:j+3],'?')for j in range(i,len(s)-2,3)).split('*')[:-1] if 'M' in seg]
        v=max(a,key=len)
        ref='SLSNALSSPTSLPPAAAGQG' # UniProt Q01814 alternative at position 1141, last 20
        rows.append([t,n,match,sum(x==y for x,y in zip(v[-20:],ref)),int(e)])
        if t==key:
            assert len(s)==sum(b1-a1+1 for a1,b1 in cy[t])
            bnd=max(y for x,y in cds[t])
            pos=sum(max(0,y-max(x-1,bnd)) for x,y in cy[t])
            assert len(v)*3==sum(y-x+1 for x,y in cds[t])
            assert ''.join(code[s[j:j+3]] for j in range(pos,pos+3*(len(v)+1),3))==v+'*'
    emit(out/'pump_match.tsv','tx orf_aa match_immunogen_of_20 match_human_A_of_20 ETSL',rows)
    tables=[];stats=[];metadata=[]
    controls=read(out/'subunit_values.tsv')
    for acc,contexts in [('GSE158681',['hip_S','hip_N','hip_global']),('GSE158682',['cortex_S'])]:
        with gzip.open(next((b/'mixed/geo'/acc).glob('*TPM*gz')),'rt')as f:
            rr=csv.reader(f,delimiter='\t')
            labels=next(rr)[3:]
            val={a[0]:dict(zip(labels,map(float,a[3:]))) for a in rr if a[0]in ann}
        assert set(val)==set(ann)
        for k in sorted(ann):
            metadata.append([acc,k,ann[k],int(k==key),sum(v-u+1 for u,v in cds[k])//3,len(cy[k]),stop.get(k)])
        for label in contexts:
            pop=[s for s in controls if s['context']==label]
            n=sum(s['arm']=='control' for s in pop)
            assert all(k['arm']=='control'for k in pop[:n])
            ratios=defaultdict(list)
            for z in pop:
                g=z['label']; at=val[key][g]
                pc=sum(val[k][g]for k in ann if ann[k]=='protein_coding')
                assert abs(float(z['ATP2B2'])-pc)<.00001
                total=sum(v[g]for v in val.values())
                outvec=[at,pc,total,at/pc,at/total,at/gm(float(z[h])for h in ('GAD1','GAD2','SLC32A1')),at/gm(float(z[h])for h in ('SLC17A7','CAMK2A','SATB2')),at/float(z['NPTN'])]
                names='tail coding all tail_coding share tail_inh tail_exc tail_nptn'
                tables.append([label,g,z['arm'],*outvec])
                for name,obs in zip(names.split(),outvec):ratios[name].append(obs)
                for k in ann:
                    if ann[k]=='protein_coding':ratios['tail_'+k].append(at/val[k][g] if val[k][g] else 0)
            for name,v in ratios.items():
                if min(v)<=0:continue
                a=list(range(n));b1=list(range(n,len(v)))
                def est(l,r):return gm(v[i] for i in r)/gm(v[i]for i in l)
                fold=est(a,b1)
                loo=[est([t for t in a if t!=j],[t for t in b1 if t!=j])for j in a+b1]
                reassign=[est(z,[i for i in a+b1 if i not in z])for z in combinations(a+b1,n)]
                stats.append([label,name,n,len(v)-n,gm(v[:n]),gm(v[n:]),fold,min(loo),max(loo),sum(max(u,1/u)>=max(fold,1/fold)-1e-8 for u in reassign),len(reassign)])
    emit(out/'pump_models.tsv','dataset tx annotation cassette cds_triplets exons stop_low',metadata)
    emit(out/'pump_alt.tsv','region group arm '+names,tables)
    emit(out/'pump_alt_summary.tsv','region measurement controls loss ctrl_mean loss_mean ratio min_omit max_omit tail assignments',stats)
    with p.open('rb') as f:(out/'pump_gtf.sha256').write_text(hashlib.file_digest(f,'sha256').hexdigest()+'  '+str(p.relative_to(b))+'\n')
if __name__=='__main__':calc(*map(Path,sys.argv[1:]))
