from pathlib import Path
import pandas as pd,numpy as np
from openpyxl import load_workbook
p=Path(__file__).resolve().parents[1]
def data(s):return pd.read_csv(p/'data'/(s+'.tsv'),sep='\t')
for k,n in [('A',47181),('M',52379)]:
 assert data(k+'qc').qc_cells.sum()==n
 s=data(k+'sample').query("call=='cl' and cell=='MG'")
 assert np.allclose(s.CPM,s.target_UMI*1e6/s.total_UMI)
 for _,r in data(k+'contrast').query("call=='cl' and cell=='MG' and metric=='CPM'").iterrows():
  assert np.isclose(r.ratio,s[s.group==r.later].CPM.mean()/s[s.group==r.earlier].CPM.mean())
t=data('Asample').query("call=='cl' and cell=='Endo' and group=='G3'")
assert sorted(t.cells)==[1,53]
assert data('Asample').query("call=='cl' and cell=='MG'").cells.sum()==8695
b=load_workbook(p/'sources'/'supp4.xlsx',read_only=True,data_only=True)
s=b.worksheets[30]
for i,(r,c) in enumerate([(88,1),(125,8),(83,15)]):
 row=data('blood').iloc[i]
 assert s.cell(r,c).value=='WWOX'
 assert np.isclose(row.paired_log1p_p,s.cell(r,c+1).value,rtol=1e-10)
 assert np.isclose(row.mean_log2ratio_plus1,s.cell(r,c+3).value,rtol=1e-10)
print('PASS: brain counts, microglia CPM and ratios, endothelial imbalance, paired blood results versus ST30')
