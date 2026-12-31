"""Challenge the scheduler dependence of VR13's two joint candidates, fixed before new draws."""
from joint import *
from history_run import seal,location,root
from paired_summary import read
import hashlib,subprocess
from functools import lru_cache
altseeds=(724169,468291)
orig='while(last[k]+wait>time+1e-8){k=(k+1)%n;if(first==k)return;}'
alternate="""if(last[k]+wait>time+1e-8){
   int ready[64],r=0;
   for(int a=0;a<n;a++)if(last[a]+wait<=time+1e-8)ready[r++]=a;
   if(!r)return;
   k=ready[mix(random^0x2ceb3d4435bfb9c5ULL)%r];
  }"""
def compute(cases=None,draws=altseeds,squared=False,independent=False,preserve=False,spread=False):
    tmp=p.work/'uniform';tmp.mkdir(exist_ok=True)
    src=(root/'history.cpp').read_text();assert src.count(orig)==1
    text=src.replace(orig,alternate).replace(',first=k;', ';')
    if spread:
        for before,after in [
            ('double lag,wait;', 'double lag,wait,hold[64]={};'),
            ('last[k]+wait','last[k]+1+hold[k]'),
            ('last[a]+wait','last[a]+1+hold[a]'),
            ('period-1-lag','period-1-(lag>0?hold[k]:0.)'),
            ('last[k]=time;', 'last[k]=time;hold[k]=((mix(seed^(U(k+1)<<41)^U(uses[k]+1)^0x3f1acd462791c86dULL)&1)?5.:25.);')
        ]:
            assert text.count(before)==1
            text=text.replace(before,after)
    if preserve:
        marker='(on&&a==1?.7:.6)'
        clock=(root/'paired.cpp').read_text()
        assert clock.count(marker)==1 and text.count('#include "paired.cpp"')==1
        text=text.replace('#include "paired.cpp"',clock.replace(marker,'(on?1.:(a==1?.8:.6))'))
    if independent:
        assert text.count('bool block')==1 and text.count('(block?l:0)')==1
        text=text.replace('bool block','int block').replace('(block?l:0)','block')
    if squared:
        term='u.x[a][j]+=x[a][j];'
        assert text.count(term)==1
        text=text.replace(term,'u.x[a][j]+=x[a][j]*x[a][j];')
    fn=tmp/'uniform.cpp';fn.write_text(text)
    binary=tmp/'uniform'
    subprocess.run(['g++','-std=c++17','-O3','-I',str(root),str(fn),'-o',str(binary)],check=True)
    for i,k in enumerate(list(settings())[32:36] if cases is None else cases,32):
        for seed in draws:
            path=tmp/location(p.work,k,p.trials,seed).name
            check=seal(p.work,k,p.trials,seed);check.update(text.encode())
            if not path.exists():
                s=subprocess.check_output([str(binary),str(p.work/'inputs'),*map(str,(*k,p.trials,seed))])
                assert len(s.splitlines())==896
                path.write_bytes(s);h=check.copy();h.update(s);path.with_suffix('.sha256').write_text(h.hexdigest())
            check.update(path.read_bytes());assert check.hexdigest()==path.with_suffix('.sha256').read_text().strip()
            print(i,seed,check.hexdigest()[:10],flush=True)
@lru_cache(maxsize=12)
def fresh(k,seed):
    path=p.work/'uniform'/location(p.work,k,p.trials,seed).name
    data=np.loadtxt(path,dtype=str).reshape(4,14,2,8,30)
    assert np.all(data[:,0,0,0,0]==series)
    v=data[...,6:].astype(float).reshape(4,14,2,8,2,2,3,2)
    assert np.allclose(v.sum(3)[:,:,0],v.sum(3)[:,:,1],atol=2e-9)
    return v,data[...,5].astype(float)
def check():
    combos=read('joint.tsv');out=[];refit=[]
    old={(int(r['i']),int(r['e'])):np.array(list(map(float,r['policy'].split(','))))for r in combos if r['ok']=='1' and r['split']==r['oracle']=='0'}
    assert set(old)=={(33,34),(35,34)}
    grid=list(settings())
    for i,e in itertools.product(range(32,36),repeat=2):
        a,b=[matrix(grid[i],grid[e],s,0,0,0,fresh)for s in altseeds]
        v,m=robust(a[0]);f=evalrule(b[0],v)
        refit.append(dict(i=i,e=e,fit=m,replay=f,work=min(a[1],b[1]),ok=int(min(m,f)>=0 and min(a[1],b[1])>=.98)))
        for tag,w in [('frozen',old.get((i,e))),('swap',old.get((e,i))),('short',[1,1,1,1,1,0,.5])]:
            if w is None:continue
            for seed,(M,W)in zip(altseeds,(a,b)):
                base,x,y=score(M,w)
                out.append(dict(i=i,e=e,rule=tag,seed=seed,work=W,floor=base,I=x,E=y,ok=int(W>=.98 and x>=.02 and y<=.005 and base>=.10)))
    save('uniform.tsv',out);save('uniform_fit.tsv',refit)
if __name__=='__main__':
    p.work=Path(sys.argv[1]);p.trials=int(sys.argv[2]);compute();check()
