#!/usr/bin/env python3
"""ADV-628 equivalence rule (fixed before the first verdict).
For each file F changed by branch B against merge base MB, versus main M:
  IDENTICAL   : blob(B,F) == blob(M,F)
  COVERED     : F exists on M and every non-blank ADDED line of the branch diff (MB->B) occurs in M:F (set containment, whitespace-normalised)
  ABSENT      : F not on M (and no file on M with identical blob) -> candidate UNIQUE (or deleted/moved: check)
  PARTIAL     : F on M, some added lines missing from M:F; missing count reported; classified by hand
  RENAMED     : F absent on M, identical blob at another path on M
Deleted-by-branch files: DELETED_ON_M if absent on M too, else KEEP_CONFLICT.
"""
import subprocess,sys,re,collections
def sh(*a):
    r=subprocess.run(a,capture_output=True,text=True,errors='replace'); return r.stdout
def norm(l): return re.sub(r'\s+',' ',l).strip()
B,MB,M=sys.argv[1:4]
blobs_on_M=None
rows=[]
for line in sh('git','diff','--name-status','--no-renames',MB,B).splitlines():
    st,f=line.split('\t',1)
    bb=sh('git','rev-parse',f'{B}:{f}').strip() if st!='D' else ''
    mb=sh('git','rev-parse','-q','--verify',f'{M}:{f}').strip()
    if st=='D':
        rows.append((f,st,'DELETED_ON_M' if not mb else 'KEEP_CONFLICT',0,0)); continue
    if mb and mb==bb: rows.append((f,st,'IDENTICAL',0,0)); continue
    diff=sh('git','diff','-U0','--no-renames',MB,B,'--',f)
    added=[norm(l[1:]) for l in diff.splitlines() if l.startswith('+') and not l.startswith('+++')]
    added=[a for a in added if a]
    if not mb:
        if blobs_on_M is None:
            blobs_on_M={}
            for l in sh('git','ls-tree','-r',M).splitlines():
                m=re.match(r'\d+ blob (\w+)\t(.*)',l); blobs_on_M.setdefault(m.group(1),m.group(2))
        if bb in blobs_on_M: rows.append((f,st,'RENAMED:'+blobs_on_M[bb],0,len(added)))
        else: rows.append((f,st,'ABSENT',len(added),len(added)))
        continue
    mset=set(norm(l) for l in sh('git','show',f'{M}:{f}').splitlines())
    miss=[a for a in added if a not in mset]
    rows.append((f,st,'COVERED' if not miss else 'PARTIAL',len(miss),len(added)))
for r in rows: print('\t'.join(map(str,r)))
