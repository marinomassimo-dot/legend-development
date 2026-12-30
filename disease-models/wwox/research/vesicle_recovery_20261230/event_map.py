"""Reciprocal single-block coordinate mapping. Chain files for reproducibility are obtained separately."""
from collections import defaultdict,Counter
from pathlib import Path
import sys,gzip,bisect,csv,re,subprocess
from compare_guides import writer

def lift(d,points,name):
    ix=defaultdict(list)
    result=defaultdict(set)
    for chrom,a,b in points:ix[chrom].append((a,b))
    for L in ix.values():L.sort()
    with gzip.open(d/(name+'.over.chain.gz'),'rt') as f:
        rows=None
        for line in f:
            if line.startswith('chain'):
                h=line.split()
                assert h[4]=='+'
                ct,h0,h1,cq,qn,s,q=h[2],int(h[5]),int(h[6]),h[7],int(h[8]),h[9],int(h[10])
                rows=ix.get(ct,[])
                i=bisect.bisect_left(rows,(h0,))
                active=i<len(rows) and rows[i][0]<h1
                continue
            if not active or not line.strip():continue
            u=list(map(int,line.split()))
            while i<len(rows) and rows[i][0]<h0+u[0]:
                a,b=rows[i]
                if a>=h0 and b<=h0+u[0]:
                    x,y=q+a-h0,q+b-h0
                    result[ct,a,b].add((cq,x,y) if s=='+' else (cq,qn-y,qn-x))
                i+=1
            if len(u)==3:
                h0+=u[0]+u[1]
                q+=u[0]+u[2]
                active=i<len(rows) and rows[i][0]<h1
    return {k:next(iter(v)) for k,v in result.items() if len(v)==1}

def get_external(d):
    words=subprocess.check_output(['pdftotext','-layout',d/'4387716-s2.pdf','-']).decode()
    events={}
    for l in words.replace('\xad','').replace('\u2010','').splitlines():
        p=l.split()
        if len(p)<7 or p[4]!='AltEx' or int(p[3]) not in range(3,22,3):continue
        ch,a,b=re.split('[:-]',p[2])
        assert int(b)-int(a)+1==int(p[3]) and float(p[6])<0
        events[ch,int(a)-1,int(b)]=(p[0],p[1])
    assert len(events)==52
    return events

if __name__=='__main__':
    d=Path(sys.argv[1])
    key={}
    for row in (d/'ves/short.tsv').read_text().splitlines():
        t=row.split()[0]
        g,c,l,a,b,r,s,side=t.split(':')
        if side=='in' and s!='N':
            k=('chr'+c,int(a)-1,int(b))
            key.setdefault(k,[]).append(t[:-3])
    ex=get_external(d)
    m9=lift(d,ex,'mm9ToMm10')
    m10={v:ex[k] for k,v in m9.items()}
    print('mm9 candidate coverage',len(m9),flush=True)
    links=lift(d,key,'hg38ToMm10')
    print('forward',len(links),flush=True)
    back=lift(d,set(links.values()),'mm10ToHg38')
    w=writer('homology','event chrom start1 end1 reciprocal s2_from_mm9 s2_if_mm10')
    for k in sorted(key):
        v=links.get(k)
        rc=int(v is not None and back.get(v)==k)
        for t in key[k]:
            g=t.split(':')[0].upper()
            match=lambda lookup:lookup[v][1] if rc and v in lookup and g==lookup[v][0].upper() else '-'
            w([t,*((v[0][3:],v[1]+1,v[2]) if v else ('NA',0,0)),rc,match(m10),match(ex)])
    print('reciprocal',sum(back.get(v)==k for k,v in links.items()),flush=True)
