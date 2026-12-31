"""Additional Monte Carlo precision audit. Run in empty scratch with the same S15 input.
No new independent biology. Does not replace the primary 32768-history screen.
"""
from pathlib import Path
import sys,subprocess
import numpy as np
from tools_vt import tsv
from observed import extract,cols
def generate(path):
    code=Path(__file__).resolve().parent
    original=(code/'joint_time.cpp').read_text()
    assert original.count('72401000ULL')==1
    revised=original.replace('72401000ULL','3953901000ULL')
    sp=['g++','-O3','-Wall','-Wextra','-std=c++17','-I',str(code),'-x','c++','-','-o','precision']
    subprocess.run(sp,input=revised,text=True,check=True)
    data=list(extract(path))
    for j,key in enumerate(cols):
        final=Path(f'{key}_precision.tsv')
        if final.exists():continue
        txt=''.join(f'{key} {int(mode=="ON")} {int(v)}\n'for label,mode,period,_,_,a,_u,_v in data if label==key and period=='pre' for v in a)
        tmp=final.with_suffix('.partial')
        with tmp.open('w')as f:
            subprocess.run(['./precision',str(j),'8192'],input=txt,text=True,stdout=f,check=True)
        assert len(tmp.read_text().splitlines())==15361
        tmp.replace(final);print(key,'8192',flush=True)
def scan(primary):
    d={}
    for tag in cols:
        for r in tsv(f'{tag}_precision.tsv'):
            ident=(tag,*(float(r[k])for k in 'pool requests_s gap policy clock change stage'.split()))
            assert ident not in d and r['n']=='8192'
            d[ident]=[float(r[k])for k in ('gain','SE','baseline','fusions')]
    assert len(d)==4*15360
    base=list(tsv(primary))
    for a in range(1,5):
        ix=[r for r in base if int(r['action'])==a]
        assert len(ix)==480
        n=hits=sign=aligned=guard=both=nominal=0;worst=1.
        for r in ix:
            sub=tuple(float(r[k])for k in 'pool rate gap policy'.split());clock=int(r['clock'])
            y=np.array([[[d[tag,*sub,clock+k,a,h] for h in range(4)]for tag in cols]for k in (0,1)])
            ok=y[...,2].min()>=.1 and y[...,3].min()>=.98
            guard+=int(ok);aligned+=int(bool(int(r['eligible']))==ok)
            low=(y[1,:,2,0]-3*y[1,:,2,1]).min()
            high=(y[0,:,:3,0]+3*y[0,:,:3,1]).max()
            both+=int(ok and low>=.02 and high<=.005)
            if int(r['eligible']):
                n+=1;hits+=int(low>=.02)
                sign+=int(low>=.02 and high<=.005)
                nominal+=int(y[1,:,2,0].min()>=.02 and y[0,:,:3,0].max()<=.005)
                if low>=.02:worst=min(worst,high)
        assert n==347
        print('action, ref, gain, refPass, nominalPass, minHigh, reeligible, agree, newPass',a,n,hits,sign,nominal,worst,guard,aligned,both)
if __name__=='__main__':
    generate(Path(sys.argv[1]));scan(Path(sys.argv[2]))
