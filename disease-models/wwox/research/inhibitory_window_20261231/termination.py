"""Public UCSC genome mm10, GENCODE VM25, RefSeq curated snapshot. Use only interval and annotations."""
from bulk import save,gm
import re,sys,gzip,json,hashlib,csv
import numpy as np
from pathlib import Path
from collections import defaultdict
def run(folder,out):
    d=json.loads((folder/'dna2.json').read_text())
    assert (d['genome'],d['chrom'],d['start'],d['end'])==('mm10','chr6',115274000,115277000)
    dna=d['dna'].upper()
    rows=[]
    for end in (375,385,389,1088,1091,2559):
        before=dna[end-50:end];after=dna[end:end+30]
        test=lambda x:max([len(k)for k in re.findall('A+',x)]+[0])
        signals=[i-50 for i in range(45) if before[i:i+6] in ('AATAAA','ATTAAA')]
        rows.append([end+d['start'],before[-20:].count('A'),after[:20].count('A'),test(before[-20:]),test(after[:20]),','.join(map(str,signals))or '-'])
    save(out/'priming.tsv','last_base up20_A down20_A up20_longest down20_longest signal_starts_zero_relative',rows)
    ann=[]
    for f in ['ncbiRefSeqCurated','wgEncodeGencodePolyaVM25']:
        with gzip.open(folder/(f+'.txt.gz'),'rt') as h:
            for line in h:
                v=line.strip().split('\t')
                if v[2:4]==['chr6','+'] and int(v[4])<115282800 and int(v[5])>115274000:
                    ann.append([f,v[1],v[12],int(v[4])+1,v[5],v[7] if v[12]=='Syn2' else '-'])
    save(out/'tracks.tsv','track key class start end coding_end',ann)
    samples=list(csv.DictReader((out/'specific.tsv').open(),delimiter='\t'))
    keys={r['model']:r['biotype']for r in csv.DictReader((out/'models.tsv').open(),delimiter='\t')}
    m=defaultdict(lambda:defaultdict(float))
    for r in samples:
        k=r['transcript'];v=float(r['tpm']);s=r['sample']
        if r['gene']=='CPLX2':m[s]['ref']+=v
        if r['gene']!='SYN2':continue
        if keys[k]=='protein_coding':m[s]['coding']+=v
        if k=='ENSMUST00000204617.2':m[s]['alternate']+=v
        if k=='ENSMUST00000203768.2':m[s]['nested']+=v
        m[s]['all']+=v
    rows=[]
    for c,k in [('S_Ctrl_','S_KO_'),('N_Ctrl_','N_KO_'),('WT_','KO_'),('CRTX_S_Ctrl_','CRTX_S_KO_')]:
        for sel in ['coding','coding alternate','coding alternate nested','all']:
            a,b=[np.array([sum(v[j] for j in sel.split())/v['ref']for s,v in m.items() if s.startswith(t)])for t in (c,k)]
            omit=[gm(np.delete(b,i))/gm(a) for i in range(len(b))]+[gm(b)/gm(np.delete(a,i)) for i in range(len(a))]
            rows.append([k,sel.replace(' ','+'),*np.round([gm(b)/gm(a),min(omit),max(omit)],6)])
    save(out/'reassign.tsv','label set relative_to_Cplx2 low high',rows)
    print(hashlib.sha256(dna.encode()).hexdigest())
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
