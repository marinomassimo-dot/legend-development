"""Public inclusion criteria from the original authors in the archived code version."""
from weak import *
import requests,hashlib,time
rev='9a0bea8f33e4f43b4881c5e5756aad21cdbb9920'
def fetch(src):
 root='https://raw.githubusercontent.com/nsteinme/steinmetz-et-al-2019/'+rev+'/behavior/inclusionData/neurons/'
 for row in json.loads((src/'archive.json').read_text())['files']:
    fn=src/('mask'+str(row['i'])+'.npy')
    if not fn.exists():
        r=requests.get(root+row['name'][:-4]+'_inclNeurons.npy',timeout=35)
        r.raise_for_status()
        assert r.content[:6]==b'\x93NUMPY'
        fn.write_bytes(r.content)
    x=np.load(fn,allow_pickle=False)
    print(row['i'],x.shape,x.dtype,x.min(),x.max(),x.sum(),flush=True)
if __name__=='__main__':fetch(Path(sys.argv[1]))
