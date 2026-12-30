"""Parse matched Ensembl CDS and exon records, retaining incomplete paths as alternatives."""
from common import *
import re,gzip,sys,json
from collections import defaultdict, Counter
targets='''ATP6V0A1 ATP6V0A2 ATP6V0A4 TCIRG1 ATP6V0B ATP6V0C ATP6V0D1 ATP6V0E1 ATP6V0E ATP6V1A ATP6V1B2 ATP6V1C1 ATP6V1D ATP6V1E1 ATP6V1F ATP6V1G1 ATP6V1G2 ATP6V1H ATP6AP1 ATP6AP2 WDR7 DMXL1 DMXL2 ROGDI VMA21 CCDC115 TMEM199 DNAJC6 GAK HSPA8 HSPH1 HSPA4 HSPA4L DNAJC5 CLTC CLTA CLTB AP2M1 AP2A1 AP2B1 SNAP91 PICALM SH3GL2 DNM1 DNM2 DNM3 SYNJ1 SYNJ2 BIN1 AMPH STX1A STXBP1 SNAP25 SYT1 SYT2 SYT7 SYP SV2A VAMP2 SYN1 SYN2 RAB3A UNC13A CPLX1 NAPB NSF RAB5A RAB11A SLC32A1 CLCN3 CLCN4 SLC9A6 SLC9A9 SLC17A7 SLC17A6 SLC17A5 GAD1 GAD2 SLC6A1 SLC6A11 DLX1 DLX2 LHX6 NKX2-1 CALB1 PVALB VIP SST RBFOX3 TUBB3 MAP2 DCX NEUROD6 SATB2 SLC1A3 SLC1A2 VIM SOX2 SOX10 GFAP AQP4 ALDH1L1 WWOX TBR1 FOXG1 NPTN SLC12A5 SLC12A2 ATP1A3 ATP1A2 ATP1A1 CKB CKMT1 CKMT1A CKMT1B SLC6A8 SLC16A7 MPC1 MPC2 SLC38A1 GLS HK1 PGK1 PKM ALDOA GAPDH PFKP NDUFS1 SDHA ATP5F1A ATP5F1B ATP5A1 ATP5B SLC2A3 ACTB RPLP0 RPL13A TBP HPRT1 POLR2A DLG4 MECP2 RBFOX1 NOVA1 NOVA2 PTBP1 PTBP2 SRRM4 REST TBC1D24 AP2S1 SYNGR1 SLC30A3'''.split()
def parse(gtf,fa):
    tx={}
    for l in gzip.open(gtf,'rt'):
        if 'gene_name "' not in l or 'transcript_id "' not in l:continue
        g=l.split('gene_name "',1)[1].split('"')[0].upper()
        if g not in wanted:continue
        r=l.split('\t');k=r[2]
        if k not in ('transcript','CDS','exon','start_codon','stop_codon'):continue
        a=dict(re.findall('(\\w+) "([^"]+)"',r[-1]))
        t=a['transcript_id']+'.'+a['transcript_version']
        if k=='transcript':
            tx[t]=dict(g=g,gid=a['gene_id'],chrom=r[0],strand=r[6],biotype=a['transcript_biotype'],partial=any(i in l for i in ('cds_start_NF','cds_end_NF')),exon=[],CDS=[],start_codon=[],stop_codon=[])
        else:tx[t][k].append([int(r[3]),int(r[4])])
    seq=defaultdict(list)
    for l in gzip.open(fa,'rt'):
        if l.startswith('>'):t=l[1:].split()[0]
        elif t in tx:seq[t].append(l.strip().upper())
    for t,b in tx.items():
        b['seq']=''.join(seq[t])
        if not b['seq']:continue
        n=0;cds=[];b['exon'].sort(reverse=b['strand']=='-')
        for s,e in b['exon']:
            for u,v in b['CDS']:
                if u>=s and v<=e:
                    a,c=((u-s,v-s+1) if b['strand']=='+' else (e-v,e-u+1))
                    cds.append(b['seq'][n+a:n+c])
            n+=e-s+1
        assert n==len(b['seq']),(t,n,len(b['seq']))
        b['cds']=''.join(cds)
        b['complete']=bool(not b['partial'] and b['start_codon'] and b['stop_codon'] and b['biotype']=='protein_coding' and len(b['cds'])%3==0)
    return tx
wanted=set(targets)
if __name__=='__main__':
    root,cache=map(Path,sys.argv[1:]);m=root/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz'
    log=[]
    for species,gtf,fa in [('human',cache/'gtf.99.gz',cache/'cdna.99.gz'),('mouse',m,root/'reference_ensembl_r92/Mus_musculus.GRCm38.cdna.all.fa.gz')]:
        for f in [gtf,fa]:log.append([species,f.name,digest(f)])
        tx=parse(gtf,fa)
        (cache/(species+'.json')).write_text(json.dumps(tx))
        print(species,len(tx),sum(bool(b['seq']) for b in tx.values()),flush=True)
        for t,b in tx.items():
            if b['g']=='ATP6V0A1' and b.get('complete'):print(t,len(b['cds']),[v-u+1 for u,v in b['CDS']],flush=True)
    save('annotations.tsv','species file sha256',log)
