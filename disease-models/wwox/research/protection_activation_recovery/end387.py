"""Public GRCm38/mm10 chr8 Unc13a. GTF BED LOCAL OUT. No individual read records leave the cache."""
from chains386 import *
import requests,json
def dna(local):
    p=local/'mm10_chr8_71622000_71636000.json'
    if not p.exists():
        r=requests.get('https://api.genome.ucsc.edu/getData/sequence?genome=mm10;chrom=chr8;start=71622000;end=71636000',timeout=40)
        r.raise_for_status()
        assert len(r.json()['dna'])==14000
        p.write_bytes(r.content)
    z=json.loads(p.read_bytes())
    assert z['chrom']=='chr8' and z['start']==71622000 and z['end']==71636000 and z['genome']=='mm10'
    s=z['dna'].upper()
    assert hashlib.sha256(s.encode()).hexdigest()=='2668c856bf3ad4b2513ec94c22cca21760b3d783af031ebec738957287b0d1b9'
    return s
def context(s,x):
    i=x-71622000
    down=s[i-30:i][::-1].translate(str.maketrans('ACGT','TGCA'))
    up=s[i:i+50][::-1].translate(str.maketrans('ACGT','TGCA'))
    return (up[-12:],down[:20],down[:20].count('A'),max(map(len,re.findall('A+',down[:20])or[''])),int('AATAAA'in up or 'ATTAAA'in up))
def main(gtf,c,w,out):
    seq=annotation(gtf)
    b=seq['ENSMUST00000177517']
    lx,rx=b[2][1],b[4][0]
    anchors=[71624416,71629053,71630562]
    s=dna(w);assert len(s)==14000
    log=[];hist=Counter()
    for sample in bw.files:
        for blocks,name in reads(c,sample,'Unc13a',[]):
            x=blocks[0][0]
            if not (71623000<=x<71635400):continue
            j=junctions(blocks)
            key='skip'if (lx,rx)in j else 'include'if (lx,71633438)in j and (71633495,rx)in j else 'other'
            hist[x,key]+=1
    for x in sorted(set(anchors)|{p for p,k in hist if hist[p,k]>=4}):
        log.append([x,*context(s,x),*[hist[x,k] for k in ('include','skip','other')],*[sum(m for (p,g),m in hist.items() if abs(p-x)<=10 and g==k) for k in ('include','skip','other')]])
    dump(out/'end387.tsv','coordinate up12 down20 As longest signal include skip other nearby_include nearby_skip nearby_other',log)
    print(hashlib.sha256(s.encode()).hexdigest(),len(log))
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
