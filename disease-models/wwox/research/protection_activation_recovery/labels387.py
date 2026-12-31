"""Public NeMO cell annotations. Reuse CRC and range checks. No raw records exported.
CACHE [specific zero-based indices]. Replay seven sources of N11, P56 M2 excluded.
"""
from ages386 import *
import allinfo as data
data.want={('ENSMUSG000000'+k+'.').encode()for k in ('34799','26797','28456')}
assert all(len(k)==19 for k in data.want)
if __name__=='__main__':
    d=Path(sys.argv[1]);d.mkdir(exist_ok=True)
    for i in list(map(int,sys.argv[2:])) or range(7):data.fetch(d,bw.files[i])
