"""One vote per aligned read ID per window, restricted to fully bracketed local paths.
Exploratory count of distinct coordinate patterns is a sensitivity, not deduplication.
"""
import sys,csv,hashlib,gzip
from pathlib import Path
from collections import defaultdict,Counter
from links import save
from bedwindows import spec,files
from resolution import edges
def models(g):
 if g=='Atp2b2':
    return {'both':['enter','inner','leave'],'only172':['enter','short_exit'],'only127':['short_entry','leave'],'skip':['skip']}
 z={'incl':['enter','leave'],'skip':['skip']}
 if g=='Atp6v0a1':z['alt']=['alt_enter','alt_leave']
 return z
def one(d,f,g):
 p=d/(f+'_'+g+'.bed.gz')
 audit=p.with_suffix('.audit').read_text().strip().split()
 data=gzip.open(p,'rb').read()
 assert audit[:2]==[f,g] and hashlib.sha256(data).hexdigest()==audit[-1]
 paths={k:tuple(sorted(v[i]for i in rr))for k,rr in models(g).items() for v in [edges[g]]}
 lo,hi=map(int,edges[g]['skip'].split(':'))
 seen=set();arr=[]
 for line in data.decode().splitlines():
    a=line.split()
    assert len(a)==12 and a[0]=='chr'+str(spec[g][0]) and a[5]==spec[g][3]
    starts=list(map(int,a[11].strip(',').split(',')))
    sizes=list(map(int,a[10].strip(',').split(',')))
    assert len(starts)==int(a[9])==len(sizes)
    blocks=[(int(a[1])+i+1,int(a[1])+i+h)for i,h in zip(starts,sizes)]
    assert blocks[-1][1]==int(a[2])
    if a[3]in seen:raise ValueError('duplicate alignment ID, stop')
    seen.add(a[3])
    joins=[str(u)+':'+str(v)for (_,u),(v,_) in zip(blocks,blocks[1:])]
    hits=tuple(k for k,t in edges[g].items()if t in joins)
    hasleft=any(i<=lo<=j for i,j in blocks)
    hasright=any(i<=hi<=j for i,j in blocks)
    if not hits and not (hasleft and hasright):continue
    within=tuple(sorted(k for k in joins if int(k.split(':')[0])>=lo and int(k.split(':')[1])<=hi))
    group=next((k for k,q in paths.items() if q==within),'other')
    span=hasleft and hasright
    strict=any(i<=lo-9<=lo<=j for i,j in blocks) and any(i<=hi<=hi+9<=j for i,j in blocks)
    assert span or group=='other'
    arr.append((group,span,strict,hits,tuple(blocks),within))
 assert len(seen)==int(audit[-2])
 return audit,arr
def main(d,o,genes):
 checks=[];outputs=[];missing=[];dist=[]
 for g in genes:
    for f in files:
        audit,arr=one(d,f,g)
        checks.append(audit)
        for tag in edges[g]:
            a=[r for r in arr if tag in r[3]]
            missing.append([g,f,tag,len(a),sum(r[1] for r in a),sum(r[2] for r in a)])
        for strict in ['anchors','ten','patterns']:
            x=[r for r in arr if r[1 if strict=='anchors' else 2]]
            if strict=='patterns':x=list(set(x))
            c=Counter(r[0]for r in x)
            num=c['incl']+c['both']+c['only172']
            den=len(x)-c['other']
            outputs.append([g,f,strict,len(x),den,c['other'],c['skip'],num,c['both'],c['only172'],c['only127'],c['alt'],num/den if den else 'NA'])
            if strict=='anchors':
                for l,n in Counter(('|'.join(r[5]) or 'retained')for r in x if r[0]=='other').most_common(10):
                    dist.append([g,f,l,n])
 save(o/'bed_audit.tsv','label gene file_bytes low high range_sha256 local_reversals largest_backstep rows records_sha256',checks)
 save(o/'phase.tsv','gene label filter rows named other skip incl both only172 only127 alt share',outputs)
 save(o/'partial.tsv','gene label edge seen anchored ten',missing)
 save(o/'unnamed.tsv','gene label chain top_count',dist)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3:]or list(spec))
