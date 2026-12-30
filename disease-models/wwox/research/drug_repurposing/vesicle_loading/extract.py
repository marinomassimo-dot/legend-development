"""Decode the openly accessible UCSC isocortical inhibitory screen, no raw export to git."""
from common import *
from panels import *
import sys,json,gzip,zlib
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'axonal_reserve_20261225'))
from mosaic import animals
cache=Path(sys.argv[1])
info=json.loads((cache/'dataset.json').read_text())
meta={i['name']:i for i in info['metaFields']}
def load(k):
 x=np.frombuffer(gzip.decompress((cache/(k+'.gz')).read_bytes()),meta[k]['arrType'].lower())
 assert len(x)==info['sampleCount'];return x
def labels(k):return [a for a,n in meta[k]['valCounts']]
tag=load('gene_target')
assert labels('gene_target')[:4]==['Unassigned','Multiple','Non_target','Safe_target']
region=load('region_level2')
inh=load('neuron_type')==labels('neuron_type').index('GABA')
ctx=region==labels('region_level2').index('Isocortex')
hip=region==labels('region_level2').index('HIP')
alltypes='--classes' in sys.argv
idx=(tag>=2)&(ctx|hip)&inh
if alltypes:
    chosen=np.isin(tag,[labels('gene_target').index(g) for g in ['Wwox','Non_target','Safe_target']])
    idx=chosen & (ctx|hip) & (inh|(load('neuron_type')==labels('neuron_type').index('Glut')))
depth=load('numRNAUMIs')[idx].astype(float)
m=animals(cache/'media-3.xlsx')
cats=np.column_stack([load(k)[idx] for k in ('source','batch','predicted_group','predicted_subclass')])
litter=np.array([m[s][0] for s in labels('source')])[cats[:,0]]
age=np.array([m[s][2] for s in labels('source')])[cats[:,0]]
d=dict(inh=inh[idx],names=np.array(labels('gene_target')),sub=np.array(labels('predicted_subclass')),dep=depth,cat=cats,lit=litter,age=age,cx=ctx[idx],tag=tag[idx])
hashes=[]
for k in 'dataset.json index.json media-3.xlsx batch.gz source.gz gene_target.gz numRNAUMIs.gz predicted_group.gz predicted_subclass.gz region_level2.gz neuron_type.gz'.split():
 hashes.append([k,digest(cache/k)])
if '--routes' in sys.argv:
 from resources import extra
 genes=sorted(set(genes+extra))
if '--assembly' in sys.argv or '--factors' in sys.argv:
 from assembly import new
 genes=sorted(set(genes+new))
for g in genes:
 if g=='Gapdh':continue
 p=cache/(g+'.bin')
 hashes.append([p.name,digest(p)])
 b=zlib.decompress(p.read_bytes())
 pos=2+int.from_bytes(b[:2],'little')
 assert b[2:pos].decode()==g
 v=np.expm1(np.frombuffer(b,dtype='<f4',offset=pos)[idx].astype(float))*depth/10000
 assert v.min()>=0 and np.abs(v-np.rint(v)).max()<.001
 d[g]=np.rint(v).astype('int32')
print(len(depth),len(set(litter)),len(set(cats[:,0])),len(set(tag[idx])))
if '--routes' in sys.argv:save('routes_inputs_mosaic.tsv','file sha256',hashes)
elif '--factors' in sys.argv:save('factors_mosaic.tsv','file sha256',hashes)
elif '--assembly' in sys.argv:save('assembly_inputs_mosaic.tsv','file sha256',hashes)
elif not alltypes:save('mosaic_inputs.tsv','file sha256',hashes)
np.savez(cache/'block.tmp.npz',**d)
(cache/'block.tmp.npz').replace(cache/('factors.npz' if '--factors' in sys.argv else 'assembly.npz' if '--assembly' in sys.argv else 'routes.npz' if '--routes' in sys.argv else 'classes.npz' if alltypes else 'block.npz'))
