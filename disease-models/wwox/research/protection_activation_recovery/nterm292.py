"""Public mouse reference exon paths and deposited estimates. Run nterm292.py CACHE OUT with r92 files.
Use alongside reads292.py. Validate the first exon and coding paths in both FASTA and GTF.
"""
import gzip,hashlib,sys,re
from pathlib import Path
from collections import defaultdict,Counter
import numpy as np
from branch276 import design,pinned,fold
from reads292 import panel,fasta
from interaction249 import dump
def parse(cache):
    path=cache/'gtf.gz'
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='2d60a8dd1ce98c88dbd4419f40044ecd55f0faa644d2da233683f827641d4b6b'
    intervals=defaultdict(list);cds=defaultdict(list)
    with gzip.open(path,'rt')as f:
        for s in f:
            if not any(k in s for k in ('"Fgf14"','"Scn8a"','"Scn2a"')):continue
            t=s.split('\t')
            if t[2] not in ('exon','CDS'):continue
            key=re.search('transcript_id "([^"]+)',s)[1]
            (cds if t[2]=='CDS'else intervals)[key].append((int(t[3]),int(t[4])))
    words,ref=panel(cache)
    hits=defaultdict(set);allhits=defaultdict(set)
    for t,s in fasta(ref):
        data=s.encode()
        if t in intervals:assert sum(b-a+1 for a,b in intervals[t])==len(s)
        for word,k in words.items():
            if word in data:
                allhits[k].add(t)
                if t in intervals:hits[t].add(k)
    for t,size,n,aa in [(26631,574,193,247),(95529,618,208,252)]:
        k='ENSMUST%011d'%t
        assert 'Fgf14_'+str(aa)in hits[k]
        assert intervals[k][0][1]-intervals[k][0][0]+1==size
        assert cds[k][0][1]-cds[k][0][0]+1==n
        assert sum(b-a+1 for a,b in cds[k])==3*aa
    return hits,allhits,cds
def run(cache,out):
    hits,allhits,cds=parse(cache)
    report=[];sensitivity=[]
    paths=pinned()[1];seen=set()
    for study,c,data in design(paths,['FGF14','SCN8A','SCN2A']):
        for t,(g,b,L,v)in data.items():
            if t not in seen:
                report.append([g,t,b,sum(y-x+1 for x,y in cds[t]),','.join(sorted(hits[t]))or '-'])
                seen.add(t)
        for key in ['Fgf14','Scn8a','Scn2a']:
            controls=['Fgf14_247','Fgf14_252'] if key=='Fgf14'else [key+'_D',key+'_N']
            for scale in ['TPM','effective']:
                for biotype in ['any','coding','complete']:
                    x=np.zeros((3,len(c)))
                    for t,(g,b,L,v)in data.items():
                        if g!=key.upper():continue
                        if biotype!='any' and b!='protein_coding':continue
                        if biotype=='complete'and key!='Fgf14'and len(cds[t])!=26:continue
                        v=v*(L/1000 if scale=='effective'else 1)
                        x[2]+=v
                        for j,h in enumerate(controls):
                            if h in hits[t] or {h+'_L',h+'_R'}.issubset(hits[t]):x[j]+=v
                    den=x[0]+x[1]
                    if np.any(den<=0):continue
                    y=x[0]/den
                    def change(r):
                        return 100*(y[r&~c].mean()-y[r&c].mean())
                    delta=[change(r)for r in ~np.eye(len(c),dtype=bool)]
                    sensitivity.append([study,key,scale,biotype,controls[0],*(q for arr in x for q in (arr[c].mean(),arr[~c].mean())),fold(x[2],c),fold(x[0],c),fold(x[1],c),y[c].mean(),y[~c].mean(),change(np.ones(len(c),bool)),min(delta),max(delta)])
    dump(out/'coding292.tsv','gene transcript biotype coding_bases signature',report)
    dump(out/'nterm292.tsv','study gene scale filter first A_control A_loss B_control B_loss all_control all_loss ratio_all ratio_A ratio_B fraction_control fraction_loss delta_pp omit_low omit_high',sensitivity)
    dump(out/'probe292.tsv','tag n ids',[[k,len(allhits[k]),','.join(sorted(allhits[k]))or '-']for k in sorted(set(panel(cache)[0].values()))])
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
