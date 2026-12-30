"""Counter calibration against public Ensembl 99 paths. Deterministic perfect 86-mer windows, no empirical read simulation."""
from tools_vt import *
import json,gzip,io,subprocess,tempfile
def main(cache):
 model=json.loads((cache/'human_paths.json').read_text())
 inv={r['feature']:r for r in tsv('archived_junctions.tsv')}
 genes='SLC25A39 PRDX2 GPX1 GSS GCLC GCLM GSR WWOX'.split()
 rows=[];grows=[]
 with tempfile.TemporaryDirectory(dir=cache)as tmp:
    f=Path(tmp)/'tile.gz'
    for gene in genes:
        for t,b in model.items():
            s=b.get('seq','')
            if not s or b['g']!=gene or len(s)<86:continue
            local={}
            cut=0
            for (p,q),(r,w)in zip(b['exon'],b['exon'][1:]):
                cut+=q-p+1
                src,dst=(q,r) if b['strand']=='+' else(p,w)
                local[f"{gene}:{b['chrom']}:{src}:{dst}"]=cut
            assert all(t in inv[j]['transcripts'].split(',') for j in local)
            comp=b['complete'] and b['pep'].startswith('M') and '*' not in b['pep']
            aa=len(b['pep'])if comp else None
            # One window in each orientation per start. Require the total read direction and both strands to balance.
            with gzip.open(f,'wt',compresslevel=1)as h:
                for i in range(len(s)-85):
                    word=s[i:i+86]
                    for reverse,txt in enumerate((word,word.translate(str.maketrans('ACGT','TGCA'))[::-1])):
                        h.write(f'@{i}_{reverse}\n{txt}\n+\n'+'I'*86+'\n')
            ans=subprocess.run([str(cache/'count'),str(cache/'valid.txt'),'reads',str(f)],check=True,capture_output=True,text=True)
            assert int(ans.stderr.split()[1])==2*(len(s)-85)
            hits={r['feature']:r for r in csv.DictReader(io.StringIO(ans.stdout),delimiter='\t')}
            actual={g for g,v in hits.items() if int(v['reads'])}
            foreign=actual-set(local)-{gene}
            found=hits[gene]
            def vals(d):return [int(d[k]) for k in ('reads','forward','Q20','five_words','twenty_words')]
            grows.append([gene,t,aa,len(s)-85,*vals(found),int(ans.stderr.split()[-1]),len(foreign),','.join(sorted(foreign))])
            for feature,p in local.items():
                n=sum(8<=p-i<=78 for i in range(len(s)-85))
                counts=vals(hits[feature]) if feature in hits else [0]*5
                rows.append([gene,t,aa,feature,p,n,int(inv[feature]['valid_words']),*counts,int(counts[0]==2*counts[1]),int(counts[0]==n*2)])
        print(gene,len(grows),flush=True)
 write('tile_genes','gene transcript aa starts reads forward Q20 five twenty ambiguous foreign_count foreign',grows)
 write('tile_junctions','gene transcript aa feature split starts words reads forward Q20 five twenty balanced exact',rows)
if __name__=='__main__':main(Path(sys.argv[1]))
