"""Look for terminal segments in the same vesicle proteomes. No abundance inference."""
from iso import *
from miniatures import get
from mixture import read
def main(cache):
    # use all reported peptides, and separately the SYNJ1 group, treat I=L
    paths={k:aa(b['cds']).replace('I','L') for k,b in json.loads((cache/'mouse.json').read_text()).items() if b['g']=='SYNJ1' and b.get('complete')}
    short,long=sorted(paths.values(),key=len)
    assert short[:1303]==long[40:1343]
    counts=[];detail=[]
    for r in read('protein_coverage.tsv'):
        z=int(r['set'])
        f=cache/('Set%d-Fr-plus-human-database.xlsx'%z)
        assert digest(f)==r['sha256']
        hit=None;ln=0;seen=set();tags=defaultdict(set)
        for i,row in get(f,'Proteins',1048576):
            def col(c):return row.get(c+str(i),'')
            if i==1:
                assert col('D')=='Accession'
                continue
            if col('A'):
                hit=col('D')
                continue
            if col('B')=='Checked' or '.' not in col('D'):continue
            pp=col('D').upper().split('.')[1].replace('I','L')
            if len(pp)<4:continue
            ln+=1;seen.add(pp)
            if len(pp)<7 or not (pp in short or pp in long):continue
            if pp in short and pp in long:k='shared'
            elif pp in short:k='short_end'
            elif long.index(pp)<40:k='long_start'
            else:k='long_end'
            tags['all',k].add(pp)
            if hit=='Q8CHC4':tags['mouse_group',k].add(pp)
            if k!='shared':detail.append([z,i,hit,len(pp),k,col('C'),short.find(pp)+1,long.find(pp)+1])
        assert ln==int(r['rows']) and len(seen)==int(r['distinct'])
        for group in ['all','mouse_group']:
            counts.append([z,group,*[len(tags[group,k])for k in ('shared','short_end','long_start','long_end')]])
    save('synj_protein.tsv','set input shared short_end long_start long_end',counts)
    save('synj_specific.tsv','set row accession length part confidence short_pos long_pos',detail)
if __name__=='__main__':main(Path(sys.argv[1]))
