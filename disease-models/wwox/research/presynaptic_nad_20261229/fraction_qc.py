"""Additional DIA sensitivity. Count assigned spectra with strong local scores.
No sequence or spectrum data are exported. No inference of physical interaction.
"""
import sys,csv
from collections import Counter,defaultdict
from pathlib import Path
from fraction_data import stream
from fraction_tables import emit,labels,book
from context import targets

names=set(targets)|{'GFAP','DLG4','AQP4','SLC17A7','GAD1','GAD2','SLC32A1','SLC1A2','SLC1A3'}
def inspect(root,kind):
    if kind=='tissue':
        runs=list(book(root,'PRIDE-SDRF.zip'))[0][2]
        meta={v['K'].removesuffix('_new'):v['A'] for i,v in runs.items() if i>=2}
        assert len(meta)==len(set(meta.values()))==49
    else:meta=labels(root)
    tally=defaultdict(Counter)
    peptides=defaultdict(set)
    for i,line in enumerate(stream(root,kind)):
        if not i:
            n=line.decode().strip().split('\t')
            assert [n[j] for j in (1,5,14,18,23,24,42,47,51)]==['Run','Genes','Stripped.Sequence','PEP','GG.Q.Value','Translated.Q.Value','Evidence','Decoy.Evidence','MS2.Scan']
            continue
        r=line.split(b'\t',52)
        tag=meta[r[1].decode().removesuffix('_new')]
        qc=tally[tag]
        qc['all']+=1
        g=r[5].decode().upper()
        if not g or ';' in g: continue
        qc['assigned']+=1
        if r[25]!=b'1':continue
        qc['proteotypic']+=1
        if not float(r[26])>0:continue
        qc['positive']+=1
        for j in (17,19,21,22):
            if float(r[j])<=0.01: qc[n[j]]+=1
        if not all(float(r[j])<=0.01 for j in (17,19,21,22)): continue
        qc['strict']+=1
        flags=[float(r[18])<=0.01,float(r[23])<=0.01,float(r[42])>float(r[47]),float(r[51])>0]
        if all(flags): qc['additional']+=1
        if g not in names:continue
        for stage,good in [('strict',True),('lowPEP',flags[0]),('additional',all(flags))]:
            if good:peptides[tag,g,stage].add(r[14])
    assert len(tally)==len(meta)
    return tally,peptides
def run(root):
    fields='all assigned proteotypic positive Q.Value Global.Q.Value PG.Q.Value Global.PG.Q.Value strict additional'
    audits=[];counts=[];paired=[]
    for kind in ['synaptosomes','tissue']:
        tally,peptides=inspect(root,kind)
        for tag in sorted(tally):
            audits.append([kind,tag,*[tally[tag][k]for k in fields.split()]])
        for stage in ['strict','lowPEP','additional']:
            for group in (['P2','P3']if kind!='tissue' else ['whole']):
                tags=[t for t in tally if group=='whole' or '_'+group+'_' in t]
                ok=sum(tally[t]['strict']>0 for t in tags)
                for g in sorted(names):
                    a=[peptides[t,g,stage] for t in tags]
                    counts.append([group,stage,g,len(tags),ok,len(set.union(*a)),sum(bool(x)for x in a),sum(len(x)>=2 for x in a)])
                for panel in ['SLC16A7 MPC1','SLC16A7 MPC1 MPC2','NAMPT SARM1','NAMPT SARM1 SLC16A7 MPC1','NAMPT SARM1 SLC16A7 MPC1 MPC2','NAMPT SARM1 SLC16A7 MPC1 MPC2 WWOX','NAMPT SARM1 SLC16A7 MPC1 MPC2 WWOX DLG4 GFAP','SLC16A7 SLC16A1','NAMPT SARM1 NMNAT2','NMNAT2 NADSYN1']:
                    a=[min(len(peptides[t,g,stage]) for g in panel.split())for t in tags]
                    paired.append([group,stage,panel.replace(' ',','),len(tags),ok,sum(q>0 for q in a),sum(q>=2 for q in a)])
        print(kind,sum(t['all']for t in tally.values()),flush=True)
    emit('context_audit','kind run '+fields,audits)
    emit('context_strict','fraction filter symbol all_runs original_usable unique_seq one_plus two_plus',counts)
    emit('context_joint','fraction filter panel all_runs original_usable one_plus two_plus',paired)
if __name__=='__main__':run(Path(sys.argv[1]))

