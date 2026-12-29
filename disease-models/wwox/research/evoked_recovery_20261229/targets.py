"""Generate exact 31-base junction signatures. Exclude ambiguous sites and nearby second junctions."""
import collections, gzip, re, sys, itertools
from pathlib import Path
genes=set("""SLC4A8 SLC4A10 SLC4A4 SLC4A3 SLC4A7 SLC9A1 CA7 CA14 ADORA1 ADORA2A ADK ADA NT5E
SLC29A1 SLC29A2 SLC16A7 SLC16A1 SLC16A3 SLC6A8 SLC2A3 MPC1 MPC2 CKB CKMT1A CKMT1B GAMT LDHA LDHB
KCNQ2 KCNQ3 KCNQ5 HCN1 HCN2 HCN4 KCNJ3 KCNJ6 ABCC8 KCNJ11 SLC12A5 SLC12A2 ATP1A3 ATP1A2 KCNJ10
WWOX GAD1 GAD2 SLC32A1 SLC17A7 CAMK2A NEUROD6 SATB2 SLC17A6 SLC1A2 SLC1A3 GJA1 GFAP TUBB3
SNAP25 SYT1 SYN1 STXBP1 SYP VAMP2 RAB3A CACNA1A CACNA1B PVALB SST LAMP5 LHX6 GABRA5 GABRD GRIA4 NPTX2
SOX2 PAX6 SOX11 DCX RBFOX3 MAP2 AQP4 ALDH1L1 SV2A SARM1 NAMPT NMNAT2 ADORA2B ADO ATP5F1A NDUFS1
SDHA MDH2 ACTB TBP HPRT1 RPLP0 GUSB PPIA RPL13A UBC GAPDH B2M YWHAZ HMBS""".split())
def readgtf(root):
    tx=collections.defaultdict(list)
    cds=collections.defaultdict(list)
    with gzip.open(root/'Homo_sapiens.GRCh38.113.gtf.gz','rt') as f:
        for l in f:
            if l.startswith('#'):continue
            s=l.rstrip().split('\t')
            if s[2] not in ('exon','CDS') or s[0] not in chrom:continue
            h=re.search(r'gene_name "([^"]+)"',s[8])
            if not h or h[1] not in genes:continue
            attr=dict(re.findall(r'(\w+) "([^"]+)"',s[8]))
            row=(int(s[3]),int(s[4]))
            key=(h[1],attr['transcript_id'],s[0],s[6],attr['transcript_biotype'])
            (tx if s[2]=='exon' else cds)[key].append(row)
    return tx,cds
chrom=set(map(str,range(1,23)))|{'X','Y'}
def seqs(file):
    with gzip.open(file,'rt') as stream:
        for ishead,grp in itertools.groupby(stream,lambda l:l[0]=='>'):
            if ishead:
                h=next(grp).split()[0][1:].split('.')[0]
            else:yield h,''.join(s.strip() for s in grp).upper()
def main(root,out):
    tx,cds=readgtf(root)
    need={x[1] for x in tx}
    seq={}
    for name in ['cdna.all','ncrna']:
        for h,s in seqs(root/('Homo_sapiens.GRCh38.'+name+'.fa.gz')):
            if h in need:seq[h]=s
    sites=collections.defaultdict(set)
    status=collections.defaultdict(set)
    seen=set()
    for key,exons in tx.items():
        gene,h,c,d,bio=key
        if h not in seq or len(seq[h])!=sum(y-x+1 for x,y in exons):continue
        seen.add(gene)
        exons=sorted(exons,reverse=d=='-')
        idx=0
        for (start,end),(nstart,nend) in zip(exons,exons[1:]):
            idx+=end-start+1
            left,right=(end,nstart) if d=='+' else (nend,start)
            code=int(bio=='protein_coding' and any(a<=left<=b for a,b in cds[key]) and any(a<=right<=b for a,b in cds[key]))
            tag=(gene,c,left,right,d)
            status[tag].add(code)
            for k in range(10,22):
                if end-start+1<k or nend-nstart+1<31-k:continue
                q=seq[h][idx-k:idx+31-k]
                if set(q)<=set('ACGT') and len(set(q))==4:sites[tag].add(q)
    print('absent reference',sorted(genes-seen),'no eligible junction',sorted(seen-{k[0] for k in sites}))
    with (out/'tags.tsv').open('w') as f:
        for tag in sorted(sites):
            g,c,a,b,d=tag
            name=f'{g}:{c}:{a}:{b}:{d}:{max(status[tag])}:{min(status[tag])}'
            for q in sorted(sites[tag]):print(name,q,sep='\t',file=f)
    print('junctions',len(sites))
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
