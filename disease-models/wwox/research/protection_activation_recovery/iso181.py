"""Reconstruct GluN1 and serine racemase transcript features from public P17 tables.
Usage: python3 iso181.py CACHE OUT. Input names and digests in ig1.sha256.
"""
import csv, gzip, hashlib, re, sys, itertools
from collections import defaultdict, Counter
from pathlib import Path
import numpy as np
from statistics import mean

def fasta(path):
    name=None
    with gzip.open(path,'rt') as f:
        for l in f:
            if l.startswith('>'):
                if name:yield name,''.join(lines)
                name=l[1:].split('.')[0];lines=[]
            else:lines.append(l.strip())
        yield name,''.join(lines)

def digest(path):
    with open(path,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def annot(cache):
    ref=cache/'Mus_musculus.GRCm38.cdna.all.fa.gz'
    paths=defaultdict(list);cds=defaultdict(list);genes={}
    with gzip.open(cache/'gtf.gz','rt') as f:
        for l in f:
            if not ('gene_name "Grin1"' in l or 'gene_name "Srr"' in l):continue
            t=l.strip().split('\t')
            if t[2] not in ('exon','CDS') or 'transcript_biotype "protein_coding"' not in l:continue
            assert t[6]=='-'
            tid=re.search('transcript_id "([^"]+)',l)[1]
            genes[tid]=re.search('gene_name "([^"]+)',l)[1]
            (paths if t[2]=='exon' else cds)[tid].append((int(t[3]),int(t[4])))
    seqs={t:s for t,s in fasta(ref) if t in paths}
    assert set(paths)==set(cds)==set(seqs)
    rows=[]
    for t in sorted(paths,key=lambda t:(genes[t],t)):
        coords=sorted(paths[t],reverse=True)
        lens=[b-a+1 for a,b in coords]
        seq=seqs[t]
        assert len(seq)==sum(lens)
        coding=[];offset=0
        for a,b in coords:
            for x,y in sorted(cds[t],reverse=True):
                if a<=x<=y<=b:
                    coding.append(seq[offset+b-y:offset+b-x+1])
            offset+=b-a+1
        code=''.join(coding)
        assert len(code)==sum(y-x+1 for x,y in cds[t])
        rows.append((genes[t],t,coords,lens,seq,code))
    return rows


def probes(paths):
    signatures={}
    def junction(t,label,i):
        gene,_,_,lens,seq,cd=byid[t]
        j=sum(lens[:i])
        assert i>0 and i<len(lens)
        p=seq[j-15:j+15]
        assert len(p)==30 and set(p)<=set('ACGT')
        signatures[gene+'_'+label]=p
    byid={t:(g,t,co,l,s,cd) for g,t,co,l,s,cd in paths}
    for _,t,co,l,s,cd in paths:
        if t=='ENSMUST00000114310':
            junction(t,'N1_left',3)
            junction(t,'N1_right',4)
            junction(t,'C1_left',len(l)-2)
            junction(t,'constant',10)
        if t=='ENSMUST00000114307':junction(t,'N1_skip',3)
        if _=='Grin1':
            label=('C1_right_' if 111 in l else 'C1_skip_')+('long' if l[-1]==1304 else 'short')
            junction(t,label,len(l)-1)
        if t=='ENSMUST00000065211':
            junction(t,'U_left',1)
            junction(t,'U_right172',2)
            junction(t,'A_left',6)
            junction(t,'A_right',7)
            junction(t,'constant',4)
        if t=='ENSMUST00000108448':junction(t,'U_right171',2)
        if t=='ENSMUST00000121738':junction(t,'U_skip',1)
        if t=='ENSMUST00000108447':junction(t,'A_skip',6)
    assert len(signatures)==len(set(signatures.values()))==17
    return signatures
def reverse(p):
    return p.translate(str.maketrans('ACGT','TGCA'))[::-1]
def write_table(path,cols,rows):
    with path.open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(cols.split());w.writerows(rows)

def probecheck(paths,cache,out):
    sig=probes(paths)
    expected={t:g for g,t,*rest in paths}
    hits=defaultdict(list)
    for t,s in fasta(cache/'Mus_musculus.GRCm38.cdna.all.fa.gz'):
        for k,q in sig.items():
            if q in s or reverse(q) in s:
                hits[k].append(t)
    for k in sorted(sig):
        ok=[t for t in hits[k] if t in expected]
        assert ok and all(expected[t]==k.split('_')[0] for t in ok)
    write_table(out/'signatures181.tsv','label signature coding_paths other_hits',
      ((k,sig[k],','.join(sorted(t for t in hits[k] if t in expected)),','.join(sorted(t for t in hits[k] if t not in expected)) or '-') for k in sorted(sig)))

def check(cache):
    for line in (Path(__file__).parent/'ig1.sha256').read_text().splitlines():
        h,f=line.split()
        if f.startswith(('Mus_musculus','GSE15868','gtf.gz')):
            assert digest(cache/f)==h,f

def features(paths,cache,out):
    tx=[t for g,t,*r in paths]
    labels=[]
    for g,t,coords,lens,seq,cds in paths:
        if g=='Grin1':
            f=(int(63 in lens),int(111 in lens),int(lens[-1]==1304))
        else:
            f=(int(226 in lens),int(75 in lens),int(len(cds)==1017))
        labels.append([g,t,len(seq),len(cds),hashlib.sha256(cds.encode()).hexdigest(),*f])
    write_table(out/'iso181_paths.tsv','gene transcript cDNA_nt CDS_nt CDS_sha256 N1_or_U C1_or_A long_or_full',labels)
    gr=np.array([x[0]=='Grin1' for x in labels]);sr=~gr
    n,c,long=np.array([x[5:] for x in labels],bool).T
    assert len(set(tuple(x[5:]) for x in labels if x[0]=='Grin1'))==8
    assert len(set(x[4] for x in labels if x[0]=='Srr' and x[3]==1017))==1 and sum(sr&long)==3
    variants=[('N1',gr&n,gr),('C1',gr&c,gr),('long',gr&long,gr),
              ('C1_in_long',gr&long&c,gr&long),('C1_in_short',gr&~long&c,gr&~long),
              ('N1_and_C1',gr&n&c,gr),('N1_in_long',gr&long&n,gr&long),('N1_in_short',gr&~long&n,gr&~long),
              ('U_full',sr&n&long,sr&long),('U_all',sr&n,sr),
              ('U_172',sr&n&long&np.array([x[1]!='ENSMUST00000108448' for x in labels]),
                   sr&long&np.array([x[1]!='ENSMUST00000108448' for x in labels])),
              ('A_in_171',sr&np.array([x[1]=='ENSMUST00000108448' for x in labels]),sr&np.array([x[1] in ('ENSMUST00000108447','ENSMUST00000108448') for x in labels])),
              ('full_Srr',sr&long,sr)]
    results=[];per=[];bounds=[]
    for region,num in [('CTX',2),('HPC',1)]:
        path,=list(cache.glob('GSE15868'+str(num)+'*TPM*gz'))
        with gzip.open(path,'rt') as f:
            rd=csv.reader(f,delimiter='\t')
            names=next(rd)[3:]
            data={r[0].split('.')[0]:list(map(float,r[1:])) for r in rd if r[0].split('.')[0] in tx}
        assert set(data)==set(tx)
        mat=np.array([data[t] for t in tx])
        assert (mat[:,0]==[x[2] for x in labels]).all()
        groups=[('S',list(range(4)),[4,5,6])] if num==2 else [('S',[0,1],[2,3,4]),('N',[5,6],[7,8]),('global',[11,12,13],[9,10])]
        for mod,ctrl,loss in groups:
            ks=ctrl+loss
            assert all(('Ctrl' in names[i] or 'WT' in names[i]) for i in ctrl) and all('KO' in names[i] for i in loss)
            m=len(ctrl)
            for mode in ('TPM','mass_proxy'):
                x=mat[:,2:][:,ks]
                if mode=='mass_proxy':x=x*mat[:,1:2]
                vals={}
                for feat,yes,univ in variants:
                    y=x[yes].sum(0);tot=x[univ].sum(0)
                    if min(tot)<=0:continue
                    f=y/tot;vals[feat]=f
                    a=f[:m].mean();b=f[m:].mean()
                    change=[np.delete(f[m:],k-m).mean()-a if k>=m else b-np.delete(f[:m],k).mean() for k in range(len(ks))]
                    results.append((region,mod,mode,feat,*[round(z,6) for z in [a,b,100*(b-a),100*min(change),100*max(change),y[:m].mean(),y[m:].mean(),tot[:m].mean(),tot[m:].mean()]]))
                    for j,k in enumerate(ks):
                        per.append((region,names[k],mode,feat,*[round(v,8) for v in (f[j],y[j],tot[j])]))
                # Joint abundance range compatible with the two global marginals alone.
                a=vals['N1']; b=vals['C1'];both=vals['N1_and_C1']
                lo=np.maximum(a+b-1,0);hi=np.minimum(a,b)
                assert np.all((both>=lo-1e-8)&(both<=hi+1e-8))
                bounds.append((region,mod,mode,*[round(100*v,5) for v in (lo[m:].mean()-hi[:m].mean(),both[m:].mean()-both[:m].mean(),hi[m:].mean()-lo[:m].mean())]))
    write_table(out/'iso181.tsv','region deletion weighting feature ctrl loss delta_pp minLOO maxLOO ctrl_num loss_num ctrl_total loss_total',results)
    write_table(out/'iso181_samples.tsv','region library weighting feature fraction numerator denominator',per)
    write_table(out/'iso181_bounds.tsv','region deletion weighting lower_pp fitted_pp upper_pp',bounds)


def sensitivity(out):
    def hill(a,k,n):return a**n/(k**n+a**n)
    data=[]
    for process,k,n in [('Rac',.22,2.1),('ElimL',.22,1.7),('ElimD',.41,1.9)]:
        for start in [2.7,2.5,1.0,.5,.3]:
            end=start-.148
            a=hill(start,k,n);b=hill(end,k,n)
            data.append([process,k,n,start,round(end,3),round(a,6),round(b,6),round(100*(b-a),6)])
    write_table(out/'iso181_sensitivity.tsv','function K_mM Hill ATP_start_mM ATP_end_mM initial final delta_pp',data)

if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:3])
    check(cache)
    paths=annot(cache)
    features(paths,cache,out)
    sensitivity(out)
    if '--fast' not in sys.argv:probecheck(paths,cache,out)
