"""Generate within-exon tags, conservative coding boundaries. Use the competitor FASTA as a mask."""
from targets import Path,sys,readgtf,collections
from hnoca import targets
import gzip,shutil,itertools
panel=set(targets)|set('SYT1 SYN1 SNAP25 CA7 ATP1A2 SLC12A5 SLC12A2 CKB CKMT1A CKMT1B GAD2 SLC16A1 SLC2A3 KCNQ5 HCN1'.split())
def seqs(f):
    for head,rows in itertools.groupby(f,lambda l:l[0]=='>'):
        if head:k=next(rows).split()[0][1:].split('.')[0]
        else:yield k,''.join(t.strip() for t in rows).upper()
def main(d,ref):
    tx,cds=readgtf(d)
    need={k[1] for k in tx if k[0] in panel and k[-1]=='protein_coding'}
    with ref.open() as f:seq={k:s for k,s in seqs(f) if k in need}
    st=collections.defaultdict(set)
    for k,ranges in tx.items():
        g,h,c,strand,bio=k
        if g not in panel or bio!='protein_coding' or not cds[k] or h not in seq:continue
        s=seq[h]
        if len(s)!=sum(b-a+1 for a,b in ranges):continue
        lo,hi=min(a for a,b in cds[k]),max(b for a,b in cds[k])
        off=0
        for a,b in sorted(ranges,reverse=strand=='-'):
            cuts=[('leader' if strand=='+' else 'tail',a,min(b,lo-1)),
                  ('tail' if strand=='+' else 'leader',max(a,hi+1),b)]
            cuts.extend(('body',max(a,x),min(b,y)) for x,y in cds[k] if x<=b and y>=a)
            for tag,start,end in cuts:
                if end-start+1<31:continue
                i=off+(start-a if strand=='+' else b-end)
                for j in range(i,i+end-start+1-30):
                    word=s[j:j+31]
                    if set(word)==set('ACGT'):st[g+':'+tag].add(word)
            off+=b-a+1
    with (d/'regions.tsv').open('w') as f:
        for tag in sorted(st):
            for word in sorted(st[tag]):print(tag,word,sep='\t',file=f)
    print(len(st),sum(len(s) for s in st.values()))
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
