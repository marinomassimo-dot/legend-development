"""Report aggregate support and prespecified rival markers, without fitting age to six organoids."""
from multi157 import readtissue,contrasts,Path,sys,np,save

def run(out):
    panel='GABRA5 GABRD GABRA1 GABRA3 GABRA4 GABRG2 GABRB3 GABRB2 GABRB1 GPHN RDX GRIN2A GRIN2B GRIN1 SLC12A5 SLC12A2 DCX SOX11 CALB1 PROX1 WFS1 SLC17A7 EMX1 TBR1 BCL11B SATB2 GAD1 GAD2 SLC32A1 SST PVALB VIP LHX6 GFAP AQP4 ALDH1L1 SOX2 VIM NES HES1 SYN1 SNAP25 SYT1 MAP2'.split()
    raw,rows=[],[]
    for study,method,t,ctrl in readtissue(panel):
        for g in panel:
            raw.append([study,method,g,ctrl.sum(),len(ctrl)-ctrl.sum(),*[
                f(x) for x in (t[g][ctrl],t[g][~ctrl]) for f in (min,np.median,max)]])
        for name,gs in [('SY','SYN1 SNAP25 SYT1 MAP2'),('EARLY','DCX SOX11'),('PROG','SOX2 NES VIM HES1'),
                        ('INH','GAD1 GAD2 SLC32A1'),('GLIA','ALDH1L1 AQP4 GFAP'),('EXC','SLC17A7 SATB2 TBR1')]:
            t[name]=np.prod([t[g] for g in gs.split()],axis=0)**(1/len(gs.split()))
        pairs=[('GABRA5','GABRD'),('GABRA1','GABRA3'),('GRIN2A','GRIN2B'),('SLC12A5','SLC12A2'),
               ('SY','EARLY'),('SY','PROG'),('INH','EXC'),('GLIA','SY'),('SST','PVALB'),('GABRA4','GABRD'),
               ('GABRB2','GABRB3'),('GABRA5','GPHN'),('GABRA5','RDX')]
        pairs+=[(g,'SY') for g in panel]
        pairs+=[(g,r) for g in ('GABRA5','GABRD') for r in ('EXC','INH','PROG','GLIA','EARLY','SYN1','SNAP25','MAP2','SYT1')]
        for g,b in pairs:
            z=contrasts(t[g]/t[b],ctrl) if min(t[b])>0 and min(t[g])>0 else ['NA']*4
            rows.append([study,method,g,b,ctrl.sum(),len(ctrl)-ctrl.sum(),*z])
    save(out/'stage172.tsv','study scope numerator denominator ctrl loss ratio omit_lo omit_hi pairwise_lower',rows)
    save(out/'stage172range.tsv','study scope gene ctrl loss c_low c_median c_high k_low k_median k_high',raw)
if __name__=='__main__':run(Path(sys.argv[1]))
