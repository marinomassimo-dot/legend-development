"""Public aggregate RNA only. Run subunit339.py GEO_DIRECTORY OUT."""
import csv,math,sys,hashlib,gzip
from pathlib import Path
src=Path(__file__).parent
def run(folder,out):
    human=folder/'GSE156243_CWT_2_CKO_4_Salmon_gene_count_table.txt.gz'
    assert hashlib.sha256(human.read_bytes()).hexdigest()=='54259fc10f09567f1cb315bf897976aa7f3e41fd6fa4c1a5481e78bbec4c61f1'
    def read(base):return list(csv.DictReader((src/base).open(),delimiter='\t'))
    def dump(name,keys,rows):
        with open(out/name,'w')as f:
            w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(keys.split())
            for row in rows:w.writerow([format(z,'.8g')if isinstance(z,float)else z for z in row])
    with gzip.open(human,'rt')as f:
        table=list(csv.DictReader(f,delimiter='\t'))
    rows=[]
    for g in ['GABRA1','GABRA2','GABRG2','SLC12A5']:
        t,=[r for r in table if r['gene']==g]
        for k in ['cwt','cko']:
            v=[float(val)for col,val in t.items()if col.startswith(k)]
            assert len(v)==(2 if k=='cwt'else 4)
            rows.append([g,k,len(v),sum(v),sum(y>0 for y in v),max(v)])
    dump('human339.tsv','gene arm libraries estimated_total positive maximum',rows)
    def contrast(t):
        def gm(g):
            a=[math.log(float(y['GABRA2'])/float(y['GABRA1']))for y in t if y['group']==g]
            return sum(a)/len(a)
        return math.exp(gm('loss')-gm('control'))
    rows=[]
    libs=read('libraries305.tsv')
    for s in sorted(set(t['study']for t in libs)):
        v=[t for t in libs if t['study']==s];e=[contrast(v[:i]+v[i+1:]) for i in range(len(v))]
        rows.append([s,'coding_replay',len(v),contrast(v),min(e),max(e)])
    for r in read('transfer305.tsv'):
        if r['target']=='GABRA2'and r['denominator']=='GABRA1'and r['ratio']!='NA':
            rows.append([r['study'],r['region_or_method'],int(r['controls'])+int(r['mutants']),float(r['ratio']),float(r['omit_min']),float(r['omit_max'])])
    for method in ('ratio','pooled_ratio'):
        v=[float(r['GABRA2'])/float(r['GABRA1'])for r in read('anchors338.tsv')if r['estimator']==method]
        assert len(v)==6
        rows.append(['GSE158684',method,'NA','NA',min(v),max(v)])
    dump('subunit339.tsv','study preparation libraries fold low high',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
