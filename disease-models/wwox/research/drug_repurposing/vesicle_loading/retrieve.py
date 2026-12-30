"""Add public UCSC ranges to a cache prepared with inhibition_return/get_mosaic.py."""
import sys,json,time
from pathlib import Path
from panels import genes
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'axonal_reserve_20261225'))
from fetch import get
p=Path(sys.argv[1])
idx=json.loads((p/'index.json').read_text())
for g in genes:
 if g not in idx:print('absent',g,file=sys.stderr);continue
 for i in range(3):
  try:
   get(p,g+'.bin','exprMatrix.bin',idx[g]);break
  except (OSError,ValueError) as err:
   print(g,str(err),file=sys.stderr,flush=True)
   if i<2:time.sleep(3)
