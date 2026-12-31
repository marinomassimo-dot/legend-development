"""One fixed read target across three exons versus an identical downstream anchor in B."""
from pathlib import Path
import gzip,sys,subprocess
from choices import out
sys.path.insert(0,str(out.parent/'evoked_recovery_20261229'))
from targets import seqs
def rc(s):return s.translate(str.maketrans('ACGT','TGCA'))[::-1]
def main(iso,d):
    d.mkdir(exist_ok=True,parents=True)
    assert not list(d.glob('*.counts'))
    ref=lambda name:iso/('Homo_sapiens.GRCh38.'+name+'.fa.gz')
    genome=ref('dna.primary_assembly')
    with gzip.open(genome,'rt')as f:
        keep=False
        for line in f:
            if line.startswith('>'):
                if keep:break
                keep=line.startswith('>6 ')
                if keep:start=0;part=[]
                continue
            if not keep:continue
            s=line.strip().upper()
            if start+len(s)>=29626000:
                if not part:begin=start+1
                part.append(s)
            start+=len(s)
            if start>=29632000:break
    raw=''.join(part)
    def seg(lo,hi):
        assert begin<=lo<=hi<begin+len(raw)
        t=rc(raw[lo-begin:hi-begin+1])
        assert len(t)==hi-lo+1 and set(t)<=set('ACGT')
        return t
    common=seg(29627486,29627646)
    middle=seg(29629087,29629107)
    sd1=seg(29631396,29631599)
    sd2=seg(29630458,29630643)
    variants={'spliceA':sd2[-10:]+middle+common[:10],'spliceC':sd1[-10:]+middle+common[:10],
              'B':seg(29627637,29627677),'spliceAC':middle+common[:20],
              'spliceAin':sd1[-21:]+sd2[:20],'spliceAout':sd2[-20:]+middle,
              'spliceCout':sd1[-20:]+middle}
    for nm,x in [('common',29627630),('Bcds',29627725),('Butr',29627849),('intron',29628098)]:
        for i in range(3):variants[nm+str(i)]=seg(x-40,x);x+=-51 if nm=='common' else 51
    cd={k:s for k,s in seqs(ref('cdna.all')) if k in ('ENST00000377034','ENST00000377016','ENST00000355973')}
    assert len(cd)==3
    for name,t in variants.items():
        assert len(t)==41,name
        observed=[t in cd['ENST'+n] for n in ('00000377034','00000377016','00000355973')]
        if name in ['spliceA','spliceC','B']:assert observed==[name==k for k in ('spliceA','spliceC','B')]
        if name.startswith('B'):assert observed==[False,False,True],name
        if name.startswith('intron'):assert not any(observed)
        if name.startswith('common'):assert all(observed)
    with (d/'middle.tsv').open('w')as f:
        for k,t in variants.items():print('GABBR1:'+k,t[5:36],sep='\t',file=f)
    assert all(t in cd['ENST00000377016'] for k,t in variants.items() if k in ['spliceCout','spliceAC'])
    assert all(t in cd['ENST00000377034'] for k,t in variants.items() if k in ['spliceAout','spliceAin','spliceAC'])
    run=lambda *a,**kw:subprocess.run(a,check=True,**kw)
    run('g++','-O3','-std=c++17',out/'link41.cpp','-lz','-o',d/'scan')
    with (d/'kept.tsv').open('w') as f:
        run(d/'scan','mask',d/'middle.tsv',ref('cdna.all'),ref('ncrna'),genome,stdout=f)
    keep={x.split()[0].split(':')[1]for x in (d/'kept.tsv').read_text().splitlines()}
    print('excluded:',sorted(set(variants)-keep))
    assert {'spliceA','spliceC','B','spliceAC'}<=keep
    with (d/'accepted.tsv').open('w')as f:
        for k in sorted(keep):print('GABBR1:'+k,variants[k],sep='\t',file=f)
if __name__=='__main__':main(*[Path(t).resolve() for t in sys.argv[1:]])
