"""Re-express rat vesicle source means at matched rows. No independent tests on curve points."""
from miniatures import get
from common import *
import sys
def run(p):
    wb=p/'41467_2026_78028_MOESM4_ESM.xlsx'
    cells={a:b for i,r in get(wb,'Main Fig. 3',35) for a,b in r.items()}
    for line,word in [(3,'AV'),(15,'SM'),(27,'P_ON')]:
        assert word in cells['B'+str(line)] and 'Baf' in cells['B'+str(line)]
    rows=[]
    for j in range(4,12):
        loc=[j,j+12,j+24]
        assert len({cells['A'+str(i)]for i in loc})==1
        for cond,x,y in [('exposed','B','C'),('time_control','D','E')]:
            av,sm,occ=[float(cells[x+str(i)]) for i in loc]
            err=[float(cells[y+str(i)]) for i in loc]
            base=[float(cells[x+str(i)]) for i in [4,16,28]]
            rows.append([j,cond,av,sm,occ,*err,av-sm*occ,*[q/o for q,o in zip([av,sm,occ],base)]])
    save('occupancy.tsv','B_row arm mean_dPH active_dPH P_on sem_mean sem_active sem_P residual rel_mean rel_active rel_P',rows)
    save('occupancy_input.tsv','file sha256',[(f.name,digest(f)) for f in [wb,p/'41467_2026_78028_MOESM1_ESM.pdf']])
if __name__=='__main__':run(Path(sys.argv[1]))
