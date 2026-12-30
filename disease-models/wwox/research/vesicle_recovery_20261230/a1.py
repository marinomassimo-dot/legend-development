"""Align known protein features to coding regions in reference annotations. Public aggregate checks."""
from pathlib import Path
import re,gzip,sys,csv,subprocess,itertools
import numpy as np
from compare_guides import writer

def isoforms(d,mouse):
    spec='MOUSE' if mouse else 'HUMAN'
    ref='Mus_musculus.GRCm38' if mouse else 'Homo_sapiens.GRCh38'
    version='100' if mouse else '113'
    gene='Atp6v0a1' if mouse else 'ATP6V0A1'
    f=d if mouse else d/'ves'
    tx={}
    with gzip.open(f/(ref+'.'+version+'.gtf.gz'),'rt') as fin:
        for line in fin:
            if f'gene_name "{gene}"' not in line or 'transcript_biotype "protein_coding"' not in line:continue
            u=line.split('\t')
            if u[2] not in ['exon','CDS']:continue
            assert u[6]=='+'
            key=re.search('transcript_id "([^"]+)',line)[1]+'.'+re.search('transcript_version "([^"]+)',line)[1]
            tx.setdefault(key,{'exon':[],'CDS':[]})[u[2]].append((int(u[3]),int(u[4])))
    seqs={}
    with gzip.open(f/(ref+'.cdna.all.fa.gz'),'rt') as fin:
        for line in fin:
            if line[0]=='>':k=line[1:].split()[0]
            elif k in tx:seqs[k]=seqs.get(k,'')+line.strip()
    aa='FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'
    code=dict(zip(map(''.join,itertools.product('TCAG',repeat=3)),aa))
    uniprot=''.join((d/f'VPP1_{spec}.txt').read_text().split('SQ   SEQUENCE')[1].splitlines()[1:-1]).replace(' ','')
    assert len(uniprot)==(839 if mouse else 837)
    # Swiss-Prot annotates mouse minus N as A1-III and minus N plus C as A1-I.
    core=uniprot[:141]+uniprot[148:] if mouse else uniprot[:704]+uniprot[710:]
    cvariant=core[:705]+'PTEDEV'+core[705:] if mouse else uniprot
    nvariant=uniprot if mouse else core[:141]+'AELHHQQ'+core[141:]
    result={}
    for t,D in tx.items():
        if t not in seqs:continue
        pos=0
        coding=''
        for x,y in sorted(D['exon']):
            for a,b in D['CDS']:
                if a>=x and b<=y:coding+=seqs[t][pos+a-x:pos+b-x+1]
            pos+=y-x+1
        assert pos==len(seqs[t])
        if len(coding)%3 or len(coding)<2450:continue
        pep=''.join(code[coding[j:j+3]] for j in range(0,len(coding),3))
        state={core:'neither',cvariant:'C',nvariant:'N'}.get(pep,'other')
        small=[str(x)+'-'+str(y) for x,y in sorted(D['CDS']) if y-x==17]
        out([spec,t,pos,len(pep),state,','.join(small) or 'NA'])
        result[t]=(pos,state)
    return result

def estimate(tag,sub,cols,x,y):
    # Ratios of grouped geometric means and means of within-library fractions.
    assert min(x)>0 and min(y)>0
    z=x/(x+y)
    test=np.array(['KO' in u for u in cols])
    q=np.log2(x/y)
    effect=lambda v:2**(q[test&v].mean()-q[~test&v].mean())
    est=effect(np.ones(len(x),bool))
    omit=[effect(np.arange(len(x))!=i) for i in range(len(x))]
    tab([tag,sub,sum(~test),sum(test),*np.round([z[~test].mean(),z[test].mean(),(z[test].mean()-z[~test].mean())*100,est,min(omit),max(omit)],6)])
    for c,u,v in zip(cols,x,y):inputs([tag,sub,c,u,v,round(u/(u+v),6)])

if __name__=='__main__':
    d=Path(sys.argv[1]).resolve()
    subprocess.run(['sha256sum','-c',Path(__file__).with_name('a1.sha256').resolve()],cwd=d,check=True)
    out=writer('a1_map','species transcript nt aa reference_variant short_CDS')
    tab=writer('a1_summary','source contrast controls KO control_share KO_share pp ratio omit_min omit_max')
    inputs=writer('a1_inputs','source contrast library first second first_fraction')
    mouse=isoforms(d,True)
    human=isoforms(d,False)
    profiles={}
    for row in csv.DictReader(open('reads_sites.tsv'),delimiter='\t'):
        gene,c,l,r,*_=row['junction'].split(':')
        if gene=='ATP6V0A1':profiles[row['screen'],int(l),int(r)]=np.array([int(row['SRR1245354'+str(i)]) for i in range(6)])
    for q in ['all','Q20']:
        cols=['WT1','WT2','KO1','KO2','KO3','KO4']
        for name,a,b,c,e in [('Cleft',42507627,42508572,42507627,42513861),('Cright',42508589,42513861,42507627,42513861),('N',42470218,42477639,42470218,42477660)]:
            estimate('organoid_'+q,name,cols,profiles[q,a,b],profiles[q,c,e])
    for g in ['GSE158681','GSE158682']:
        f=next(d.glob(g+'*TPM*gz'))
        x={k:row for row in csv.DictReader(gzip.open(f,'rt'),delimiter='\t') if (k:=row['Name']) in mouse}
        assert all(int(x[k]['Length'])==mouse[k][0] for k in x)
        for group in (['S','N','global'] if g=='GSE158681' else ['CRTX_S']):
            pick=[k for k in next(iter(x.values())) if k.startswith(group+'_') or (group=='global' and k.startswith(('WT_','KO_')))]
            bystate={}
            for t,row in x.items():
                key=mouse[t][1]
                a=np.array([float(row[k]) for k in pick])
                bystate[key]=bystate.get(key,0)+a
            print(group,list(bystate),flush=True)
            for s in ['C','N']:
                if s in bystate and 'neither' in bystate and min(bystate[s])>0:
                    estimate(g+'_'+group,s+'_vs_neither',pick,bystate[s],bystate['neither'])
            assert np.all(bystate.get('other',0)==0)
            for s,o in [('C','N'),('N','C')]:
                estimate(g+'_'+group,s+'_vs_rest',pick,bystate[s],bystate[o]+bystate['neither'])
