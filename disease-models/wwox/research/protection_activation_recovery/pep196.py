"""Public Slc25a25 annotation audit. Reference isoform identities and corresponding TPM shares.
python3 pep196.py IG1_CACHE 195_CACHE OUTPUT. Store coordinates and digests only.
"""
import json
from cellage195 import *
def save(out,name,cols,rr):
    write_table(out/(name+'196.tsv'),cols,rr)
from iso181 import fasta
from difflib import SequenceMatcher
def loadref(d,code):
    a=json.loads((d/(code+'.json')).read_text())
    bio=next(c for c in a['comments'] if c['commentType']=='ALTERNATIVE PRODUCTS')
    ft={f['featureId']:f for f in a['features'] if f['type']=='Alternative sequence'}
    protein=a['sequence']['value']
    ans={}
    for i in bio['isoforms']:
        pep=protein
        for b in sorted(i.get('sequenceIds',[]),key=lambda k:-ft[k]['location']['start']['value']):
            f=ft[b];u=f['location']['start']['value']-1;v=f['location']['end']['value']
            ss=f.get('alternativeSequence',{})
            if 'originalSequence' in ss:assert ss['originalSequence']==pep[u:v]
            alt=ss.get('alternativeSequences',[''])[0]
            pep=pep[:u]+alt+pep[v:]
        ans[i['isoformIds'][0]]=pep
    return ans
def mapped(cache):
    exons=defaultdict(list);cds=defaultdict(list);incomplete=set()
    with gzip.open(cache/'gtf.gz','rt') as f:
        for l in f:
            if 'gene_name "Slc25a25"' not in l or 'transcript_biotype "protein_coding"' not in l:continue
            t=l.strip().split('\t')
            if t[2]=='transcript' and ('cds_end_NF' in l or 'cds_start_NF' in l):
                incomplete.add(re.search('transcript_id "([^"]+)',l)[1])
            if t[2] not in ('exon','CDS'):continue
            assert t[6]=='-'
            tid=re.search('transcript_id "([^"]+)',l)[1]
            (exons if t[2]=='exon' else cds)[tid].append((int(t[3]),int(t[4])))
    seqs={t:s for t,s in fasta(cache/'Mus_musculus.GRCm38.cdna.all.fa.gz') if t in exons}
    assert set(exons)==set(cds)==set(seqs)
    genetic=dict(zip(map(''.join,product('TCAG',repeat=3)),'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'))
    parsed={}
    for t in sorted(cds):
        if t in incomplete:continue
        s=seqs[t]
        ex=sorted(exons[t],reverse=True)
        coding=[];offset=0
        for a,b in ex:
            for x,y in sorted(cds[t],reverse=True):
                if a<=x<=y<=b:
                    coding.append(s[offset+b-y:offset+b-x+1])
            offset+=b-a+1
        assert offset==len(s)
        c=''.join(coding)
        assert len(c)==sum(y-x+1 for x,y in cds[t]) and len(c)%3==0
        pep=''.join(genetic[c[i:i+3]] for i in range(0,len(c),3))
        assert pep[0]=='M' and '*' not in pep
        parsed[t]=[pep,ex,cds[t]]
    assert len(parsed)==5 and len(incomplete)==3
    return parsed
def block(p):
    p=bytes(p.encode())
    import hashlib
    return hashlib.sha256(p).hexdigest()
def run(cache,d,out):
    check(cache,'ig1.sha256')
    check(d,'uni196.sha256')
    mm=loadref(d,'A2ASZ8');hs=loadref(d,'Q6KCM7')
    parsed=mapped(cache)
    summary=[];pairs=[]
    for t,(pep,ex,path) in parsed.items():
        iso=[k for k,m in mm.items() if pep==m]
        nearest=max(mm,key=lambda k:SequenceMatcher(None,pep,mm[k],autojunk=False).ratio())
        cmp=','.join(f'{a}:{i}-{j}/{r}-{s}' for a,i,j,r,s in SequenceMatcher(None,pep,mm[nearest],autojunk=False).get_opcodes() if a!='equal') or 'identical'
        summary.append([t,len(pep),int((32420656,32420691)in ex),ex[0][1],ex[-1][0],int((32420656,32420691) in path),block(pep),','.join(iso)or'none',nearest,cmp])
        if (32420656,32420691)not in ex:continue
        for other,(q,ox,op) in parsed.items():
            if (32420656,32420691)in ox:continue
            if set(path)-{(32420656,32420691)}!=set(op):continue
            pre=next((i for i,(l,r) in enumerate(zip(pep,q)) if l!=r),min(len(pep),len(q)))
            tail=next((i for i,(l,r) in enumerate(zip(pep[::-1],q[::-1])) if l!=r),min(len(pep),len(q)))
            pairs.append([t,other,int(set(ex)-{(32420656,32420691)}==set(ox)),len(pep)-len(q),pre,tail])
    feats=[]
    for k,j in [('A2ASZ8',mm),('Q6KCM7',hs)]:
        gene=json.loads((d/(k+'.json')).read_text())
        for f in gene['features']:
            if f['type'] not in ['Domain','Binding site','Alternative sequence']:continue
            a,b=(f['location'][p]['value'] for p in ['start','end'])
            alt=f.get('alternativeSequence',{}).get('alternativeSequences',[''])[0]
            feats.append([k,f['type'],a,b,f.get('description','NA'),len(alt)-(b-a+1) if f['type']=='Alternative sequence' else 'NA',
                          block(alt) if alt else 'NA',','.join(sorted({x['evidenceCode'] for x in f.get('evidences',[])})) or 'NA'])
    save(out,'peptide','transcript residues cassette start5 end3 included_CDS sha256 exact nearest changes_to_nearest_zero_based',summary)
    save(out,'matched','included excluded same_other_exons amino_acid_delta common_start common_end',pairs)
    save(out,'domain','entry feature start end description delta_length altered_segment_sha256 evidence',feats)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
