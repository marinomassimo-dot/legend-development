#!/usr/bin/env python3
import subprocess,difflib,random,json,sys
OLD,NEW='31275960a','f9cae080a'
FILES={'claim':'disease-models/wwox/registries/claim_registry_current.md','paper':'disease-models/wwox/registries/paper_registry_current.md','discovery':'disease-models/wwox/research/discovery_ledger_current.md','queue':'disease-models/wwox/research/full_text_queue_current.md','therapeutic':'disease-models/wwox/research/therapeutic_hypotheses_ledger_current.md'}
def show(r,f): return subprocess.run(['git','show',f'{r}:{f}'],capture_output=True,text=True,errors='replace').stdout.split('\n')
pool={};unpaired={}
for k,f in FILES.items():
    a,b=show(OLD,f),show(NEW,f)
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    P=[];U=0
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='replace':
            if i2-i1==j2-j1:
                for x in range(i2-i1):
                    if len(a[i1+x])>=60: P.append((i1+x+1,j1+x+1))
            else: U+=max(i2-i1,j2-j1)
        elif tag in('delete','insert'): U+=max(i2-i1,j2-j1)
    pool[k]=P;unpaired[k]=U
print({k:(len(v),unpaired[k]) for k,v in pool.items()})
json.dump({k:v for k,v in pool.items()},open(sys.argv[1]+'/pool.json','w'))
