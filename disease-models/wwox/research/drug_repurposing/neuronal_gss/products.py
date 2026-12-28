"""Public P17 Gss product sensitivity. Run with files and the Ensembl 92 peptide archive as arguments."""
from pathlib import Path
import csv,gzip,sys,re,hashlib,statistics as st
from collections import defaultdict
from difflib import SequenceMatcher
base=Path(sys.argv[1])
src=base/'coordination/GC_220_ISOFORMS_20261217/source'
out=Path(__file__).parent
manifest=[]
def op(p):
 manifest.append([p.name,hashlib.sha256(p.read_bytes()).hexdigest()])
 return gzip.open(p,'rt')
def write(name,header,rows):
 with open(out/(name+'.tsv'),'w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header.split());w.writerows(rows)
with op(src/'mouse_reference.gz') as f:
 (ref,)=[line.rstrip().split('\t')[-1] for line in f if line.startswith('P51855\tGss\t')]
assert len(ref)==474
ann={};coding={};sizes=defaultdict(int)
with op(src/'r92.gtf.gz') as f:
 for r in f:
  if '\ttranscript\t' not in r and not ('\texon\t' in r and 'gene_name "Gss";' in r):continue
  a=dict(re.findall(r'(\w+) "([^"]+)"',r))
  key=a['transcript_id']+'.'+a['transcript_version']
  if '\texon\t' in r:
   b=r.split('\t');sizes[key]+=int(b[4])-int(b[3])+1;continue
  ok=a['transcript_biotype']=='protein_coding' and 'cds_start_NF' not in r and 'cds_end_NF' not in r
  if ok:coding[key]=a['gene_id']
  if a.get('gene_name')=='Gss':ann[key]=a['transcript_name'],a['transcript_biotype'],ok
seq=defaultdict(str);pid={}
with op(Path(sys.argv[2])) as f:
 for r in f:
  if r.startswith('>'):
   k=re.search(r'transcript:(\S+)',r)
   k=k[1] if k else ''
   if k in ann:pid[k]=r.split()[0][1:]
  elif k in ann:seq[k]+=r.strip()
matches=[k for k in seq if seq[k]==ref]
assert len(matches)==1
p=matches[0]
rows=[]
for k,(name,b,complete) in sorted(ann.items()):
 s=seq.get(k,'')
 delta=','.join(f'{o}:{a+1}-{z}' for o,a,z,c,d in SequenceMatcher(None,ref,s,autojunk=False).get_opcodes() if o!='equal') if s else ''
 rows.append([name,k,sizes[k],b,int(complete),pid.get(k,''),len(s),hashlib.sha256(s.encode()).hexdigest() if s else '',int(s==ref),delta or 'none'])
write('identity','label transcript length_nt class complete_CDS peptide aa sequence_SHA256 exact_P51855 changes_reference_1based',rows)
samples=[];est=[];background=[]
for acc,arms in [('158681',[('Syn','S_Ctrl_','S_KO_'),('progenitor','N_Ctrl_','N_KO_'),('global','WT_','KO_')]),('158682',[('cortex','CRTX_S_Ctrl_','CRTX_S_KO_')])]:
 folder=base/'geo'/('GSE'+acc)
 data={};other=defaultdict(list)
 with op(next(folder.glob('*TPM_Table.txt.gz'))) as f:
  r=csv.reader(f,delimiter='\t');labs=next(r)[3:]
  for u in r:
   k=u[0]
   if k in ann:
    assert int(u[1])==sizes[k],k
    data[k]=list(map(float,u[3:]))
   if k in coding:other[coding[k]].append((k,list(map(float,u[3:]))))
 assert data.keys()==ann.keys(),(data.keys(),ann.keys())
 for model,c,t in arms:
  C=[i for i,l in enumerate(labs) if l.startswith(c)]
  K=[i for i,l in enumerate(labs) if l.startswith(t)]
  def mean(v,ids):return st.mean(v[i] for i in ids)
  def sumv(ks):return [sum(data[k][i] for k in ks) for i in range(len(labs))]
  complete=sumv([k for k in ann if k in coding])
  for i in C+K:samples.append([acc,model,labs[i],'control' if i in C else 'loss',*[data[k][i] for k in sorted(ann)]])
  variants={ann[k][0]:v for k,v in data.items()}
  variants.update(total=sumv(ann),complete=complete,exact=data[p],exact_fraction=[a/b if b else None for a,b in zip(data[p],complete)])
  for name,v in variants.items():
   a=mean(v,C);b=mean(v,K)
   def ratio(c,k):
    d=mean(v,c)
    return mean(v,k)/d if d else None
   om=[ratio([i for i in C if i!=s],[i for i in K if i!=s]) for s in C+K]
   pos=[x for x in om if x!=None]
   est.append([acc,model,name,len(C),len(K),a,b,ratio(C,K),sum(v[i]==0 for i in C),sum(v[i]==0 for i in K),min(pos,default=None),max(pos,default=None),len(pos)])
  # Compare with low-abundance transcripts having at least one other complete coding transcript.
  a=mean(data[p],C);b=mean(complete,C);fold=mean(data[p],K)/a
  for method in ('unrestricted','positive_controls'):
   pairs=[]
   for gene,vs in other.items():
    if len(vs)<2 or gene==coding[p]:continue
    u=sum(mean(v,C) for _,v in vs)
    if not b/2<=u<=2*b:continue
    for key,v in vs:
     m=mean(v,C)
     if a/2<=m<=a*2 and (method=='unrestricted' or min(v[i] for i in C)>0):
      pairs.append((gene,mean(v,K)/m))
   background.append([model,method,len(pairs),len(set(k for k,_ in pairs)),sum(y<=fold for _,y in pairs),sum(y==0 for _,y in pairs)])
write('product_samples','GSE group sample arm '+' '.join(ann[k][0] for k in sorted(ann)),samples)
write('products','GSE group measure n_ctrl n_loss ctrl loss fold zeros_ctrl zeros_loss omission_min omission_max defined_omissions',est)
write('background','group method transcripts genes equal_or_lower all_loss_zero',background)
write('product_inputs','file sha256',manifest)
# Potentially distinguishing single-read windows based on ordered coordinates, within the nine models only.
paths=defaultdict(list)
with gzip.open(src/'r92.gtf.gz','rt') as f:
 for r in f:
  if '\texon\t' not in r or 'gene_name "Gss";' not in r:continue
  a=dict(re.findall(r'(\w+) "([^"]+)"',r))
  b=r.split('\t');k=a['transcript_id']+'.'+a['transcript_version']
  assert b[6]=='-'
  paths[k].extend(range(int(b[4]),int(b[3])-1,-1))
for k,v in paths.items():assert sorted(v,reverse=True)==v
res=[]
for length in [1,50,75,100,150]:
 windows={k:{tuple(v[i:i+length]) for i in range(len(v)-length+1)} for k,v in paths.items()}
 for k in sorted(ann):
  if k not in coding:continue
  other=windows[next(j for j in ann if j!=k and j in coding)]
  diff=windows[k]-set.union(*(v for j,v in windows.items() if j!=k))
  res.append([ann[k][0],length,len(windows[k]),len(windows[k]-other),len(diff),len(diff)/len(windows[k])])
write('windows','label nt windows unique_vs_other_complete unique_within_gene fraction_within_gene',res)
assert ref[23]=='D' and ref[41:45]=='SDVV'
