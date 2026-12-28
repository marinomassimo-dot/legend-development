"""Coverage check only. Pass directory with the original UCSC metadata arrays."""
from pathlib import Path
import numpy as np, json, csv, gzip, hashlib, sys
root=Path(sys.argv[1])
out=Path(__file__).parent
manifest=[]
def read(f):
 b=(root/f).read_bytes()
 manifest.append((f,hashlib.sha256(b).hexdigest()))
 return b
metadata=json.loads(read("ucsc.json"))
def field(name,label):
 m=next(x for x in metadata["metaFields"] if x["name"]==name)
 arr=np.frombuffer(gzip.decompress(read(name+".bin.gz")),m["arrType"].lower())
 assert arr.size==metadata["sampleCount"]
 if type(label)==str:
  names,counts=zip(*m["valCounts"])
  assert list(np.bincount(arr))==list(counts)
  label=names.index(label)
 return arr==label
keep=field("gene_target","Wwox") & field("num_guides",1) & field("predicted_subclass","319 Astro-TE NN")
with (out/"coverage.tsv").open('w') as f:
 print("region\ttargeted_nuclei",file=f)
 for place in ["HIP","Isocortex"]:print(place,int((keep&field("region_level2",place)).sum()),sep='\t',file=f)
with (out/"coverage_files.tsv").open('w') as f:
 print("file\tsha256",file=f)
 for a,b in sorted(set(manifest)):print(a,b,sep='\t',file=f)
