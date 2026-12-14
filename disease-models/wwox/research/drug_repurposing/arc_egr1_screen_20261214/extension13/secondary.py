"""Orthogonal observations, never substituted for mRNA or a functional test."""
from pathlib import Path
import sys
import hashlib
import numpy as np
from compare import tab,screen,file,files
from xl import extract


def run(out):
    file('GSE216991_read_count.xlsx')
    meta={r[0]:r[1:] for r in tab('GSE216991_series*gz') if r and r[0] in ('!Sample_title','!Sample_geo_accession')}
    byid={title.split(' [')[0]:gsm for title,gsm in zip(meta['!Sample_title'],meta['!Sample_geo_accession'],strict=True)}
    wanted={'Pravastatin sodium','Pioglitazone','Alfacalcidol','Pioglitazone HCl','Biotin (Vitamin B7)','Disulfiram','Carvedilol'}
    targets,controls,positive=[],{},{}
    for i in (1,2,5):
        it=extract('GSE216991',i)
        h=next(it)
        markers=['hsa-miR-132-3p','hsa-miR-212-3p','hsa-miR-124-3p']
        cols=[next(k for k,v in h.items() if v==m) for m in markers]
        for r in it:
            sample,drug=r['A'],r['B']
            batch=sample.split('-')[0]
            if drug not in wanted and not drug.startswith(('nc-DMSO','pc-Forskolin')): continue
            vals=np.array([float(r[k]) for k in cols])
            total=float(r['C'])
            y=np.log2(1+vals*1e6/total)
            if drug in wanted:
                targets.append((batch,sample,drug,vals,total,y))
            else:
                group=controls if drug.startswith('nc-DMSO') else positive
                group.setdefault(batch,[]).append(y)
    assert len(targets)==7 and {r[2] for r in targets}==wanted
    data=[]
    for batch,sample,drug,vals,total,y in targets:
        b=np.array(controls[batch])
        pos=np.array(positive[batch])
        for j,g in enumerate(markers):
            ref=np.median(b[:,j])
            data.append(dict(compound=drug,gsm=byid[sample],sample=sample,miRNA=g,count=int(vals[j]),total=int(total),
                             vehicle_n=len(b),positive_n=len(pos),delta=y[j]-ref,vehicle_min=b[:,j].min()-ref,
                             vehicle_max=b[:,j].max()-ref,forskolin_median=np.median(pos[:,j])-ref))
    out.mkdir(exist_ok=True,parents=True)
    screen.write(out,'miRNA',data)
    it=tab('GSE298070_normalized.txt.gz')
    h=next(it)
    bkeys={i:[s.strip() for s in e.split(',')] for i,e in enumerate(h) if i>=7}
    genes=[]
    for r in it:
        if not r or not r[0].startswith('GENE_'):continue
        for region in ('AMY','HIP','PFC'):
            def values(condition):
                return np.array([float(r[i]) for i,(part,treatment,animal) in bkeys.items()
                                 if part==region and treatment==condition and r[i] not in ('','null')])
            v=values('normal')
            t=values('high')
            if not len(v) or not len(t):continue
            genes.append(dict(GEO='GSE298070',region=region,gene=r[3],n_normal=len(v),n_high=len(t),
                              log2_normalized_difference=np.mean(np.log2(t))-np.mean(np.log2(v))))
    screen.write(out,'biotin',genes)
    (out/'secondary.sha256').write_text(''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.name+'\n' for f in sorted(files)))


if __name__=='__main__':
    run(Path(sys.argv[1]))
