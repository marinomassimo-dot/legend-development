"""Look both above and below the prespecified reference-cargo gate."""
from paired_summary import *
def gate(work,stage,trials,seed):
    rows=read('contrast_'+stage+'.tsv')
    out=[]
    for i,setting in enumerate(grid(stage)):
        raw=read(work/'runs'/f'{stage}_{trials}_{seed}_{i}.tsv')
        for k in (0,1):
            row=rows[2*i+k];assert int(row['clock'])==k
            a=dict(zip('pool rate gap bg lag sep'.split(),setting));a.update(clock=k,held=row['held'])
            for c,label in enumerate('IE'):
                z=[r for r in raw if int(r['cls'])==c and int(r['clock'])==k and int(r['bin'])<8]
                a[label+'min']=min(float(r['base']) for r in z)
                a[label+'max']=max(float(r['base']) for r in z)
                a[label+'low']=min(float(r['base'])+float(r['delta'])for r in z)
                a[label+'early']=min(float(r['delta'])-3*float(r['se']) for r in z if int(r['bin'])<2)
            assert abs(float(row['floor'])-min(a['Imin'],a['Emin']))<1e-8
            for cut in (0,.025,.05,.1,.15):
                ok=min(a['Imin'],a['Emin'])>=cut and float(row['work'])>=.98
                win=all(float(row['I'+var+'Lo'])>=.02 for var in ['last','probe','common','alternate'])
                cap=all(float(row['E'+var+'Hi'])<=.005 for var in ['trains','probe','common','alternate'])
                if setting[3]>0:cap=cap and float(row['EspontHi'])<=.005*setting[3]
                if cut==.10 and setting[3]>0:assert int(ok and win and cap)==int(row['tol_all'])
                a['at'+str(cut)]=int(ok and win and cap)
            out.append(a)
    save('gate_'+stage+'.tsv',out)
if __name__=='__main__':gate(Path(sys.argv[1]),sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))
