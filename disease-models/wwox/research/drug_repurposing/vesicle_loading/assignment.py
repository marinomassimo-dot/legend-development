"""Coordinates alone bound isoform discriminability. No real read count inferred."""
from common import *
from collections import defaultdict
import sys,gzip,re
p=Path(sys.argv[1])/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz'
exon=defaultdict(lambda:defaultdict(list))
with gzip.open(p,'rt') as f:
 for s in f:
    if '\texon\t' not in s:continue
    a=re.search(r'gene_name "(Atp6v0b|Dmxl1|Dmxl2|Rogdi|Wdr7|Vma21|Slc32a1|Gad2)"',s)
    if a is None:continue
    fields=s.split('\t')
    attr=dict(re.findall(r'(\w+) "([^"]+)"',fields[-1]))
    exon[a.group(1)][attr['transcript_id']+'.'+attr['transcript_version']].append((int(fields[3]),int(fields[4])))
control={r['transcript']:int(r['cds_nt']) for r in csv.DictReader(open('assembly_annotation.tsv'),delimiter='\t')}
rows=[]
for gene,records in sorted(exon.items()):
    coords={t:np.concatenate([np.arange(lo,hi+1,dtype=np.int32) for lo,hi in sorted(v)]) for t,v in records.items()}
    for read,fragment in ((50,50),(75,75),(100,100),(150,150),(75,250),(100,300),(150,400)):
        # Reverse-strand paths are treated in increasing coordinate order.
        # This does not affect a symmetric pair or the set of starts for one read.
        patterns=defaultdict(set);windows={}
        for t,x in coords.items():
            n=len(x)-fragment+1
            if n<=0:continue
            for i in range(n):
                y=x[i:i+read].tobytes()
                if fragment>read:y+=x[i+fragment-read:i+fragment].tobytes()
                patterns[y].add(t)
            windows[t]=n
        for t,n in windows.items():
            if t not in control:continue
            candidates=[v for v in patterns.values() if t in v]
            assert len(candidates)==n
            one=sum(len(v)==1 for v in candidates)
            safe=sum(all(k in control for k in v) for v in candidates)
            rows.append([gene,t,control[t],len(coords[t]),len(records),read,fragment,n,one,safe,one/n,safe/n])
save('ambiguity.tsv','gene transcript cds length forms read span windows unique coding_only unique_fraction coding_only_fraction',rows)
switch=defaultdict(dict)
for r in csv.DictReader(open('b_forms.tsv'),delimiter='\t'):
    x=switch[r['region']]
    if r['type']!='all':x[r['transcript']]=(np.array([float(r['ctrl']),float(r['loss'])]),int(r['selected']))
rows=[]
for k,v in switch.items():
    coded=sum(q for q,r in v.values() if r)
    other=sum(q for q,r in v.values() if not r)
    for mode,y in [('all',other),('incomplete323',v['ENSMUST00000149868.7'][0])]:
        ratio=lambda q:q[1]/q[0]
        rows.append([k,mode,*coded,*y,ratio(coded),ratio(coded+y),coded[1]/(coded[0]+y[0]),(coded[1]+y[1])/coded[0]])
save('transfer.tsv','region group ctl ko alt_ctl alt_ko ratio common_transfer extreme_low extreme_high',rows)
