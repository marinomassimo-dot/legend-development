"""Read-disjoint contrasts. Distinct reads still need not be distinct RNA molecules."""
from splice import np,tab,Path,sys,fc,rows,pairs
def run(d,o):
    out=[]; support=[]
    for panel in ['cds','strict']:
        rr=rows(d,panel)
        for g,h in pairs:
            ds=[];valid=True
            for symbol in [g,h]:
                sites=sorted((s for s in rr[0] if s.startswith(symbol+':')),key=lambda s:tuple(map(int,s.split(':')[2:4])))
                if not sites:valid=False;break
                if sites[0].split(':')[4]=='-':sites.reverse()
                mat=np.array([[list(map(int,t[s])) for t in rr] for s in sites])
                check=mat[:,:,0].sum(0)-np.array([int(t.get(symbol,[0])[0]) for t in rr])
                assert check.min()>=0
                support.append([panel,g,h,symbol,len(sites),*check])
                if check.max()>0 or len(sites)<2:valid=False
                ds.append(mat)
            if not valid:continue
            for split in ['proximal','distal','odd','even','all']:
                trimmed=[]
                for x in ds:
                    s={'proximal':slice(None,len(x)//2),'distal':slice(len(x)//2,None),
                       'odd':slice(0,None,2),'even':slice(1,None,2),'all':slice(None)}[split]
                    trimmed.append(x[s].sum(0))
                for method in ('all','Q20','reverse'):
                    a,b=[{'all':t[:,0],'Q20':t[:,1],'reverse':t[:,0]-t[:,2]}[method] for t in trimmed]
                    obs=fc(a/b) if min(b)>0 and min(a)>0 else ['NA']*3
                    out.append([panel,g,h,split,method,*a,*b,*obs])
    tab(o/'splits.tsv','panel first second split method aC1 aC2 aK1 aK2 aK3 aK4 bC1 bC2 bK1 bK2 bK3 bK4 fold low high',out)
    tab(o/'overlap.tsv','panel first second gene sites redundant_C1 C2 K1 K2 K3 K4',support)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
