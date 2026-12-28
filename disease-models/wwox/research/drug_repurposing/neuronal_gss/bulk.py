from pathlib import Path
import csv,gzip,re,hashlib,numpy as np
import sys
root=Path(sys.argv[1]);out=Path(__file__).parent
src=[]
def op(p):
 src.append([p.name,hashlib.sha256(p.read_bytes()).hexdigest()])
 return gzip.open(p,'rt')
def save(n,h,a):
 with open(out/(n+'.tsv'),'w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(h.split());w.writerows(a)
genes='Slc1a1 Gss Gclc Gclm Gsr Abcc1 Ggt1 Ggt5 Ggt7 Anpep Dpep1 Slc7a11 Slc1a2 Slc1a3 Slc15a2 Arl6ip5 Rab11a Rab11b Rtn2 Nfe2l2 Snap25 Syp Rbfox3 Map2 Tubb3 Cldn5 Flt1 Kdr Pecam1 Esam Rgs5 Pdgfrb Abcc9 Kcnj8 Acta2 Gja1 Aldh1l1 Aqp4 Slc1a4'.split()
meta={}
with op(root/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz') as f:
 for l in f:
  if '\ttranscript\t' not in l:continue
  a=dict(re.findall(r'(\w+) "([^"]+)"',l))
  if a.get('gene_name') in genes:
   meta[a['transcript_id']]=(a['gene_name'],a['transcript_biotype']=='protein_coding' and 'cds_start_NF' not in l and 'cds_end_NF' not in l)
rows=[];obs=[]
for ac,ct,ko in [('158681','S_Ctrl_','S_KO_'),('158682','CRTX_S_Ctrl_','CRTX_S_KO_'),('156243','cwt','cko')]:
 hu=ac=='156243'; folder=root/'geo'/('GSE'+ac)
 d={}; cod={};hmap={('G6PD' if g=='G6pdx' else g.upper()):g for g in genes}
 with op(next(folder.glob('*count_table.txt.gz' if hu else '*TPM_Table.txt.gz'))) as f:
  r=csv.reader(f,delimiter='\t');off=1 if hu else 3; labs=next(r)[off:]
  c=[i for i,l in enumerate(labs) if l.startswith(ct)]; k=[i for i,l in enumerate(labs) if l.startswith(ko)]
  total=np.zeros(len(labs))
  for row in r:
   v=np.array(row[off:],float);total+=v
   if hu:g,pc=hmap.get(row[0]),False
   else:g,pc=meta.get(row[0].split('.')[0],('',False))
   if not g:continue
   d[g]=d.get(g,0)+v
   if pc:cod[g]=cod.get(g,0)+v
 if hu:d={g:v*1e6/total for g,v in d.items()}
 for cat,data in [('total',d),('coding_complete',cod)]:
  if not data:continue
  for g,v in data.items():
   for i in c+k:obs.append([ac,labs[i],'control' if i in c else 'KO',cat,g,v[i]])
  for name,gg in [(g,[g]) for g in genes]:
   if any(g not in data or min(data[g][c+k])<=0 for g in gg):continue
   z=np.log2(np.stack([data[g][c+k] for g in gg])).mean(0)
   a=z[:len(c)];b=z[len(c):]
   loo=[2**(b.mean()-np.delete(a,i).mean()) for i in range(len(a))]+[2**(np.delete(b,i).mean()-a.mean()) for i in range(len(b))]
   rows.append([ac,cat,name,len(c),len(k),*np.round([2**a.mean(),2**b.mean(),2**(b.mean()-a.mean()),min(loo),max(loo)],5)])
save('tissue','GSE class label n_ctrl n_ko ctrl_geo_mean ko_geo_mean ratio omit_min omit_max',rows)
save('libraries','GSE library arm class gene_mouse_label TPM_or_CPM',obs)
save('tissue_files','file sha256',src)
