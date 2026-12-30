"""Fetch only additional indexed public features. Reuse earlier public cache as read-only."""
from tools_vt import *
from features import glist
import json,time
from fetch import get
def main(ref,local):
    local.mkdir(exist_ok=True)
    data=json.loads((ref/'index.json').read_text())
    for g in glist:
        if g not in data:print('Not indexed',g,flush=True);continue
        if (ref/(g+'.bin')).is_file():continue
        for i in range(3):
            try:get(local,g+'.bin','exprMatrix.bin',data[g]);break
            except (OSError,ValueError) as err:
                print(g,str(err),flush=True)
                if i<2:time.sleep(3)
        print(g,data[g][1],flush=True)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
