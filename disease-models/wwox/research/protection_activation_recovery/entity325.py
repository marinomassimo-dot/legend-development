"""Public aggregate only. Run entity325.py GTF OUT with cycle 313 GTF and cycle 324 public inputs."""
import windows314 as win
from windows314 import np,csv,sys,Path,defaultdict,baseline,coverage,HERE,dump,gzip,re,design,pinned
from branch276 import fold
import hashlib

G=['KCNC1','KCNC2']
def run(gtf,out):
    expected,=[r.split()[0]for r in (HERE/'ig1.sha256').read_text().splitlines()if r.endswith('gtf.gz')]
    assert hashlib.sha256(gtf.read_bytes()).hexdigest()==expected
    labels={};parts=defaultdict(list);start={};stop={}
    with gzip.open(gtf,'rt')as f:
        for l in f:
            if 'gene_name "Kcnc1"'not in l and 'gene_name "Kcnc2"'not in l:continue
            if 'transcript_biotype "protein_coding"'not in l:continue
            z=l.split('\t');k=z[2];t=l.split('transcript_id "')[1].split('"')[0]
            key=(z[0],int(z[3]),int(z[4]),z[6])
            if k=='CDS':parts[t].append(key)
            if k=='transcript':labels[t]=l.split('transcript_name "')[1].split('"')[0]
            if k=='start_codon':start[t]=key
            if k=='stop_codon':stop[t]=key
    _,paths=pinned()
    win.G=G
    seq=win.fasta(paths)
    rows=[];full=set()
    for g in G:
        tids=sorted(seq[g]);x=win.matrix(tids,seq[g]);u=(x>0).sum(axis=1)==1
        major=max([q for q in tids if q in parts],key=lambda q:sum(b-a+1 for _,a,b,_ in parts[q]))
        for i,k in enumerate(tids):
            if k not in parts:continue
            same=k in stop and k in start and start[k]==start[major]
            if same:full.add(k)
            cds=sum(b-a+1 for _,a,b,_ in parts[k])
            rows.append([g,k,labels[k],len(seq[g][k]),cds,int(k in start),int(k in stop),int(same),x[:,i].sum(),x[u,i].sum()])
    dump(out/'structure325.tsv','gene transcript label bases cds_bases start stop shares_long_start_and_stop_present windows distinct_positions',rows)
    rows=[]
    ref={(v['study'],v['transcript']):v for v in csv.DictReader(open(HERE/'isoform324.tsv'),delimiter='\t')}
    done=[]
    for s,c,x in design(paths,G+['SYN1','SNAP25','SYT1','MAP2','GAD1','GAD2','PVALB']):
        def vals(g,keep):return sum(v for t,(a,b,_,v)in x.items()if a==g and b=='protein_coding'and keep(t))
        def allcds(t):return True
        def geo(gs):return np.exp(np.mean([np.log(vals(g,allcds)) for g in gs],axis=0))
        den={'neuronal':geo(['SYN1','SNAP25','SYT1','MAP2']),'GAD':geo(['GAD1','GAD2']),'PVALB':vals('PVALB',allcds)}
        for t,(g,b,_,v)in x.items():
            if g not in G or b!='protein_coding':continue
            k=s,t;q=ref[k];u=v/vals(g,allcds)
            for column,idx in [('control_fraction',c),('loss_fraction',~c)]:
                baseline(column,u[idx].mean(),float(q[column]),axes=[('set',1)],reference_axes=[('set',1)],settings=k,reference_settings=(q['study'],q['transcript']),atol=1.1e-6)
            done.append(k)
        for tag,test in [('coding',allcds),('both_codons',lambda t:t in start and t in stop),('shared_start',lambda t:t in full)]:
            v={g:vals(g,test)for g in G}
            for g in G:
                for r,z in {'raw':np.ones_like(v[g]),**den,**({'KCNC2':v['KCNC2']}if g=='KCNC1'else {})}.items():
                    f=v[g]/z
                    jack=[fold(f[j],c[j])for j in ~np.eye(len(c),dtype=bool)]
                    rows.append([s,tag,g,r,sum(c),sum(~c),fold(f,c),min(jack),max(jack)])
    assert coverage('isoform324',ref,done,required=['loss_fraction','control_fraction'],available=q)['status']=='complete'
    dump(out/'intact325.tsv','study requirement gene denominator control loss fold omit_low omit_high',rows)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
