"""One exact-marker family for both Gss genes. Public fly genome/exon reference only."""
from tools_vt import *
from identity import fasta
from collections import defaultdict,Counter
import re,gzip,subprocess
from fly_fetch import keys

panel='Gclc Gclm Gss1 Gss2 Trxr-1 Trxr-2 Trx-2 Grx1 Zw Pgd Cat Sod1 Sod2 Prx3 Prx5 Ggt-1 Shmt MsrA GlyT Eaat1 Eaat2 Gabat Wwox Gad1 VGAT VGlut elav nSyb Syt1 Csp Syn GstD1'.split()
name=lambda t:'GSSPAIR' if t in ('Gss1','Gss2') else t.upper()

def prepare(d,cache,program):
    cache.mkdir(exist_ok=True)
    wt=next(d.glob('Drosophila*.gtf.gz'))
    dna=next(d.glob('Drosophila*.dna.toplevel.fa.gz'))
    strings={v.split()[0]:s.upper()for v,s in fasta(dna)}
    paths=defaultdict(list)
    with gzip.open(wt,'rt')as f:
        for r in f:
            if '\texon\t' not in r:continue
            u=r.split('\t')
            attr=dict(re.findall('([a-z_]+) "([^"]+)"',u[8]))
            g=attr.get('gene_name',attr['gene_id'])
            code=name(g) if g in panel else attr['gene_id'].upper()
            paths[(code,attr['transcript_id'],u[0],u[6])].append((int(u[3])-1,int(u[4])))
    candidates=defaultdict(set);targets=set(map(name,panel))
    ref=cache/'all.fa.gz';words=cache/'keys';valid=cache/'valid'
    with gzip.open(ref,'wt',compresslevel=1)as f:
        for (code,t,c,strand),fr in sorted(paths.items()):
            assert strand in ['+','-']
            s=''.join(strings[c][a:b]for a,b in sorted(fr))
            if strand=='-':s=s.translate(str.maketrans('ACGT','TGCA'))[::-1]
            f.write('>'+t+' gene_symbol:'+code+'\n')
            for j in range(0,len(s),80):f.write(s[j:j+80]+'\n')
            if code not in targets:continue
            for i in range(len(s)-24):
                u=s[i:i+25]
                if set(u)<=set('ACGT'):candidates[u].add(code)
    with words.open('w')as outf:
        for u,w in sorted(candidates.items()):
            if len(w)==1:outf.write(u+' '+next(iter(w))+' -\n')
    with valid.open('w')as f:subprocess.run([str(program),str(words),'ref',str(ref)],stdout=f,check=True)
    cnt=Counter(line.split()[1] for line in valid.open())
    assert targets-set(cnt)=={'PRX5'}
    write('fly_words','label loci transcripts valid_25mers',[(g,','.join(x for x in panel if name(x)==g),sum(v[0]==g for v in paths),cnt[g])for g in sorted(targets)])
    write('fly_key_summary','genome gtf paths accepted sha256',[(sha(dna),sha(wt),len(paths),sum(cnt.values()),sha(valid))])

def count(d,cache,program,letters):
    valid=cache/'valid'
    for n,acc,url,size,md,rn in keys(d,letters):
        fastq=cache/(n+'.fastq.gz')
        hit=cache/(n+'.hits');ok=cache/(n+'.ok')
        if ok.exists():
            a=ok.read_text().split()
            assert a[:5]==[n,acc,str(size),md,sha(valid)] and a[5]==sha(hit)
            continue
        if not fastq.exists():continue
        with fastq.open('rb') as f:assert fastq.stat().st_size==size and hashlib.file_digest(f,'md5').hexdigest()==md
        with hit.open('w')as f:
            ans=subprocess.run([str(program),str(valid),'reads',str(fastq)],stdout=f,stderr=subprocess.PIPE,check=True)
        diag=ans.stderr.decode().split()
        assert diag[0]=='reads' and (int(diag[1])==rn or int(diag[1])*2==rn),(diag,rn)
        ok.write_text(' '.join([n,acc,str(size),md,sha(valid),sha(hit),diag[1],diag[3],diag[5]])+'\n')
        fastq.unlink()
        print(n,diag,flush=True)
if __name__=='__main__':
    args=list(map(Path,sys.argv[1:4]))
    if len(sys.argv)==4:prepare(*args)
    else:count(*args,sys.argv[4])
