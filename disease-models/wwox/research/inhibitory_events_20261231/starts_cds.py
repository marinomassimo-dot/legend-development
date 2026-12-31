"""Use annotated CDS support and actual initiation region, not all 'coding' starts interchangeably."""
from pathlib import Path
import re,gzip,sys
from choices import rows
from ordinals import save
from collections import Counter
m={};cds=Counter();codon={}
with gzip.open(Path(sys.argv[1])/'Homo_sapiens.GRCh38.113.gtf.gz','rt')as f:
    for l in f:
        if not l.startswith('9\t') or 'gene_name "GABBR2"' not in l:continue
        u=l.split('\t')
        if u[2]=='gene':continue
        a=dict(re.findall(r'(\w+) "([^"]+)"',u[8]));t=a['transcript_id']
        if u[2]=='transcript' and a['transcript_biotype']=='protein_coding':
            m[t]=[int(u[4]),int('MANE_Select' in l),int('cds_start_NF'in l),int('cds_end_NF'in l)]
        if u[2]=='CDS':cds[t]+=int(u[4])-int(u[3])+1
        if u[2]=='start_codon':codon[t]=int(u[4])
r=list(rows('offsets.tsv'));oo=[]
for t,(s,main,a,b) in sorted(m.items()):
    for w in [100,250,500]:
        x=[v for v in r if int(v['coding_TSS'])==s and abs(int(v['relative_offset']))<=w]
        counts=[sum(int(v[k])for v in x)for k in ['control','KD']]
        up=[sum(int(v[k])for v in x if int(v['pos1'])>=codon.get(t,10**9)) if t in codon else 'NA' for k in ['control','KD']]
        oo.append([t,s,main,cds[t],a,b,codon.get(t,'NA'),w,*counts,*up,len(x)])
save('starts_cds.tsv','transcript start1 MANE cds_bases incomplete5 incomplete3 AUG1 radius ctrl KD ctrl_at_or_before_AUG KD_at_or_before_AUG distinct_sites',oo)
