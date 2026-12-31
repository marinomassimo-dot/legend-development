"""Stream isolated exact sites, both strands, through the actual end-specific reader."""
import subprocess,sys,hashlib
from collections import defaultdict, Counter
from pathlib import Path
from bulk import save
from mates import old

def reverse(s):
    return s.translate(str.maketrans('ACGT','TGCA'))[::-1]

def run(folder,out):
    panel=folder/'combined.tsv'
    assert hashlib.sha256(panel.read_bytes()).hexdigest()==(old/'second.sha256').read_text().split()[0]
    sites=defaultdict(list)
    words=defaultdict(set)
    for row in panel.read_text().splitlines():
        label,word=row.split()
        assert len(word)==31 and set(word)<=set('ACGT')
        sites[label].append(word)
        words[min(word,reverse(word))].add((label,word))
    usable={k:[w for w in tags if len(words[min(w,reverse(w))])==1]for k,tags in sites.items()}
    active=[l for l in sites if usable[l]]
    def audit(packets):
        with subprocess.Popen([str(folder/'scan'),'scan',str(panel),'/dev/stdin'],
                              stdin=subprocess.PIPE,stdout=subprocess.PIPE)as p:
            for batch in packets:p.stdin.write(batch)
            p.stdin.close()
            lines=p.stdout.read().decode().splitlines()
            assert p.wait()==0
        totals=tuple(map(int,lines[0].split()[1:]))
        m={k:(int(x),int(q),None if a=='NA' else int(a))for k,x,q,a in (l.split()for l in lines[1:])}
        assert len(m)==len(lines)-1
        return totals,m
    fill='N'*70
    q='5'*101 # Q20
    # Every isolated word has one opportunity, at the same quality on both strands.
    # A companion record puts Q19 at the last base.
    def stream():
        for label in sites:
            for w in sites[label]:
                for tag in [w,reverse(w)]:
                    buf=[]
                    for start in range(71):
                        read=fill[:start]+tag+fill[start:]
                        qlo=q[:start+30]+'4'+q[start+31:]
                        buf.append('@p\n'+read+'\n+\n'+q+'\n@b\n'+read+'\n+\n'+qlo+'\n')
                    yield ''.join(buf).encode()
    total,m=audit(stream())
    assert total==(sum(map(len,sites.values()))*284,sum(map(len,sites.values()))*284*101,0)
    by=defaultdict(Counter)
    for k in sites:
        group=by[k.split(':')[0]]
        n=len(usable[k])*284
        a,b,c=m[k]
        group.update(sites=1,words=len(sites[k]),unique=len(usable[k]),expect=n,detected=a,high=b,forward=c,
                     mismatches=int((n,n//2,n//2)!=(a,b,c)))
    cols='sites words unique expect detected high forward mismatches'
    save(out/'allstarts.tsv','gene '+cols,[[g,*[s[k]for k in cols.split()]]for g,s in sorted(by.items())])
    print(total,sum(by.values(),Counter()))
    a=active[0]
    same=next(x for x in active[1:]if x.split(':')[0]==a.split(':')[0])
    other=next(x for x in active if x.split(':')[0]!=a.split(':')[0])
    rows=[]
    for rule,b in [('same_site',a),('same_gene',same),('other_gene',other)]:
        read=usable[a][0]+'N'*39+usable[b][0]
        (n,bases,mixed),mi=audit([('@m\n'+read+'\n+\n'+q+'\n').encode()])
        gene=sum(v[0]for k,v in mi.items()if ':'not in k)
        hits=sum(v[0]for k,v in mi.items()if ':'in k)
        rows.append([rule,a,b,n,mixed,gene,hits])
    save(out/'two_hits.tsv','rule first second reads mixed gene_hits site_hits',rows)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
