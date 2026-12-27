from pathlib import Path
out=Path(__file__).parent
import numpy as np,csv,hashlib,sys,json,struct,gzip,zlib,re,zipfile,xml.etree.ElementTree as ET
from collections import defaultdict
out=Path(__file__).parent
files=Path(sys.argv[1])
sources={}
def read(k):
 q=files/k
 b=q.read_bytes()
 sources[k]=hashlib.sha256(b).hexdigest()
 return b
def save(name,heads,a):
 with open(out/(name+'.tsv'),'w') as f:
  c=csv.writer(f,delimiter='\t',lineterminator='\n');c.writerow(heads.split());c.writerows(a)

m=json.loads(read('ucsc.json'))
def field(key):
 k=next(k for k in m['metaFields'] if k['name']==key)
 x=np.frombuffer(gzip.decompress(read(key+'.bin.gz')),dtype=k['arrType'].lower())
 assert len(x)==m['sampleCount']
 if 'valCounts' in k:
  v,n=zip(*k['valCounts'])
  assert list(np.bincount(x))==list(n)
  return x,v
 return x,None
import io
with zipfile.ZipFile(io.BytesIO(read('mouse_s3.xlsx'))) as z:
 strings=[''.join(t.itertext()) for t in ET.fromstring(z.read("xl/sharedStrings.xml"))]
 units={}
 for row in ET.fromstring(z.read("xl/worksheets/sheet1.xml")).findall('.//{*}row')[2:]:
  r={re.sub('[0-9]','',c.get('r')):strings[int(c.findtext('{*}v'))] if c.get('t')=='s' else c.findtext('{*}v') for c in row.findall('{*}c') if c.get('v') is not None or c.findtext('{*}v') is not None}
  if 'A' in r: units['mouse'+r['A']]=r['B']
arms=['Wwox','Non_target','Safe_target']
t,l=field('gene_target')
idx=np.flatnonzero(np.isin(t,[l.index(x) for x in arms]) & (field('num_guides')[0]==1))
x={'arm':np.array(l,dtype=object)[t[idx]]}
for key in ['source','predicted_class','predicted_subclass','cell_type','region_level2','numRNAUMIs']:
 f,l=field(key);x[key]=np.array(l,dtype=object)[f[idx]] if l else f[idx]
x['bin']=np.floor(np.log2(x['numRNAUMIs'])).astype(int)
genes='Wwox Gss Gclc Gsr Gpx1 Rfk Flad1 Slc52a2 Slc25a32 G6pdx Pgd Idh1 Me1 Nadk Nnt Idh2 Nadk2'.split()
for g in genes:
 v=zlib.decompress(read('gene_'+g+'.z')); n=struct.unpack('<H',v[:2])[0]
 assert v[2:2+n].decode()==g
 y=np.expm1(np.frombuffer(v[2+n:],dtype='<f4')[idx].astype(float))*x['numRNAUMIs']/1e4
 assert np.max(abs(y-np.rint(y)))<.005
 x[g]=np.rint(y).astype(int)
