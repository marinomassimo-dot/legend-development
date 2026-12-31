"""Public H9 CAGE 5' ends. Fixed assembly, no individual-level inference or imputation."""
import hashlib,sys,gzip,re,csv,math,itertools
from pathlib import Path
from collections import defaultdict,Counter
from choices import out,rows
from ordinals import save
genes='GABBR1 GABBR2 WWOX GAD1 GAD2 SLC17A7 SLC32A1 ADORA1 SNAP25 KCNJ3 KCNJ6 APP KCTD12 KCTD16 KCTD8 PIANP AJAP1'.split()
A={'ENST00000377034','ENST00000462632','ENST00000706533','ENST00000377016'}
B={'ENST00000355973','ENST00000377012'}
def get(iso):
    centers=defaultdict(set);allstarts=defaultdict(list);sel=[]
    with gzip.open(iso/'Homo_sapiens.GRCh38.113.gtf.gz','rt') as f:
        for l in f:
            if '\ttranscript\t' not in l:continue
            u=l.rstrip().split('\t');k='chr'+u[0],u[6]
            a=dict(re.findall(r'(\w+) "([^"]+)"',u[8]))
            x=int(u[3]if k[1]=='+'else u[4])
            h=a.get('gene_name',a['gene_id'])
            allstarts[k].append((x,h))
            if h not in genes or a['transcript_biotype']!='protein_coding':continue
            t=a['transcript_id']
            key='AC' if t in A else 'B' if t in B else 'other'
            centers[h].add((*k,x))
            if h=='GABBR1' and key!='other':centers[key].add((*k,x))
            sel.append([h,t,key,*k,x])
    assert len(centers['AC'])==4 and len(centers['B'])==2
    for name in ('AC','B'):
        for c,strand,tss in centers[name]:
            assert (c,strand)==('chr6','-')
            assert not [(i,g)for i,g in allstarts[c,strand]if g!='GABBR1'and abs(i-tss)<=1000]
    assert min(abs(i-j)for _,_,i in centers['AC']for _,_,j in centers['B'])>1000
    return centers,sel
def count(d,centers):
    tb=defaultdict(list)
    for name,starts in centers.items():
        for chrom,s,tss in starts:
            for b in range((tss-500)>>12,((tss+500)>>12)+1):
                tb[chrom.encode(),s.encode(),b].append((tss,name))
    files=out.parent/'drug_repurposing'/'ethosuximide_20261123'/'results'/'raw_inputs.sha256'
    for l in files.read_text().splitlines():
        sha,name=l.split()
        if not name.startswith('GSM'):continue
        p=d/name
        with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==sha
        hits=Counter();total=0;bad=0;chrs=Counter()
        with gzip.open(p,'rb')as f:
            for row in f:
                parts=row.rstrip().split(b'\t')
                if len(parts)!=6:
                    bad+=1
                    continue
                assert not bad
                ch,i,j,_,_,s=parts
                chrs[ch]+=1
                assert s in (b'-',b'+')
                total+=1;x=int(i)+1 if s==b'+'else int(j)
                cand=tb.get((ch,s,x>>12))
                if not cand:continue
                event=set()
                for z,g in cand:
                    u=abs(x-z)
                    for w in [50,100,250,500]:
                        if u<=w:event.add((w,g))
                hits.update(event)
        print(name,total,bad,len(chrs),flush=True)
        yield name,total,hits,bad,chrs
def run(d,iso,assets,dest):
    centers,sel=get(iso)
    save(dest/'start_models.tsv','gene id path chr strand start1',sorted(sel))
    records=list(count(d,centers))
    assert [r[1] for r in records]==[31702049,14332108,32686868,40730002]
    save(dest/'start_support.tsv','name total bad chr6 chr9 chr16',[ [r[0],r[1],r[3],*(r[4][b] for b in (b'chr6',b'chr9',b'chr16'))]for r in records])
    detail=[];summary=[]
    f,=assets.glob('GSE126075_TPM*gz')
    assert hashlib.sha256(f.read_bytes()).hexdigest()==(out.parent/'vesicle_recovery_20261230'/'cage.sha256').read_text().split()[0]
    with gzip.open(f,'rt')as stream:
        r=csv.reader(stream,delimiter='\t')
        assert next(r)[1:]==['hNSC','Neurons','hNSC_WWOX_del','Neurons_WWOX_del']
        tpm={r[0]:[float(r[i])for i in [1,3,2,4]]for r in r}
    for w in (50,100,250,500,'TPM'):
        vals={}
        for g in sorted(centers):
            if w=='TPM':
                if g not in tpm:continue
                v=tpm[g]
            else:v=[h[w,g]for _,n,h,_,_ in records]
            vals[g]=v
            detail.append([w,g,*v])
        for a,b in [('AC','B'),('GABBR2','GABBR1'),('WWOX','all'),('GABBR1','all'),('GABBR2','all')]:
            if a not in vals or b not in vals and b!='all':continue
            vv=vals[a];zz=vals.get(b,[1]*4 if w=='TPM'else [r[1]/1e6 for r in records])
            for i,stage in [(0,'progenitor'),(2,'neuron')]:
                x,y=vv[i:i+2];u,v=zz[i:i+2]
                ratio=y*u/(x*v) if min(x,y,u,v)>0 and (i==2 or w=='TPM') else 'NA'
                support=int(i==2 and min(x,y,u,v)>=20)if w!='TPM'else 'NA'
                summary.append([w,stage,a,b,x,y,u,v,ratio,support])
    save(dest/'start_hits.tsv','radius gene precursor precursor_KD neurons neurons_KD',detail)
    save(dest/'start_effect.tsv','radius stage target reference base kd ref_base ref_kd fold support',summary)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
