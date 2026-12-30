"""Sensitivity to transcript competition. No cross-panel absolute TPM use."""
from splice import tab,Path,sys,np,fc,pairs,primary,csv,genes
import re,json
def annotation(root):
    tx={}
    for line in (root/'panel.fa').open():
        if line.startswith('>'):
            meta=dict(re.findall(r' (gene_symbol|transcript_biotype):([^ ]+)',line.strip()))
            g=meta.get('gene_symbol')
            if g in genes:
                key=line.split()[0][1:]
                assert key not in tx
                tx[key]=(g,meta['transcript_biotype']=='protein_coding')
    return tx
def main(root,out,configs=('raw','crop','short','long','both')):
    tx=annotation(root)
    names=sorted({g for g,_ in tx.values()})
    contrasts=[];abundance=[];qc=[]
    for config in configs:
        v={g:np.zeros((2,2,6)) for g in names}
        for i in range(6):
            run='SRR1245354'+str(i)
            where=root/run/config
            assert (where/'valid').is_file()
            meta=json.loads((where/'run_info.json').read_text())
            n=meta['n_processed']
            included=set()
            for row in csv.DictReader((where/'abundance.tsv').open(),delimiter='\t'):
                k=row['target_id']
                if k not in tx:continue
                g,cds=tx[k]
                included.add(k)
                v[g][:1+int(cds),:,i]+=[float(row['est_counts'])*1e6/n,float(row['tpm'])]
            qc.append([run,config,n,meta['n_pseudoaligned'],len(included),len(tx)])
            assert set(tx)==included
        for j,label in enumerate(('all','coding')):
            for m,metric in enumerate(('cpm','tpm')):
                values={g:v[g][j,m] for g in names}
                for g,t in values.items():
                    if metric=='cpm':abundance.append([config,label,g,*t,*fc(t)])
                for g,h in pairs+[(g,'SYN1+SNAP25+SYT1') for g in primary]:
                    if not all(s in values and np.min(values[s])>0 for s in [g]+h.split('+')):continue
                    r=values[g]/np.exp(np.log([values[t] for t in h.split('+')]).mean(0))
                    contrasts.append([config,label,metric,g,h,*r,*fc(r)])
    head=' C1 C2 K1 K2 K3 K4 fold omit_lo omit_hi'
    tab(out/'quant_qc.tsv','library setting reads assigned included panel',qc)
    tab(out/'quant_genes.tsv','setting type gene'+head,abundance)
    tab(out/'quant_contrasts.tsv','setting type metric numerator reference'+head,contrasts)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
