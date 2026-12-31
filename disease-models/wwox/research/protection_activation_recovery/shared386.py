"""Mouse release 92, Unc13a shared segments and predicted counts. Run GTF OUT with 385 inputs."""
from synapsin385 import *
from collections import defaultdict
import hashlib
def main(ref,out):
    assert hashlib.sha256(ref.read_bytes()).hexdigest()=='2d60a8dd1ce98c88dbd4419f40044ecd55f0faa644d2da233683f827641d4b6b'
    seq=defaultdict(set);allx=defaultdict(set)
    with gzip.open(ref,'rt')as f:
        for l in f:
            if 'gene_name "Unc13a";'not in l:continue
            u=l.split('\t')
            if u[2]not in ('exon','CDS'):continue
            t=re.search('transcript_id "([^"]+)',u[8])[1]
            (allx if u[2]=='exon'else seq)[t].update(range(int(u[3]),int(u[4])+1))
    a,b='ENSMUST00000030170','ENSMUST00000177517'
    core=seq[a]&seq[b]
    assert len(seq[a])==5136 and len(seq[b])==5193
    rows=[];totals=[]
    for study,c,data in design(pinned()[1],genes):
        cols={k:v for k,(g,kind,e,v)in data.items() if g=='UNC13A'}
        assert set(cols)<=set(allx) and {a,b}<=set(cols)
        for t,y in cols.items():
            rows.append([study,t,data[t][1],len(seq[t]),len(core),len(seq[t]&core),len(allx[t]&core),len(seq[t]-core),y[c].mean(),y[~c].mean()])
        for name,val in [('A_over_B',cols[a]/cols[b]),('A_share',cols[a]/(cols[a]+cols[b])),('AplusB',cols[a]+cols[b]),('all_exons_core_fraction',sum(len(allx[t]&core)*y for t,y in cols.items())/len(core)),('A_unique_nt',sum(len(allx[t]&(seq[a]-core))*y for t,y in cols.items())/max(len(seq[a]-core),1)),('B_unique_nt',sum(len(allx[t]&(seq[b]-core))*y for t,y in cols.items())/max(len(seq[b]-core),1))]:
            if name=='A_unique_nt' and not seq[a]-core:continue
            totals.append([study,name,val[c].mean(),val[~c].mean(),*summary(val,c)])
    dump(out/'shared386.tsv','study transcript type CDS core CDS_over_core exon_over_core own_cds ctrl_tpm ko_tpm',rows)
    dump(out/'estimated386.tsv','study metric ctrl_mean ko_mean fold omission_low omission_high',totals)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
