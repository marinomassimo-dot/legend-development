"""Fixed prefix audit. Run in a folder with hum.json, hg38umap.gz and ena.tsv. Aggregates only."""
import gzip,sys,json,hashlib,time,csv,urllib.request as req,zlib,multiprocessing as mp
from pathlib import Path
from collections import Counter
lo,hi=78432752,79211607
a=json.load(open('hum.json'))
assert a['genome']=='hg38'
s=a['dna'][lo-a['start']:hi-a['start']].encode();assert len(s)==hi-lo
assert len(sys.argv)==2 and sys.argv[1] in ('inside','strict')
suffix='.'+sys.argv[1]
if suffix=='.strict':
 mask=bytearray(s)
 for file,track in [('overlap.json','ncbiRefSeq'),('genc.json','wgEncodeGencodeCompV47')]:
  for r in json.load(open(file))[track]:
   spans=[(r['txStart'],r['txEnd'])] if r['name2']!='WWOX' else [(int(a),int(b)) for a,b in zip(r['exonStarts'].strip(',').split(','),r['exonEnds'].strip(',').split(','))]
   for start,end in spans:
    x=max(0,start-lo);y=min(len(s),end-lo)
    if x<y:mask[x:y]=b'N'*(y-x)
 s=bytes(mask)
lookup={}
tr=bytes.maketrans(b'ACGT',b'TGCA')
for line in gzip.open('hg38umap.gz','rb'):
 if not line.startswith(b'chr16\t'):continue
 i,j=map(int,line.split()[1:3])
 for p in range(max(1000,i-lo+36),min(len(s)-1000,j-lo-36)-63):
  k=s[p:p+64]
  if k.upper()!=k or b'N' in k:continue
  for key,sign in [(k,'+'),(k.translate(tr)[::-1],'-')]:
   lookup[key]=(p+lo,sign) if key not in lookup else None
print('Eligible starts by intron quartile',Counter(1+4*(v[0]-lo)//len(s) for v in lookup.values() if v and v[1]=='+'),flush=True)
def get(r):
 run=r['run_accession'];u='https://'+r['fastq_ftp'];n=int(r['fastq_bytes']);l=16000000
 unz=zlib.decompressobj(31);carry=b'';seen=0;sites=set();hq=set();h=hashlib.sha256()
 for start in range(0,n,l):
  end=min(n,start+l)
  for t in range(10):
   try:
    with req.urlopen(req.Request(u,headers={'Range':f'bytes={start}-{end-1}'}),timeout=36) as res:
     assert res.status==206 and res.headers.get('Content-Range')==f'bytes {start}-{end-1}/{n}'
     v=res.read();assert len(v)==end-start;break
   except Exception as e:
    if t==9:raise
    time.sleep(2+t)
  v=unz.decompress(v)
  pos=0
  while pos<len(v):
   lines=(carry+v[pos:pos+1000000]).split(b'\n');pos+=1000000
   stop=4*((len(lines)-1)//4);carry=b'\n'.join(lines[stop:])
   for i in range(0,stop,4):
    assert lines[i].startswith(b'@') and lines[i+2].startswith(b'+') and len(lines[i+1])==len(lines[i+3])==86
    seq=lines[i+1];qual=lines[i+3]
    h.update(seq);h.update(qual);seen+=1
    v1=lookup.get(seq[11:75])
    if v1:
     sites.add(v1)
     if min(qual[11:75])>=53:hq.add(v1)
    if seen==2000000:
     out=[run,seen,h.hexdigest()]
     for sign in ['-','+']:
      for pool in [sites,hq]:
       for q in range(4):out.append(sum(1 for p,d in pool if d==sign and 4*(p-lo)//len(s)==q))
     Path(run+suffix).write_text('\t'.join(map(str,out))+'\n')
     print(out,flush=True);return
 raise ValueError(run)
if __name__=='__main__':
 runs=list(csv.DictReader(open('ena.tsv'),delimiter='\t'))
 with mp.get_context('fork').Pool(2) as pool:pool.map(get,[r for r in runs if not Path(r['run_accession']+suffix).exists()])
