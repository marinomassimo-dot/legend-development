"""Non-biological synthetic strings only. Verify assignment counts against a brute force implementation."""
from pathlib import Path
import tempfile,gzip,csv,subprocess,io,random,collections
rng=random.Random(137)
word=lambda n:''.join(rng.choices('ACGT',k=n))
rc=lambda s:s.translate(str.maketrans('ACGT','TGCA'))[::-1]
kmer=lambda t:min(t,rc(t))
names=['NPY','SARM1','GAD1','OTHER']
ref=[word(450)for _ in names]
ref[3]=ref[1][:78]+rc(ref[0][230:307])+ref[3]
ref[2]=ref[0][110:175]+ref[2]
with tempfile.TemporaryDirectory()as d:
 d=Path(d)
 with gzip.open(d/'a.gz','wt')as f:
  for i,s in enumerate(ref[:3]):f.write('>simulated gene_symbol:'+names[i]+' extra\n'+s[:100]+'\n'+s[100:]+'\n')
  f.write('>simulated gene_symbol:NPY extra\n'+ref[0]+'\n')
 with gzip.open(d/'b.gz','wt')as f:
  f.write('>artificial\n'+ref[3]+'\n')
 catalog=collections.defaultdict(set)
 for gene,s in zip(names,ref):
  for i in range(len(s)-30):
   catalog[kmer(s[i:i+31])].add(gene)
 u={k:next(iter(v))for k,v in catalog.items() if len(v)==1 and 'OTHER' not in v}
 matches=collections.Counter()
 starts=collections.defaultdict(collections.Counter)
 covered=collections.defaultdict(set)
 amb=0
 with gzip.open(d/'reads.gz','wt') as f:
  for i in range(5000):
   s=rng.choice(ref)
   p=rng.randrange(0,len(s)-86)
   r=s[p:p+86]
   if i%2:r=rc(r)
   if i%7==0:r=r[:42]+ref[1][140:184]
   if i%11==0:r=r[:26]+'N'+r[27:]
   q=list('5'*86)
   for _ in range(i%4):q[rng.randrange(86)]='4'
   q=''.join(q)
   f.write('@simulated\n'+r+'\n+\n'+q+'\n')
   hit=[]
   for j in range(56):
    k=kmer(r[j:j+31])
    if k in u and min(q[j:j+31])>='5':hit.append((u[k],k,j))
   if not hit: continue
   if len(set(j[0]for j in hit))>1:amb+=1;continue
   g=hit[0][0]
   matches[g]+=1
   if any(hit[j+20][2]-hit[j][2]==20 for j in range(len(hit)-20)):
    starts[g][hit[0][1]]+=1
    covered[g].update(x[1] for x in hit)
 with tempfile.TemporaryDirectory()as t:
  exe=t+'/counter'
  subprocess.run(['c++','-std=c++17','-O2',str(Path(__file__).resolve().with_name('expression_check.cpp')),'-lz','-o',exe],check=True)
  result=subprocess.check_output([exe,d/'a.gz',d/'b.gz',d/'reads.gz'],text=True)
 for r in csv.DictReader(io.StringIO(result),delimiter='\t'):
  g=r['gene']
  expected=[5000,amb,sum(a==g for a in u.values()),matches[g],sum(starts[g].values()),len(starts[g]),max(starts[g].values(),default=0),len(covered[g])]
  assert list(map(int,list(r.values())[1:]))==expected
 print('5000 randomized strings against independent brute-force counts. All 51 rows agree. Ambiguous rejected:',amb)
