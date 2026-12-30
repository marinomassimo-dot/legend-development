"""Which redox reporters truly identify V1A? Reference peptide specificity, not occupancy."""
from tools_vt import *
import re,gzip,collections
from statistics import median

def fasta(path):
    with gzip.open(path,'rt')as f:
        line=next(f)
        assert line.startswith('>')
        h=line[1:].strip();seq=[]
        for line in f:
            if line.startswith('>'):
                yield h,''.join(seq)
                h=line[1:].strip();seq=[]
            else:seq.append(line.strip())
        yield h,''.join(seq)

def compact(s):return s.upper().replace('I','L')
def main(root):
    probes={}
    for r in csv.DictReader(open(root/'site_all.csv',encoding='utf-8-sig')):
        if r['site'].split('|')[1]!='P50516':continue
        pos=int(r['site'].split('_')[-1])
        for age in ['young','old']:
            signal=r['sequence_brain.'+age]
            if signal=='NA':continue
            u=signal.split('.')[1]
            assert u.count('#')==1 and u[u.index('#')-1]=='C'
            seq=re.sub('[^A-Z]','',u)
            offset=len(re.sub('[^A-Z]','',u.split('#')[0]))
            assert pos not in probes or (seq,offset)==probes[pos]
            probes[pos]=(seq,offset)
    assert set(probes)=={32,277,394,532}
    hits=[];coverage=[];metadata=[];canonical=None
    for release in ['92','99']:
        path=root/('pep.'+release+'.gz')
        n=0;entry={}
        for h,s in fasta(path):
            n+=1
            g=re.search(r' gene:([^ ]+)',h)
            if not g:continue
            label=re.search(r' gene_symbol:([^ ]+)',h)
            sym=label[1].upper() if label else '-'
            t=re.search(r' transcript:([^ ]+)',h)[1]
            if sym=='ATP6V1A' and len(s)==617:
                if release=='92':
                    assert canonical is None or canonical==s
                    canonical=s
                entry[t]=s
            for site,(pep,offset) in probes.items():
                if compact(pep) not in compact(s):continue
                for m in re.finditer(compact(pep),compact(s)):
                    a=m.start(); b=m.end()
                    # permissive semi-independent digest check. Ignore secondary cleavage.
                    tryp=(a==0 or (s[a-1] in 'KR' and s[a]!='P')) and (b==len(s) or(s[b-1] in 'KR' and s[b]!='P'))
                    hits.append((release,site,pep,sym,g[1],t,h.split()[0],a+1+offset-1,int(pep==s[a:b]),int(tryp)))
        assert entry
        for t,s in entry.items():
            for site in [32,138,240,254,277,394,532]:
                assert s[site-1]==('S' if release=='92' and site==138 else 'C')
                coverage.append([release,t,site,s[site-1],s[site-6:site+5],int(site in probes) if release=="92" else None])
        metadata.append([release,path.name,sha(path),n])
    write('cys_hits','release site peptide gene gene_id transcript protein corresponding_position exact_sequence trypsin_ends',hits)
    write('cys_windows','release transcript site residue sequence reported_mouse_brain',coverage)
    write('pep_reference','release file sha256 proteins',metadata)
    assert all(any(r[0]==rel and r[1]==pos and r[3]=='ATP6V1A' and r[7]==pos and r[8] for r in hits)for rel in ['92','99'] for pos in probes)
    lib=root/'timingLibrary.txt';peps=collections.defaultdict(set)
    n=0
    for r in tsv(lib):
        n+=1
        if r['ProteinGroups']!='P50516' or r['IsProteotypic']!='TRUE' or r['ExcludeFromAssay']!='FALSE':continue
        u=r['StrippedPeptide']
        peps[u].add(r['ReferenceRun'])
    result=[]
    for pep in sorted(peps):
        pos=[m.start()for m in re.finditer(compact(pep),compact(canonical))]
        result.append([pep,len(pep),len(peps[pep]),len(pos),min(pos)+1 if pos else None,','.join(str(p)for p in (32,138,240,254,277,394,532)if any(i<p<=i+len(pep) for i in pos))])
    write('library_coverage','peptide residues reference_labels hits_on_617aa first_position positions_of_interest',result)
    write('library_meta','sha256 fragment_rows unique_v1a_peptides min_length max_length',[[sha(lib),n,len(result),min(map(len,peps)),max(map(len,peps))]])
if __name__=='__main__':main(Path(sys.argv[1]))
