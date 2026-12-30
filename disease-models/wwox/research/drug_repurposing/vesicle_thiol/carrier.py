"""Resolve gene sums, transcript support, blood sentinels, and family normalization in the same units."""
from mouse_data import *
import json
from features import glist
def data(files):
    f=files/'geo'
    with gzip.open(next((f/'GSE156243').glob('*count_table.txt.gz')),'rt')as h:
        it=csv.reader(h,delimiter='\t');labs=next(it)[1:]
        z=defaultdict(lambda:np.zeros(len(labs)));total=np.zeros(len(labs))
        for r in it:
            v=np.array(r[1:],float);total+=v;z[r[0]]+=v
        yield 'human_W15',labs,{g:v/total*1e6 for g,v in z.items()},{},'cwt','cko'
    ann={}
    with gzip.open(files/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz','rt') as f:
        for l in f:
            if '\ttranscript\t' not in l:continue
            a=dict(re.findall(r'(\w+) "([^"]+)"',l))
            ann[a['transcript_id']+'.'+a['transcript_version']]=a.get('gene_name',a['gene_id']).upper()
    for acc in ('GSE158681','GSE158682'):
        with gzip.open(next((files/'geo'/acc).glob('*TPM_Table.txt.gz')),'rt')as h:
            it=csv.reader(h,delimiter='\t');labs=next(it)[3:]
            z=defaultdict(lambda:np.zeros(len(labs)));tr={}
            for r in it:
                if r[0]in ann:
                    v=np.array(r[3:],float);g=ann[r[0]];z[g]+=v
                    if g in keep:tr[r[0]]=(g,v)
        for group,(a,b)in models.items():
            if ('158681'in acc)==group.endswith('_H'):yield group,labs,z,tr,a,b
    with gzip.open(files/'deepening_downloads/gse215425/GSE215425_processed_data.csv.gz','rt')as h:
        it=csv.reader(h,delimiter='\t');labs=next(it)[2:]
        z=defaultdict(lambda:np.zeros(len(labs)));total=np.zeros(len(labs))
        for r in it:
            v=np.array(r[2:],float);total+=v
            if r[1]:z[r[1].upper()]+=v
        for reg in ('HPC','PFC','CTX','CB'):
            yield 'adult_'+reg,labs,{g:v/total*1e6 for g,v in z.items()},{},reg+'_WT',reg+'_P47T'
keep=set('WWOX PRDX1 PRDX2 PRDX3 SRXN1 SESN2 TXN1 TXN TXNRD1 TXNIP GLRX3 SLC25A39 SLC25A40 AFG3L2 GSS GSR GPX1 GPX4 SLC6A1 GAD1 GAD2 SLC32A1 ATP6V1A ATP6V0A1'.split())
blood='HBA-A1 HBA-A2 HBB-BS HBB-BT SLC4A1 KLF1 ALAS2 AHSP GYPA EPB42 ERMAP'.split()
def main(files,cache):
    tx={r['transcript']:r for r in tsv('path_inventory.tsv') if r['species']=='mouse'}
    kts=[];out=[];intr=[];coverage=[];source=[]
    for group,labs,z,tr,a,b in data(files):
        c,k=[[i for i,n in enumerate(labs)if n.startswith(p)]for p in (a,b)]
        sel=c+k
        assert min(len(c),len(k))>1
        sex=np.array([labs[i].split('_')[-1][0]if group.startswith('adult') else 'all' for i in sel])
        arm=np.array([int(i in k)for i in sel])
        def effect(y):
            def calc(i):
                ok=np.arange(len(y))!=i
                return 2**np.mean([y[(arm==1)&(sex==s)&ok].mean()-y[(arm==0)&(sex==s)&ok].mean() for s in np.unique(sex)])
            v=[calc(i)for i in range(len(y)) if ((arm==arm[i])&(sex==sex[i])).sum()>1]
            return calc(-1),min(v),max(v)
        def pair(x):
            return effect(np.log2(x[sel])) if min(x[sel])>0 else [None]*3
        carriers=sorted(g for g in z if re.fullmatch('SLC25A[0-9]+',g) and g not in ['SLC25A39','SLC25A40'] and min(z[g][sel])>=1)
        med=np.median([np.log2(z[g][sel])for g in carriers],axis=0)
        ref=[g for g in blood if g in z and max(z[g][sel])>0]
        if ref and tr:
            for i in sel:
                intr.append([group,labs[i],','.join(ref),sum(z[g][i]for g in ref),z['PRDX2'][i],z['SRXN1'][i],z['GFAP'][i],z['SLC25A39'][i]])
        coverage.append([group,len(c),len(k),','.join(carriers),','.join([str((s,int(t),int(((sex==s)&(arm==t)).sum())))for s in np.unique(sex)for t in range(2)])])
        for g in sorted(keep):
            if g not in z:continue
            types={'all':z[g]}
            if tr:
                recs=[(n,v)for n,(gene,v)in tr.items()if gene==g]
                full=[n for n,v in recs if n in tx and tx[n]['complete_model']=='1']
                for n,v in recs:
                    assert n in tx,(n,g)
                    r=tx[n]
                    kts.append([group,g,n,r['kind'],r['complete_model'],r['residues'],v[c].mean(),v[k].mean(),*pair(v)])
                if full:
                    types['complete']=sum(v for n,v in recs if n in full)
                    types['maxlen']=sum(v for n,v in recs if n in full and int(tx[n]['residues'])==max(int(tx[p]['residues']) for p in full))
            for key,x in types.items():
                rel=effect(np.log2(x[sel])-med) if min(x[sel])>0 and g=='SLC25A39' else [None]*3
                out.append([group,g,key,x[c].mean(),x[k].mean(),*pair(x),*rel])
    write('carrier_context','group gene path ctrl_mean ko_mean fold loo_low loo_high vs_carriers low high',out)
    write('carrier_reference','group n_ctrl n_ko denominator sex_arm_n',coverage)
    write('path_usage','group gene transcript kind complete residues ctrl_mean ko_mean fold loo_low loo_high',kts)
    write('blood','group library sentinels sum PRDX2 SRXN1 GFAP SLC25A39',intr)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
