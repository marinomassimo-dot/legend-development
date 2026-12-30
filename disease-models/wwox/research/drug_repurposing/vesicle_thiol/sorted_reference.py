"""Summarize published sorted-fraction coefficients. Keep region, comparisons and assay distinct."""
from tools_vt import *
from collections import defaultdict, Counter
from statistics import median
import math
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'presynaptic_nad_20261229'))
from fraction_tables import book
from native import markers
more=set('GAD1 GAD2 SLC32A1 SLC17A7 SLC17A6 SLC17A8 SLC6A1 SLC6A11 SH3GL1 SYNJ2 BIN1 SNAP91 GAK SLC30A3 CLCN3 CLCN4 CLCN5 AP3D1 AP3B2 AP3M2 DMXL1 DMXL2 WDR7 ROGDI TBC1D24 TMEM199 VMA21 ATP6AP1L ATP6V0C ATP6V0D1 TCIRG1 SV2A SV2B SV2C SYN1 RIMS1 VAMP2 SYNPR SYT1 SYT2 SYT7 SLC6A8 SLC1A1 SLC7A11 NNT GSTP1 GSTP2 SOD1 SOD2 GLUD1 G6PDX IDH1 IDH2 NADK PFKP PGAM1 ALDOC TPI1 ENO2 GPI1 PKM CAMK2A GLUL GOT1 GLRX3 TXN2 TXNRD2 PARK7 PRDX5 PRDX6 GLO1 SLC25A39 SLC25A40 NPTN ATP2B2 CASK STXBP1 CHL1 RAB5A CACNA1A ATP1A1'.split())
def number(x):
    try:
        v=float(x)
        if math.isfinite(v):return v
    except (ValueError,TypeError):pass
    return None

def main(cache):
    rows_out=[];meta=[];inventory=[];frame=defaultdict(list)
    for num in (2,4,5):
        fn=cache/f'mmc{num}.xlsx'
        meta.append([fn.name,sha(fn)])
        for j,t,rows in book(cache,fn.name):
            if num==2 and j:continue
            if num==5 and not j:blocks=['EFG','HIJ','KLM','NOP','QRS','TUV','WXY',['Z','AA','AB'],['AC','AD','AE'],['AF','AG','AH']]
            elif num==5:blocks=['DEJULM']
            elif num==4 and j:blocks=['CDIXKL']
            elif num==4:blocks=['CDE','FGH','IJK']
            else:blocks=['DEF','GHI','JKL','MNO','PQR','STU','VWX']
            seen=set()
            for i,v in rows.items():
                if i==1:continue
                g=v.get('C' if num==5 else 'B','').split(' ')[0].upper()
                if not g:continue
                for block in blocks:
                    b=[v.get(col,'') for col in block]
                    if ('-vs-' not in b[0] and ' vs ' not in b[0]) or number(b[1]) is None:continue
                    record=(g,v.get('A',''),*b)
                    if record in seen:continue
                    seen.add(record)
                    frame[num,j+1,b[0]].append((g,number(b[1])))
                    if g in markers|more or g.startswith('ATP6V'):
                        values=[number(s) if number(s)!=None else s for s in b[1:]]
                        rows_out.append([num,j+1,i,g,v.get('A'),b[0],*values,*([None]*3 if len(block)==3 else [])])
            inventory.append([num,j+1,t,len(rows)-1,len(seen),','.join('/'.join(rows[1].get(c,'-') for c in b)for b in blocks)])
    meta.append(['SampleAnnotation.xlsx',sha(cache/'SampleAnnotation.xlsx')])
    support=[]
    for j,t,d in book(cache,'SampleAnnotation.xlsx'):
        if j not in (2,4):continue
        samples=defaultdict(set);reps=defaultdict(set)
        for i,v in d.items():
            if i==1:continue
            k=tuple(v[a] for a in ('CD' if j==2 else 'GFC'))
            samples[k].add(v['A'])
            reps[k].add(v['B'])
        for k,runs in sorted(samples.items()):support.append((t,'_'.join(k),len(runs),len(reps[k])))
    write('sorted_inputs','source sha256',meta)
    write('sorted_units','series group files distinct_replicate_labels',support)
    write('sorted_inventory','table sheet tab rows contrasts column_names',inventory)
    write('sorted_panel','table sheet row symbol protein contrast log2FC adjusted_p_as_in_source FC_filtered_adj_if_separate missing imputed',rows_out)
    modules={'V0':'ATP6V0A1 ATP6V0B ATP6V0C ATP6V0D1 ATP6V0E1',
    'V1':'ATP6V1A ATP6V1B2 ATP6V1C1 ATP6V1D ATP6V1E1 ATP6V1F ATP6V1G1 ATP6V1G2 ATP6V1H',
    'vesicle':'SV2A SYP VAMP2 SYN1 SYT1','release':'SNAP25 STX1A STX1B STXBP1 NSF',
    'redox':'GSR GSS GPX1 TXN TXNRD1 GLRX PRDX1 PRDX2 GCLC GCLM',
    'sorting':'SYNJ1 SH3GL2 DNAJC6 HSPA8 CLTC','V1A':'ATP6V1A','WWOX':'WWOX'}
    results=[]
    for k,data in frame.items():
        by_gene=defaultdict(set)
        for g,v in data:by_gene[g].add(round(v,8))
        for module,targets in modules.items():
            keep=[g for g in targets.split() if len(by_gene[g])==1]
            y=[next(iter(by_gene[g]))for g in keep]
            results.append([*k,module,len(keep),len(targets.split()),median(y) if y else None,','.join(keep)])
    write('sorted_medians','table sheet contrast panel detected target_n median_log2FC detected_labels',results)
if __name__=='__main__':main(Path(sys.argv[1]))
