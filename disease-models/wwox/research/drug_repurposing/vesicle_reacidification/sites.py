"""Conservation and detection limits. Do not infer native modification or occupancy from peptide coverage."""
from iso import *
from miniatures import get
from mixture import read
def main(cache):
    rows=[];obs=[];cov=[];paths={}
    for sp in ('human','mouse'):
        for t,b in json.loads((cache/(sp+'.json')).read_text()).items():
            if b['g']!='ATP6V1A' or not b.get('complete'):continue
            u=aa(b['cds'])
            for k in (254,277,532):
                assert u[k-1]=='C'
                rows.append([sp,t,len(u),k,u[k-6:k+5]])
            if sp=='mouse':paths[t]=u.replace('I','L')
    assert len(rows)==9
    save('cysteines.tsv','species transcript residues site window',rows)
    for info in read('protein_coverage.tsv'):
        z=int(info['set'])
        f=cache/('Set%d-Fr-plus-human-database.xlsx'%z)
        assert digest(f)==info['sha256']
        sites=defaultdict(set);prot=None;count=0
        for i,row in get(f,'Proteins',1048576):
            def col(c):return row.get(c+str(i),'')
            if i==1:
                assert col('D')=='Accession'
                continue
            if col('A'):
                prot=col('D')
                continue
            if col('B')=='Checked' or '.' not in col('D'):continue
            pp=col('D').upper().split('.')[1].replace('I','L')
            if len(pp)<4:continue
            count+=1
            if len(pp)<7 or prot!='P50516':continue
            for k in (254,277,532):
                loc=[path.index(pp)+1 for path in paths.values()if path.count(pp)==1]
                if len(loc)==len(paths) and len(set(loc))==1 and loc[0]<=k<loc[0]+len(pp):
                    sites[k].add(pp)
                    obs.append([z,i,k,loc[0],len(pp),col('C'),col('H')])
        assert count==int(info['rows'])
        for k in (254,277,532):cov.append([z,k,len(sites[k])])
    save('cysteine_support.tsv','set row site start length confidence q',obs)
    save('cysteine_counts.tsv','set site distinct_peptides',cov)
if __name__=='__main__':main(Path(sys.argv[1]))
