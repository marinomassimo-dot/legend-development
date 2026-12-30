"""Reconcile OxiMouse tables against dashboard by site and tissue. Descriptive only."""
from tools_vt import *
import re
from collections import Counter, defaultdict
from statistics import median,mean
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'presynaptic_nad_20261229'))
from fraction_tables import book
markers=set('WWOX ATP6V1A ATP6V0A1 ATP6V1B2 ATP6V1D ATP6V1E1 ATP6V1G2 ATP6V1G1 ATP6AP1 ATP6AP2 GAD1 GAD2 SLC32A1 SLC17A7 ATP1A3 ATP1A2 SYP SYNJ1 DNM1 SH3GL2 DNAJC6 HSPA8 CLTC CLTA CLTB NSF SNAP25 VAMP2 STX1A STX1B CTBP1 RAB3A SYT2 SYT1 SLC6A1 SLC12A5 SLC4A4 FXYD1 SLC1A2 CKB PGK1 HK1 GAPDH ALDOA GSHR GSR GSS GPX1 TXN1 TXN TXNRD1 GLRX GLRX2 PRDX1 PRDX2 GCLC GCLM'.split())
def analyze(cache):
    sources=[]; matches=[]; data=[]; pops=[]; summary=[]; lookup={};panel=[]
    fn=cache/'site_all.csv'
    with fn.open(encoding='utf-8-sig')as f:
        for i,r in enumerate(csv.DictReader(f),2):
            uid=r['site'].split('|')[1]
            assert r['Uniprot'] in ('NA',uid)
            key=(uid,int(r['site'].split('_')[-1]))
            assert key not in lookup,key
            lookup[key]=(i,r)
    sources.append([fn.name,sha(fn),len(lookup)])
    for age in ['young','old']:
        fn=cache/('All_'+age+'_sites.xlsx')
        seen=set(); tissues=['bat','brain','epi','heart','kidney','liver','lung','skm','spleen','subQ']
        nr=0
        for j,t,rows in book(cache,fn.name):
            if j>2:continue
            print(t,len(rows),flush=True)
            assert rows[1]['G' if j<2 else 'H']=='Brain'
            nr+=len(rows)-1
            high=j==0
            c=Counter()
            for row,vals in rows.items():
                if row==1 or not vals.get('A'):continue
                try:key=(vals['A'],int(vals['C']))
                except (ValueError,TypeError):
                    if vals.get('B','').upper() in markers:panel.append([age,j+1,row,vals.get('B'),vals.get('A'),vals.get('C'),vals.get('D'),vals.get('E'),vals.get('H')])
                    c['multi']+=1
                    continue
                gene=vals.get('B','-').upper()
                keep=gene in markers or gene.startswith('ATP6V')
                if keep:panel.append([age,j+1,row,gene,*key,vals.get('D'),vals.get('E'),vals.get('G')])
                if high:
                    assert key not in seen;seen.add(key)
                if vals.get('G','NA')=='NA':continue
                c['brain']+=1
                if key not in lookup:c['missing']+=1;continue
                i,r=lookup[key]
                if r['oxi_percent_brain.'+age]=='NA':c['brain_na']+=1;continue
                report=vals['G'].replace(' ','').split('±')
                est,err=[float(r[m+'brain.'+age]) for m in ['oxi_percent_','se_']]
                if len(report)!=2: c['noSEM']+=1;continue
                ok=abs(est-float(report[0]))<=.005001 and abs(err-float(report[1]))<=.005001
                c['agree' if ok else 'mismatch']+=1
                if not high:continue
                if not ok:continue
                pops.append((age,key,gene,est,err))
                if not keep:continue
                data.append([age,row,i,gene,*key,vals.get('D'),vals.get('E'),r['sequence_brain.'+age],est,err])
                if gene=='ATP6V1A':
                    for tissue in tissues:
                        v=r['oxi_percent_'+tissue+'.'+age]
                        matches.append([age,gene,key[1],tissue,v,r['se_'+tissue+'.'+age],vals.get(chr(ord('F')+tissues.index(tissue)))])
            summary.append([age,j+1,len(rows)-1,*[c[k] for k in ('multi','brain','missing','brain_na','noSEM','mismatch','agree')]])
        sources.append([fn.name,sha(fn),nr])
    write('reference_meta','file sha256 records_inc_repeated_sheets',sources)
    write('redox_overlap','age sheet rows noninteger brain missing_key unavailable_brain missing_error mismatch agree',summary)
    write('redox_panel','age sheet row gene uniprot site modscore motif brain_percent_se',panel)
    write('redox_checked','age xlsx_row dashboard_row gene uniprot site modscore motif peptide brain_percent se',data)
    write('v1a_tissues','age gene site tissue mean_pct se workbook',matches)
    stats=[]
    for a,_,_,g,u,p,*_,v,e in data:
        if g!='ATP6V1A':continue
        for label in ['all','pump']:
            vals=[r[3] for r in pops if r[0]==a and (label=='all' or r[2].startswith('ATP6V'))]
            stats.append([a,g,p,v,e,label,len(vals),median(vals),sum(s<=v for s in vals)])
    write('v1a_placement','age gene site percent se among n median at_or_below',stats)
if __name__=='__main__':analyze(Path(sys.argv[1]))
