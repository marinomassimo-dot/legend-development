"""Cycle 99. Cross-check Iqsec2 encoded ends and X chromosome controls.
From this folder run python3 -B iqend.py CACHE OUTPUT. No additional downloads.
"""
from pathlib import Path
from collections import defaultdict
from statistics import median,mean
import re,csv,gzip,sys,itertools,hashlib
from preservation import REGIONS
cache,out=map(Path,sys.argv[1:3])
out.mkdir(exist_ok=True,parents=True)
here=Path(__file__).parent
def table(f):
    with (here/f).open() as s:return list(csv.DictReader(s,delimiter='\t'))
def save(f,header,rows):
    with (out/('iqend_'+f+'.tsv')).open('w') as stream:
        writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow(header.split())
        for row in rows:writer.writerow(['NA' if x is None else round(x,7) if isinstance(x,float) else x for x in row])
chrom=defaultdict(set)
features=defaultdict(list)
types={}
with gzip.open(cache/'gtf.gz','rt') as stream:
    for l in stream:
        if l.startswith('#'):continue
        row=l.split('\t')
        if row[2] not in ('gene','exon','CDS','stop_codon'):continue
        g=re.search(r'gene_name "([^"]+)"',row[8])
        if not g:continue
        gene=g[1]
        if row[2]=='gene':chrom[gene].add(row[0])
        if gene not in ('Iqsec2','Atp2b3') or row[2]=='gene':continue
        assert row[6]=='+'
        t=re.search(r'transcript_id "(\w+)"',l)[1]
        features[t,row[2]].append((int(row[3]),int(row[4])))
        types[t]=gene
seq=defaultdict(str)
with gzip.open(cache/'Mus_musculus.GRCm38.cdna.all.fa.gz','rt') as f:
    for l in f:
        if l.startswith('>'):t=l[1:].split('.')[0]
        elif t in types:seq[t]+=l.strip()
codons=dict(zip(map(''.join,itertools.product('TCAG',repeat=3)),'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'))
def aa(nt):return ''.join(codons[nt[i:i+3]] for i in range(0,len(nt),3))
paths={x['gene']:x for x in table('ig1_paths.tsv') if x['gene'] in ('Iqsec2','Atp2b3')}
labels={t:k for x in paths.values() for k in ('in_ids','skip_ids') for t in x[k].split(',')}
products=[]
for t,s in sorted(seq.items()):
    xs=features[t,'exon']
    positions=[i for a,b in xs for i in range(a,b+1)]
    assert len(positions)==len(s)
    dna=dict(zip(positions,s))
    def assembled(kind):return ''.join(dna[i] for a,b in features[t,kind] for i in range(a,b+1))
    cds=assembled('CDS')
    if not cds:continue
    peptide=aa(cds)
    assert '*' not in peptide
    stop=assembled('stop_codon')
    terminal=bool(stop) and features[t,'stop_codon'][-1][-1]>=xs[-1][0]
    unique=sum(not any(s[i:i+75] in seq[y] for y in seq if types[y]==types[t] and y!=t) for i in range(len(s)-74))
    products.append([types[t],t,labels.get(t,'other'),len(s),len(peptide),peptide[-8:],stop,terminal,unique])
save('products','gene transcript arm length_nt aa C_terminal_8 stop stop_in_last unique_75',products)
raw=[];contrasts=[]
for accession in ('GSE158681','GSE158682'):
    vals=defaultdict(dict)
    with gzip.open(next(cache.glob(accession+'*TPM*gz')),'rt') as f:
        it=csv.reader(f,delimiter='\t')
        ids=next(it)[3:]
        for r in it:
            t=r[0].split('.')[0]
            if t not in seq or types[t]!='Iqsec2':continue
            for i,num in zip(ids,r[3:]):vals[i][t]=float(num)
    for model,co,ko in REGIONS[accession]:
        keys=[i for i in ids if i.startswith((co,ko))]
        loss={i for i in keys if i.startswith(ko)}
        by=defaultdict(dict)
        for i in keys:
            v=vals[i]
            inc=sum(y for t,y in v.items() if labels.get(t)=='in_ids')
            skip=sum(y for t,y in v.items() if labels.get(t)=='skip_ids')
            # Matched-start pair differing at just the 50-nt cassette
            u,w='ENSMUST00000112605','ENSMUST00000112604'
            assert seq[u][:len(seq[w])]!=seq[w] and len(seq[u])-len(seq[w])==50
            p=sum(b-a+1 for a,b in features[u,'exon'][:-2])
            assert seq[u][:p]+seq[u][p+50:]==seq[w]
            pair=v[u]+v[w]
            pack=dict(inc=inc,skip=skip,total=sum(v.values()),share=inc/(inc+skip),long_pair=v[u],short_pair=v[w],pair_share=v[u]/pair if pair else None)
            for k,y in pack.items():by[k][i]=y
            raw.append([model,i,*pack.values()])
        for name,val in by.items():
            if None in val.values():continue
            def means(s,omit=''):
                return [mean(val[j] for j in keys if j!=omit and ((j in s)==state)) for state in [False,True]]
            def dif(s,omit=''):
                a,b=means(s,omit)
                return b-a
            d=dif(loss)
            lo=[dif(loss,i) for i in keys]
            perm=[dif(x) for x in itertools.combinations(keys,len(loss))]
            contrasts.append([model,name,*means(loss),d,min(lo),max(lo),sum(abs(y)>=abs(d)-1e-10 for y in perm),len(perm)])
save('samples','model library inc skip total share long_pair short_pair pair_share',raw)
save('changes','model quantity ctrl loss diff omit_min omit_max tail total',contrasts)
bg=table('pump_background.tsv')
panel=[]
for r in bg:
    g=r['gene']
    if chrom[g]=={'X'}:group='X'
    elif len(chrom[g])==1 and next(iter(chrom[g])).isdigit():group='autosomes'
    else:continue
    panel.append([r['event'],g,group,float(r['dev']),float(r['min_pair_tpm']),float(r['ctx']),float(r['hip'])])
save('events','event gene chromosome dev min_tpm ctx hip',panel)
res=[]
for group in ('X','autosomes'):
 for floor in (1,10):
    by=defaultdict(list)
    for row in panel:
        if row[2]!=group or row[1] in ('Iqsec2','Atp2b3') or row[4]<floor:continue
        by[row[1]].append(row)
    if not by:continue
    ds=[(median(t[-2] for t in rr),median(t[-1] for t in rr)) for rr in by.values()]
    res.append([group,floor,len(ds),median(x for x,y in ds),median(y for x,y in ds),sum(max(x,y)<0 for x,y in ds),sum(max(x,y)<=-.20 for x,y in ds)])
save('chromosomes','group min_tpm genes ctx_median hip_median both_negative both_minus20',res)