x['joint']=((x['Gsr']>0)&(x['Gpx1']>0)).astype(int)
genes.append('joint')
features=np.stack([np.ones(len(idx)),x['numRNAUMIs']]+[x[g] for g in genes],axis=1)
loo=[];mods=[];res=[];rng=np.random.default_rng(20261227)
for reg in ['HIP','Isocortex']:
 for cell in ['Glut','all']:
  take=[i for i in np.flatnonzero((x['region_level2']==reg)&(x['cell_type']=='Neuron')) if cell=='all' or x['predicted_class'][i].split()[-1]==cell]
  def pools(criteria):
   z=defaultdict(lambda:np.zeros((3,features.shape[1])))
   for i in take:
    key=tuple(x[a][i] for a in ('source','bin','predicted_class')+criteria)
    z[key][arms.index(x['arm'][i])]+=features[i]
   return z
  coarse=pools(());fine=pools(('predicted_subclass',))
  common={k:v for k,v in fine.items() if min(v[:,0])>0}
  trimmed=defaultdict(lambda:np.zeros(features.shape[1]))
  for k,v in common.items():trimmed[k[:-1]]+=v[0]
  for mode in ('class','class_same_subset','subclass'):
   grouped=defaultdict(lambda:np.zeros_like(features[:3]))
   for k,v in (common if mode=='subclass' else coarse).items():
    if min(v[:,0])<=0:continue
    a=v.copy()
    if mode=='class_same_subset':
     if k not in trimmed:continue
     a[0]=trimmed[k]
    grouped[k[0]]+=a*a[0,0]/a[:,[0]]
   p=np.stack(list(grouped.values()));lit=np.array([units[u] for u in grouped])
   ls=np.unique(lit)

   # Resample whole litters; pooled ratio check and equal mouse weighting kept distinct.
   choose=rng.multinomial(len(ls),np.ones(len(ls))/len(ls),size=5000)
   w=choose@np.array([lit==v for v in ls],float)
   A=p[:,:,2:]/p[:,:,1,None]*1e6
   for b in [1,2]:
    with np.errstate(divide='ignore',invalid='ignore'):
     Z=np.log2((w@A[:,0,:])/(w@A[:,b,:]))
     r=np.log2(A[:,0,:].mean(0)/A[:,b,:].mean(0))
    def report(name,d,y):
     y=y[np.isfinite(y)]
     mods.append([reg,cell,mode,arms[b],name,round(2**d,4),len(y),*(np.round(2**np.quantile(y,[.025,.975]),4) if len(y) else ['NA','NA'])])
    for name,gg in [('PPP','G6pdx Pgd'),('alt','Idh1 Me1'),('B2','Slc52a2 Rfk Flad1'),('mito','Idh2 Nnt')]:
     ids=[genes.index(g) for g in gg.split()]
     d=r[ids].mean();y=Z[:,ids].mean(1)
     report(name,d,y)
     report(name+'_vs_Gsr',d-r[genes.index("Gsr")],y-Z[:,genes.index("Gsr")])
    for omit in ['none',*ls]:
     mask=lit!=omit
     for scale in ['pooled','mouse']:
      vals=A[mask].mean(0) if scale=='mouse' else p[mask,:,2:].sum(0)/p[mask,:,1,None].sum(0)
      r=vals[0]/vals[b]
      for label,names in [('PPP','G6pdx Pgd'),('B2','Slc52a2 Rfk Flad1'),('Gsr','Gsr'),('Gpx1','Gpx1'),('Flad1','Flad1'),('Gss','Gss')]:
       rr=np.prod([r[genes.index(i)] for i in names.split()])**(1/len(names.split()))
       loo.append([reg,cell,mode,arms[b],scale,omit,label,round(rr,5),round(rr/r[genes.index("Gsr")],5)])
   for j,g in enumerate(genes):
    if g=="joint":continue
    u=p[:,:,2+j];cpm=1e6*u/p[:,:,1]
    for b in [1,2]:
     q=cpm.mean(0);alt=u.sum(0)/p[:,:,1].sum(0)
     boot=(w@cpm[:,0])/(w@cpm[:,b])
     res.append([reg,cell,mode,g,arms[b],len(ls),len(p),int(p[:,0,0].sum()),int(u[:,0].sum()),int(p[:,0,-1].sum()),round(q[0],3),round(q[b],3),round(q[0]/q[b],4),round(alt[0]/alt[b],4),*np.round(np.quantile(boot,[.025,.975]),4)])
save('sensitivity','region neurons matching control scale omitted_litter item ratio relative_Gsr',loo)
save('modules','region neurons matching control module ratio valid_resamples resample_025 resample_975',mods)
save('mosaic','region neurons matching gene control litters mice targeted targetUMI co_detected_Gsr_Gpx1 CPM_t CPM_c ratio_mouse ratio_pooled resample_025 resample_975',res)
save('mosaic_files','file sha256',sorted(sources.items()))

