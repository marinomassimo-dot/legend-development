import json,sys
t=json.load(open(sys.argv[1]))
cs,ce=t['Translation']['start'],t['Translation']['end']
ex=sorted(t['Exon'],key=lambda e:e['start'])
pos=0  # cds nt consumed
for i,e in enumerate(ex,1):
    s=max(e['start'],cs); en=min(e['end'],ce)
    if s>en: print(i,'UTR only',e['id']);continue
    n=en-s+1
    a=pos+1; b=pos+n  # CDS nt range
    print(f"exon {i} {e['id']} genomic {e['start']}-{e['end']} cds_nt {a}-{b} first codon {(a-1)//3+1} (frame offset {(a-1)%3}) last codon {(b-1)//3+1} (ends offset {b%3})")
    pos+=n
print('CDS nt',pos,'codons',pos/3)
