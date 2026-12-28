"""Cross-model variant sensitivity and matched GABA-B regulators."""
from pathlib import Path
import csv,gzip,sys
import numpy as np
import activity as act
from pv_transfer import save


def variants(out):
    tx={}
    with gzip.open(next(Path('files/reference_ensembl_r92').glob('*cdna*fa.gz')),'rt') as f:
        keep=False
        for line in f:
            if line.startswith('>'):
                keep='gene_symbol:Kcnj6 ' in line
                if keep:
                    name=line[1:].split('.')[0]
                    tx[name]=''
            elif keep:tx[name]+=line.strip().upper()
    data=list(csv.DictReader(open(Path(__file__).with_name('tails_mapping.tsv')),delimiter='\t'))
    tags={r['transcript'].split('.')[0]:r['label'] for r in data}
    assert sorted(tags)==sorted(tx)
    rows=[]
    for k in [50,75,100,150]:
        for g,seq in sorted(tx.items()):
            other={s[i:i+k] for key,s in tx.items() if key!=g for i in range(len(s)-k+1)}
            z=[i for i in range(len(seq)-k+1) if seq[i:i+k] not in other]
            rows.append([tags[g],k,len(seq)-k+1,len(z),len(z)/(len(seq)-k+1),min(z)+1 if z else 0])
    save(out/'shutoff_windows.tsv','isoform length windows distinct_from_other_transcripts fraction first_1based',rows)
    rows=[]
    for ac in ['158681','158682']:
        path=next(Path('files/geo/GSE'+ac).glob('*TPM_Table.txt.gz'))
        with gzip.open(path,'rt') as f:
            t=csv.reader(f,delimiter='\t')
            names=next(t)[3:]
            val={}
            for r in t:
                g=r[0].split('.')[0]
                if g in tx:
                    assert int(r[1])==len(tx[g])
                    val[tags[g]]=np.array(r[3:],float)
        for group,c,l in [('syn','S_Ctrl_','S_KO_'),('nestin','N_Ctrl_','N_KO_'),('whole','WT_','KO_')]:
            idx=[s.removeprefix('CRTX_') for s in names]
            ctrl=np.array([v.startswith(c) for v in idx])
            loss=np.array([v.startswith(l) for v in idx])
            if not any(loss):continue
            a,b=val['GIRK2a'],val['GIRK2c']
            for metric,z in [('a',a),('c',b),('c/a',b/a),('share',b/(a+b))]:
                def fold(i=-1):
                    q=np.arange(len(z))!=i
                    return np.exp(np.mean(np.log(z[loss&q]))-np.mean(np.log(z[ctrl&q])))
                om=[fold(i) for i in np.flatnonzero(ctrl|loss)]
                rows.append([ac,group,metric,int(sum(ctrl)),int(sum(loss)),z[ctrl].mean(),z[loss].mean(),fold(),min(om),max(om),
                             int((z[loss,None]>z[ctrl][None,:]).sum()),int(sum(ctrl)*sum(loss))])
    save(out/'shutoff_iso.tsv','study model metric ctrl ko mean_ctrl mean_ko fold low high higher pairs',rows)


def regulators(out):
    genes='GNB5 RGS7 RGS7BP RGS6 RGS9 RGS11 KCTD12 KCTD16 KCNJ6 GABBR1 GABBR2 ADORA1'.split()
    act.GENES+=genes
    d,x,arm,flags,multi,state=act.read()
    rows=[]
    for hits in [2,3]:
        ix,w,_=act.matched(d,arm,flags,multi,state,'all',hits,'state')
        for label in ['all','prox','other']:
            use=np.ones(len(ix),bool) if label=='all' else state[ix,2]==(label=='prox')
            j=ix[use]
            for g in genes:
                z=x[g][j]
                y=[np.average((1e6*z/d[j])[arm[j]==a],weights=w[use][arm[j]==a]) for a in range(2)]
                rows.append([hits,label,g,round(w[use].sum()/2),*[int(z[arm[j]==a].sum()) for a in range(2)],*y,y[1]/y[0] if y[0] else 'NA'])
    save(out/'shutoff.tsv','hits group gene weight ctrl_count ko_count ctrl_cpm ko_cpm fold',rows)


if __name__=='__main__':
    variants(Path(sys.argv[1]))
    regulators(Path(sys.argv[1]))
