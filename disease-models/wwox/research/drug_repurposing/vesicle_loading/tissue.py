"""Public bulk RNA. No cell-frequency or protein inference."""
import gzip,sys,re
from collections import Counter,defaultdict
from common import *
from panels import *
if '--routes' in sys.argv:
    from resources import extra
    genes=sorted(set(genes+extra))
    prefix='routes_'
else:prefix=''
if '--assembly' in sys.argv:
    from assembly import new
    genes=sorted(set(genes+new))
    prefix='assembly_'
root=Path(sys.argv[1])
aliases={'ATP6V0E1':'Atp6v0e','ATP5F1A':'Atp5a1','ATP5F1B':'Atp5b','CKMT1A':'Ckmt1','CKMT1B':'Ckmt1'}
files=[]
def op(p):
    files.append([str(p.relative_to(root)),digest(p)])
    return gzip.open(p,'rt')
ok={}; cds=Counter()
with op(root/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz') as f:
    for line in f:
        if ('\ttranscript\t' not in line and '\tCDS\t' not in line) or 'gene_name "' not in line:continue
        g=line.split('gene_name "',1)[1].split('"')[0]
        if g not in genes:continue
        r=line.split('\t'); a=dict(re.findall(r'(\w+) "([^"]+)"',r[-1]))
        t=a['transcript_id']+'.'+a['transcript_version']
        if r[2]=='CDS':cds[t]+=int(r[4])-int(r[3])+1
        elif a['transcript_biotype']=='protein_coding' and not any(k in line for k in ('cds_start_NF','cds_end_NF')):ok[t]=g
ok={t:g for t,g in ok.items() if cds[t]>0}
save(prefix+'annotation.tsv','gene transcript cds_nt',[[g,t,cds[t]] for t,g in sorted(ok.items())])
table=[]; raw=[]; balance=[]
for acc,off,arms in [
 ('GSE158681',3,[('Syn_H','S_Ctrl_','S_KO_'),('Nestin_H','N_Ctrl_','N_KO_'),('global_H','WT_','KO_')]),
 ('GSE158682',3,[('Syn_C','CRTX_S_Ctrl_','CRTX_S_KO_')]),
 ('GSE156243',1,[('Org','cwt','cko')])]:
    path=next((root/'geo'/acc).glob('*TPM_Table.txt.gz' if off==3 else '*Salmon_gene_count_table.txt.gz'))
    with op(path) as f:
        it=csv.reader(f,delimiter='\t');names=next(it)[off:]
        vals=defaultdict(lambda:np.zeros(len(names)))
        total=np.zeros(len(names))
        for row in it:
            g=ok.get(row[0]) if off==3 else aliases.get(row[0],row[0].capitalize())
            if off==3 and not g:continue
            y=np.array(row[off:],float)
            total+=y
            if g in genes:
                vals[g]+=y
                if off==3 and g in ('Gad1','Gad2') and cds[row[0]]>=1500: vals[g+'long']+=y
    if off==1:
        for g in vals:vals[g]*=1e6/total
    for panel,gs in panels.items():
        found=[g for g in gs.split() if g in vals]
        balance.append([acc,panel,','.join(found),','.join(g for g in gs.split() if g not in vals) or '-'])
        if found:vals[panel]=sum(vals[g] for g in found)
    vals['unit']=np.ones(len(names))
    for label,con,ko in arms:
        def ix(prefix):return [i for i,n in enumerate(names) if n.startswith(prefix)]
        c,k=ix(con),ix(ko)
        assert min(len(c),len(k))>=2
        for g in sorted(vals):
            if g=='unit':continue
            raw.extend([label,names[j],g,vals[g][j]] for j in c+k)
            for ref in ('unit','sv','neuron','gad','Gad1long','Gad2long','Gad2','Gad1','Slc32a1','endo'):
                if ref==g or ref not in vals or min(vals[ref][c+k])<=0:continue
                a,b=(vals[g][j]/vals[ref][j] for j in (c,k))
                if min(a.mean(),b.mean())<=0:continue
                loo=[np.delete(b,i).mean()/a.mean() for i in range(len(b))]
                loo+=[b.mean()/np.delete(a,i).mean() for i in range(len(a)) if sum(np.delete(a,i))>0]
                table.append([label,g,ref,len(c),len(k),a.mean(),b.mean(),b.mean()/a.mean(),min(loo),max(loo),len(loo)])
if prefix!='assembly_':save(prefix+'tissue.tsv','region gene ref n_ctrl n_loss ctrl loss fold omit_min omit_max n_omit',table)
save(prefix+'measurements.tsv','region library gene value',raw)
save(prefix+'panels.tsv','accession panel used omitted',balance)
save(prefix+'inputs.tsv','file sha256',files)
