"""Region and transcript class sensitivity for Slc4a4, using deposited estimated TPM."""
import gzip,sys,csv,hashlib,math,re
from pathlib import Path
from statistics import mean
from collections import defaultdict
from pooled256 import dump

def run(src,o):
    items={}
    for l in Path(__file__).with_name('ig1.sha256').read_text().splitlines()[:3]:
        h,b=l.split()
        assert hashlib.file_digest(open(src/b,'rb'),'sha256').hexdigest()==h
        items[b]=src/b
    t=defaultdict(lambda:defaultdict(list)); names={}
    with gzip.open(items['gtf.gz'],'rt') as f:
        for line in f:
            if 'gene_id "ENSMUSG00000060961"' not in line or 'transcript_id "' not in line:continue
            r=line.split('\t');assert r[0]=='5' and r[6]=='+'
            k=line.split('transcript_id "')[1].split('"')[0]
            t[k][r[2]].append((int(r[3]),int(r[4])))
            names[k]=[line.split(b+' "')[1].split('"')[0] for b in ('transcript_name','transcript_biotype')]
    assert len(t)==8
    ann=[];tags={}; paths={};topo={1035:'A',1079:'B',1094:'C',1070:'E'}
    for k,i in t.items():
        bases=sum(b-a+1 for a,b in i['CDS']);path=sorted(i['CDS'])
        paths[k]=path
        first=min((a for a,b in i['start_codon']),default=0);last=max((b for a,b in i['stop_codon']),default=0)
        tags[k]=topo.get(bases/3,'short') if first and last else 'incomplete'
        ann.append([k,*names[k],len(i['exon']),bases,first,last,tags[k],','.join('%d-%d'%v for v in path) or 'NA'])
    dump(o/'paths257.tsv','ensembl symbol type exons CDS_bases start5 stop3 topology CDS_GRCm38_92',ann)
    assert sorted(b for b in tags.values() if len(b)==1)==list('ABCE')
    m=[];s=[]
    for z,b in enumerate(list(items)[:2]):
        region=['hippocampus','cortex'][z];tpm={};eff={}
        with gzip.open(items[b],'rt') as f:
            for r in csv.DictReader(f,delimiter='\t'):
                k=r['Name'].split('.')[0]
                if k not in t:continue
                keys=[j for j in r if j.startswith(['S_','CRTX_S_'][z])]
                tpm[k]=[float(r[j]) for j in keys]
                eff[k]=float(r['EffectiveLength'])
                for j,v in zip(keys,tpm[k]):m.append([region,k,tags[k],j,v,eff[k]])
        assert set(tpm)==set(tags)
        for measure in ['TPM','effective_size_proxy']:
            def group(fn):return [sum(tpm[k][i]*(1 if measure=='TPM' else eff[k]) for k in t if fn(k)) for i in range(len(keys))]
            values={'all':group(lambda k:True),'coding':group(lambda k:names[k][1]=='protein_coding'),'four':group(lambda k:len(tags[k])==1)}
            for code in ('A','B','C','E','BE','BCE','ABE','short','incomplete'):values[code]=group(lambda k:tags[k] in code)
            for x,y in [('B','C'),('BE','C'),('ABE','C'),('four','all'),('BCE','all')]:
                if min(values[y])>0:values[x+'_over_'+y]=[a/b for a,b in zip(values[x],values[y])]
            for key,vals in values.items():
                def subset(ctrl,j=None):return [a for i,a in enumerate(vals) if ('Ctrl' in keys[i])==ctrl and i!=j]
                def ratio(j):return math.exp(mean(map(math.log,subset(False,j)))-mean(map(math.log,subset(True,j))))
                est=['NA']*3
                if min(vals)>0:
                    rr=[ratio(j) for j in range(len(vals))]
                    est=[ratio(None),min(rr),max(rr)]
                s.append([region,measure,key,mean(subset(True)),mean(subset(False)),*est])
    dump(o/'tpm257.tsv','region ensembl topology library TPM eff_len',m)
    dump(o/'fold257.tsv','region measure transcripts ctrl_mean loss_mean geometric_loss_over_ctrl omission_min omission_max',s)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
