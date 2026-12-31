"""Post hoc coding-length sensitivity using the outputs and inputs of terminal385.py."""
from synapsin385 import *
def main(out):
    import csv
    ids=defaultdict(set)
    for x in csv.DictReader(open(out/'cds385.tsv'),delimiter='\t'):
        if x['gene']in ('UNC13A','STXBP1')and int(x['residues'])>=(1700 if x['gene']=='UNC13A'else 590)and x['remainder']=='0':ids[x['gene']].add(x['transcript'])
    assert all(len(ids[g])==2 for g in ('UNC13A','STXBP1'))
    log=[]
    for study,c,data in design(pinned()[1],genes):
        def calc(g,weighted):
            return sum(data[t][3]*(data[t][2]if weighted else 1)for t in ids[g])
        for weight in (0,1):
            u,v=[calc(g,weight)for g in ('UNC13A','STXBP1')]
            for label,x in [('UNC13A',u),('STXBP1',v),('relative',u/v)]:
                log.append([study,weight,label,*summary(x,c)])
    dump(out/'long385.tsv','study length_weighted outcome ratio lo hi',log)
if __name__=='__main__':
    from collections import defaultdict
    main(Path(sys.argv[1]))
