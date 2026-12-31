"""Public GSE171765 plus the transfer346 series. Run from data checkout, CACHE OUT.
CACHE contains the GEO series supplementary tar and GENCODE mouse M25 annotation as M25.gz.
Only aggregate results. No read reconstruction, pooling between studies or offsets."""
from pathlib import Path
import numpy as np
import csv,sys,gzip,io,re,tarfile,hashlib,tempfile
import transfer346 as t
from collections import defaultdict, Counter

PANELS={
 'supply':'SLC13A4 SLC26A1 SLC26A2 SLC26A6 SLC26A11 SLC13A1',
 'activation':'PAPSS1 PAPSS2 SLC35B2 SLC35B3',
 'chondroitin':'CHST3 CHST7 CHST11 CHST12 CHST13 CHST15',
 'scaffold':'ACAN HAPLN1 HAPLN4 TNR BCAN NCAN HAS3',
 'recruitment':'NPTX2 NPTXR NPTX1 GRIA4 NPTN PVALB SYT2 KCNC1',
 'transmission':'GAD1 GAD2 SLC32A1 SLC12A5 SLC17A7',
 'marker':'KCNJ11 ABCC8 TRPM4 KCNQ5 KCNJ8 ABCC9',
 'oxidation':'CDO1 CBS CTH MPST SQOR SUOX TST ETHE1',
 'alternative':'GCLC GCLM GSS GSR GPX1 SLC1A1 SLC7A11',
 'context':'TTR FOLR1 AQP1 OTX2 KRT18 AQP4 ALDH1L1 KDR PECAM1 CLDN5 WWOX'
}
FILES={'GSE171765_RAW.tar':'35795d968851be824494cb5ade117e5863c285bc00368a96769f4d7c03758a83',
       'M25.gz':'e6c9704cb5832b8a1c71431ecac9ea30057377c72cdc9a12dc5d0405ab066d5a'}

def prep(s):
    for k,h in FILES.items():assert hashlib.sha256((s/k).read_bytes()).hexdigest()==h
    mapping={};gd=defaultdict(set)
    with gzip.open(s/'M25.gz','rt') as f:
        for line in f:
            if line.startswith('#'):continue
            r=line.rstrip().split('\t')
            if r[2]!='transcript':continue
            g=dict(re.findall(r'(\w+) "([^"]+)"',r[-1]))
            sym=g['gene_name'].upper()
            gd[sym].add(g['gene_id'])
            mapping[g['transcript_id']]=(sym,g['transcript_type'])
    tables=[]
    with tarfile.open(s/'GSE171765_RAW.tar')as a:
        for i,k in enumerate(sorted(a.getnames())):
            assert k.startswith('GSM'+str(5233615+i)+'_Nas2Del_'+('Het' if i<3 else 'WT')+'_')
            with gzip.GzipFile(fileobj=a.extractfile(k))as f:
                rows=list(csv.reader(io.TextIOWrapper(f),delimiter='\t'))
            assert rows[0]==['Name','Length','EffectiveLength','TPM','NumReads']
            ids=[j[0]for j in rows[1:]]
            if i==0:tx=ids
            assert ids==tx
            tables.append(np.array([j[3:]for j in rows[1:]],float))
    assert len(tables)==6 and len(tx)==len(set(tx))==117135
    data=np.stack(tables,axis=1)
    pairs=[]
    for j,k in enumerate(tx):
        if k not in mapping:continue
        g,b=mapping[k]
        if len(gd[g])!=1:continue
        pairs.append((j,g,b))
    ix=[j for j,g,b in pairs]
    print('Exact matches, retained, minimum TPM and count share',sum(k in mapping for k in tx),len(ix),(data[ix].sum(0)/data.sum(0)).min(0))
    for k,u in [('tpm',0),('reads',1)]:
        for only in (False,True):
            d=defaultdict(lambda:np.zeros(6))
            for j,g,b in pairs:
                if not only or b=='protein_coding':d[g]+=data[j,:,u]
            yield k+('_coding' if only else ''),dict(d)

def main(s,out):
    old=t.sources
    def add(genes):
        for k,r in prep(s):
            m=np.stack(list(r.values()))
            y={g:r.get(g,np.zeros(6)) for g in genes}
            yield 'GSE171765',k,y,m,np.array([1.,1,1,-1,-1,-1])/3,np.zeros(6,int)
        yield from old(genes)
    t.sources=add
    t.panels=lambda:{k:v.split() for k,v in PANELS.items()}
    with tempfile.TemporaryDirectory()as q:
        t.main(Path(q))
        p=(Path(q)/'transfer346.tsv').read_text().splitlines()
        # The inherited contact panel repeats some entries. Keep the assigned panel only.
        seq=[x for x in p if x.split('\t')[2]!='contact']
        (out/'net364.tsv').write_text('\n'.join(seq)+'\n')

if __name__=='__main__':main(*map(Path,sys.argv[1:]))
