"""RefSeq and UCSC cross-check. The intronic signal cannot resolve the translated short protein."""
from termini import proteins,TABLE,tab,Path,sys,hashlib
import csv,collections,numpy as np
from splice import fc
import urllib.request
def fasta(d):
    records={}
    for acc in ['NP_004849.2','NP_001035049.1','NM_001039960.3','NM_004858.2']:
        db='protein' if acc.startswith('NP') else 'nuccore'
        file=d/((acc.split('.')[0] if db=='protein' else acc)+'.fa')
        if not file.exists():
            u='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db='+db+'&id='+acc+'&rettype=fasta&retmode=text'
            with urllib.request.urlopen(u,timeout=60) as h:b=h.read()
            assert b.startswith(('>'+acc).encode())
            file.write_bytes(b)
        lines=file.read_text().splitlines()
        assert lines[0].split()[0]=='>'+acc
        records[acc]=''.join(lines[1:])
    f=d/'region.txt'
    if not f.exists():
        import json
        with urllib.request.urlopen('https://api.genome.ucsc.edu/getData/sequence?genome=hg38;chrom=chr12;start=51490000;end=51518000') as h:
            f.write_text(json.load(h)['dna'].upper())
    genome=f.read_text()
    assert hashlib.sha256(genome.encode()).hexdigest()=='92da145cc62d22d0b62977d44b2a3f25a2219e8a93b7776c0b7435f8d0718101'
    for m,p,a,b in [('NM_001039960.3','NP_001035049.1',157,3439),('NM_004858.2','NP_004849.2',178,3313)]:
        s=records[m]
        assert ''.join(TABLE[s[j:j+3]] for j in range(a,b,3))==records[p]+'*'
    u=records['NM_001039960.3'][157:]
    v=records['NM_004858.2'][178:]
    p=1027*3
    assert u[:p]==v[:p] and len(v)-p==751
    assert v[p:]==genome[7124:7875] and v[p-110:p]==genome[7014:7124]
    assert v.endswith('A'*11) and genome[7875]!='A'
    assert u[p:p+92]==genome[14028:14120] and u[p+92:p+188]==genome[15834:15930]
    assert u[p+188:p+799]==genome[17425:18036]
    return u,v,genome,p
def make(d,reads):
    u,v,gen,p=fasta(d)
    s={}
    for label,seq in [('long',u),('short',v)]:
        s[label+'_boundary']=[seq[p-i:p+31-i] for i in range(10,22)]
        s[label+'_first51']=words(seq[p:p+51])
        n=198 if label=='long' else 51
        s[label+'_coding']=words(seq[p:p+n])
        s[label+'_tail']=words(seq[p+n+3:p+n+603])
    for i in range(8):
        k=7875+150+750*i
        assert k+600<=14028
        s['intron'+str(i+1)]=words(gen[k:k+600])
    for i,z in enumerate([p+92,p+188],2):
        s['long_junction'+str(i)]=[u[z-j:z+31-j] for j in range(10,22)]
    for k in sorted(s):
        with (reads/(k+'.terms')).open('w') as f:
            for word in sorted(set(s[k])):
                if set(word)==set('ACGT'):print('SLC4A8:'+k,word,sep='\t',file=f)
def words(s):return [s[i:i+31] for i in range(len(s)-30)]
def collapse(reads,out):
    info=sorted(csv.DictReader(Path(__file__).with_name('PRJNA657175.tsv').open(),delimiter='\t'),key=lambda r:r['run_accession'])
    size=np.array([int(t['read_count']) for t in info])
    rows=[]
    for t in info:
        entries={r[0]:r[1:] for r in csv.reader((reads/(t['run_accession']+'.terms.counts')).open(),delimiter='\t')}
        assert entries['TOTAL'][:2]==[t['read_count'],t['base_count']]
        rows.append(entries)
    poss=collections.Counter(w.split()[0] for w in (reads/'terms.masked').read_text().splitlines())
    values=[]
    for mode in ['exact','Q20','reverse']:
        for k in sorted(poss):
            z=np.array([v[k] for v in rows],int)
            x={'exact':z[:,0],'Q20':z[:,1],'reverse':z[:,0]-z[:,2]}[mode]
            values.append([mode,k.split(':')[-1],poss[k],*x,int(np.min(x)>=20),*fc(1e6*x/size)])
    tab(out/'terminal_counts.tsv','mode tag words C1 C2 K1 K2 K3 K4 covered fold lo hi',values)
if __name__=='__main__':
    (make if sys.argv[1]=='make' else collapse)(*map(Path,sys.argv[2:]))
