"""Audit Table S1 rat Gss specificity against Ensembl cDNAs and proteins.
Input directory is an external cache. Fetch missing public records only.
"""
import csv,hashlib,sys
from pathlib import Path
from urllib.request import urlopen
cache=Path(sys.argv[1])
cache.mkdir(exist_ok=True, parents=True)
out=Path(__file__).parent
records=[]
def fasta(name,url):
    p=cache/name
    if not p.exists(): p.write_bytes(urlopen(url,timeout=45).read())
    header,*body=p.read_text().splitlines()
    assert header.startswith('>')
    records.append([header.split()[0][1:],name,url,hashlib.sha256(p.read_bytes()).hexdigest()])
    return header.split()[0][1:],''.join(body).upper()
# Published assay, Antioxidants 11, 1653 Supplementary Table S1, Gss row
left='TTCCGAGATGGCTACATGCC'
right='CCCCTTCTTCACCCATGTCC'[::-1].translate(str.maketrans('ACGT','TGCA'))
def span(s):
    assert s.count(left)==s.count(right)==1
    i,j=s.index(left),s.index(right)+len(right)
    assert j-i==247
    return i,j
_,ref=fasta('rn.fa','https://www.ncbi.nlm.nih.gov/sviewer/viewer.fcgi?id=NM_012962&db=nuccore&report=fasta&retmode=text')
a,b=span(ref)
# Average residue masses in Da for an unmodified chain, add water once.
mass=dict(zip('ARNDCEQGHILKMFPSTWYV',[71.08,156.19,114.10,115.09,103.14,129.12,128.13,57.05,137.14,113.16,113.16,128.17,131.19,147.18,97.12,87.08,101.11,186.21,163.18,99.13]))
rows=[]
for tid in ['ENSRNOT00000025657','ENSRNOT00000115033','ENSRNOT00000170884']:
    def read(ext,kind):
        return fasta(tid+'.'+ext,'https://rest.ensembl.org/sequence/id/'+tid+'?type='+kind+';content-type=text/x-fasta')
    tx,t=read('fa','cdna')
    _,c=read('cds','cds')
    pr,p=read('pep','protein')
    i,j=span(t)
    m,n=span(c)
    assert t[i:j]==c[m:n]==ref[a:b] and len(c)==3*(len(p)+1)
    rows.append([tx,pr,len(p),round((sum(mass[x] for x in p)+18.015)/1000,2),i+1,j,m//3+1,(n+2)//3,j-i,hashlib.sha256(t[i:j].encode()).hexdigest()])
for fn,header,data in [('rat_assay','transcript protein aa mass_kDa start_cDNA end_cDNA first_aa last_aa product_nt product_sha256',rows),('rat_sources','id cache_file url sha256',records)]:
    with open(out/(fn+'.tsv'),'w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(header.split())
        w.writerows(data)
