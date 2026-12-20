"""Descriptive reanalysis of two pooled public GSE158684 matrices."""
from pathlib import Path
import csv
import sys
import numpy as np
from handling import nuclei


def main(files):
    panel = ['Sdha','Sdhaf4','Gpd2']
    nuclei.PANEL = panel
    nuclei.EXCLUDE.update(panel)
    names,ctrl = nuclei.load(files,'ctrl')
    other,ko = nuclei.load(files,'ko')
    assert names == other
    arms = [ctrl,ko]
    markers, scores = nuclei.classes(arms,False)
    out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    out.writerow('class mode n_ctrl n_ko gene umi_ctrl umi_ko Sdha_ctrl Sdha_ko delta Sdha_delta delta_vs_Sdha plain_vs_Sdha'.split())
    for k in range(3):
        for mode in ('primary','fine','depth','two'):
            rows = {r[2]:r for r in nuclei.compare(arms,markers,scores,names,k,mode)}
            s = rows['Sdha']
            for g in panel[1:]:
                v = rows[g]
                plain = 'NA'
                if min(*v[8:10],*s[8:10])>0:
                    plain = f'{np.log2(v[9]/v[8])-np.log2(s[9]/s[8]):.4f}'
                out.writerow([v[0],mode,*v[3:5],g,*v[6:8],*s[6:8],
                              f'{v[12]:.4f}',f'{s[12]:.4f}',f'{v[12]-s[12]:.4f}',plain])


if __name__ == '__main__':
    main(Path(sys.argv[1]))
