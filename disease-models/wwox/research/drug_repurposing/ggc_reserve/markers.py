"""Generate read anchors before inspecting candidate reads."""
from annotation import *
seq={h.split()[0]:s for h,s in fasta(open(base/'targets.fa'))}
models=list(csv.DictReader(open('models.tsv'),delimiter='\t'))
lab={r['label']:r for r in models}
genes=Path('panel.txt').read_text().split()
controls=set(Path('panel.txt').read_text().splitlines()[1].split())
markers=[]
def marker(id,row,at,kind):
    s=seq[row['transcript']]
    if min(at,len(s)-at)<18:return
    g=row['gene']
    for w in [10,14,18]:
        x=s[at-w:at+w]
        same=[r for r in models if r['gene']==g and x in seq[r['transcript']]]
        labels=[r['label'] for r in same]
        long=[r['label'] for r in same if r['exact']=='1']
        markers.append([id,g,row['label'],kind,row['transcript'],at,len(s),w,x,','.join(labels),len(long),len(same)])
for g in genes:
    opts=[r for r in models if r['gene']==g and r['type']=='protein_coding']
    if not opts:continue
    r=sorted(opts,key=lambda r:(-int(r['aa']),r['label']))[0]
    if g=='GSS':r=lab['GSS-205']
    if g=='GPX1':r=lab['GPX1-202']
    e=list(map(int,r['exon_lengths'].split(',')))
    kind='control' if g in controls else 'pathway'
    for j in range(1,len(e)):
        marker(g+'.j'+str(j),r,sum(e[:j]),kind)
    for percentile in (10,30,50,70,90):
        marker(g+'.x'+str(percentile),r,int(int(r['nt'])*percentile/100),kind+'.body')
for label in ['GSS-217','GSS-228','GSS-203','GPX1-204']:
    r=lab[label]
    e=list(map(int,r['exon_lengths'].split(',')))
    for j in range(1,len(e)):
        marker(label+'.j'+str(j),r,sum(e[:j]),'alternative')
# GSS-205 shares the canonical initiation codon in exon two with 217 and 228.
r=lab['GSS-205']
assert seq[r['transcript']][166:169]=='ATG'
for i in [1,8,24,42,45,65,215,340,434,455,470]:
    marker('GSS.aa'+str(i),r,166+(i-1)*3,'coding')
table('anchors.tsv','id gene model class transcript split_at nt width motif same_gene exact_models models',markers)
