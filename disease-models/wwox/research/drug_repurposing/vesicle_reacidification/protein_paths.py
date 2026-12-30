"""Public mouse SV-enriched protein groups. Check identifiable paths without assigning WWOX effects."""
from iso import *
from miniatures import get
def main(cache):
    paths={k:aa(b['cds']) for k,b in panel(cache,'mouse').items()}
    assert len(paths)==4
    x={i['transcript']:i for i in csv.DictReader(open('a1_paths.tsv'),delimiter='\t')}
    c=paths['ENSMUST00000044721.12'];n=paths['ENSMUST00000103110.9']
    assert n.replace('AELHHQQ','')==c.replace('PTEDEV','')==paths['ENSMUST00000092663.3']
    other=c[:141]+'AELHHQQ'+c[141:]
    assert other.replace('PTEDEV','')==n
    x['NplusCplus_sensitivity']={'C':'C','N':'extended'}
    reasons=[]
    for k,p in paths.items():
        dig=re.split('(?<=[RK])(?!P)',p)
        for t in dig:
            if 'PTEDEV'in t or 'EEFDF'in t or 'AELHHQQ'in t:
                reasons.append([k,x[k]['N'],x[k]['C'],'N' if 'AELHHQQ'in t else 'C',len(t)])
    save('a1_segment_lengths.tsv','path N C segment tryptic_length',reasons)
    proteins='Atp6v0a1 Atp6v0a2 Atp6v0d1 Atp6v0c Atp6v1a Atp6v1b2 Atp6v1e1 Atp6v1g2 Wdr7 ROGDI Dmxl2 Dmxl1 Hspa8 Dnajc6 Synj1 Chl1 Ap3b2 Ap3m2 Ap2m1 Slc32a1 Slc17a7 Syp Syt1 Syt2 Gad1 Gad2 Pkm Pgk1 Ckb'.upper().split()
    paths['NplusCplus_sensitivity']=other
    pro=[];ev=[];scan=[]
    for z in [1,2]:
        f=cache/('Set%d-Fr-plus-human-database.xlsx'%z)
        prot=None;pep=set();lens=[];sites=set();aa_seen=set()
        for i,r in get(f,'Proteins',1048576):
            def col(c):return r.get(c+str(i),'')
            if i==1:
                assert col('D')=='Accession' and col('L')=='# Unique Peptides'
                continue
            if col('A'):
                hit=re.search(' GN=(\\S+)',col('E'))
                prot=hit[1].upper() if hit else ''
                if prot in proteins:
                    pro.append([z,i,prot,col('D'),col('B'),col('C'),col('I'),col('J'),col('L'),col('M')])
                continue
            if col('B')=='Checked' or '.' not in col('D'):continue
            pp=col('D').upper().split('.')[1].replace('I','L')
            if len(pp)<4:continue
            pep.add(pp);lens.append(len(pp))
            if prot=='ATP6V0A1':
                ix=[k for k,p in paths.items()if pp in p.replace('I','L')]
                ev.append([z,i,col('C'),col('H'),col('I'),col('J'),len(pp),len(ix),','.join(ix)])
                aa_seen.add(pp)
        for pp in pep:
            if len(pp)>=7:
                ix=[k for k,p in paths.items()if pp in p.replace('I','L')]
                if ix and len(ix)<len(paths):
                    sites.add((pp,tuple(ix)))
        scan.append([z,digest(f),len(lens),len(pep),max(lens),sum(l>=57 for l in lens),len(aa_seen),len(sites),
            sum(all(x[k]['C']=='C' for k in q) for _,q in sites),sum(all(x[k]['C']=='skip' for k in q)for _,q in sites),
            sum(all(x[k]['N']=='extended'for k in q)for _,q in sites)])
    save('protein_groups.tsv','set row gene accession confidence group coverage peptides unique length',pro)
    save('protein_assignment.tsv','set row confidence q groups proteins aa paths ids',ev)
    save('protein_coverage.tsv','set sha256 rows distinct max_len at_least57 a1_peptides path_subset only_C only_skip only_Nplus',scan)
if __name__=='__main__':main(Path(sys.argv[1]))
