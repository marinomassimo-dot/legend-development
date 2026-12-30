"""Reconstruct selected means and test sensitivity to aggregation on non-WWOX Fig 4 source data."""
from tools_vt import *
import zipfile,xml.etree.ElementTree as ET
from statistics import mean
def run(path):
 with zipfile.ZipFile(path) as z:
    x=ET.fromstring(z.read('xl/worksheets/sheet4.xml'))
    d={c.get('r'):float(c.findtext('{*}v')) for c in x.findall('.//{*}c') if c.get('t','n')=='n' and c.findtext('{*}v')}
 rows=[];sens=[]
 names=['WT','WT_AZ','Cln7','Cln7_AZ']
 for label,cols,start,end in [('FBP','C D E F',5,8),('glycolysis','C D E F',18,21),('mito_ROS','C D E F',31,34),('basal','V W X Y',581,585),('ATP_linked','Z AA AB AC',581,585),('maximal','AD AE AF AG',581,585),('reserve','AH AI AJ AK',581,585),('leak','AL AM AN AO',581,585)]:
    for name,col in zip(names,cols.split()):
        y=[d[col+str(i)] for i in range(start,end+1) if col+str(i) in d]
        vals=[mean(y[:j]+y[j+1:]) for j in range(len(y))]
        assert abs(mean(y)-d[col+str(end+1)])<.001
        rows.append((label,name,len(y),mean(y),min(vals),max(vals),d.get(col+str(end+2)),col+str(start),col+str(end)))
 for name,cols in zip(names,['CDE','FGH','IJKLM','NOPQR']):
    g=[]
    for col in cols:
        data=[d[col+str(i)] for i in range(580,592)]
        b,a,_,r=(data[i:i+3]for i in [0,3,6,9])
        g.append([b[-1]-min(a),mean(b)-mean(a),b[-1]-mean(r),mean(b)-mean(r),b[-1]-min(r),(b[-1]-min(a))/(b[-1]-mean(r))])
    for key,y in zip('last_minus_min block_minus_block last_minus_final_mean mean_minus_final_mean last_minus_final_min last_minus_min_per_basal'.split(),zip(*g)):
        vals=[mean(y[:j]+y[j+1:]) for j in range(len(y))]
        sens.append((name,key,len(y),mean(y),min(vals),max(vals)))
 write('cln_source','measure arm n mean omit_min omit_max p_within_genotype_if_vehicle first last_possible',rows)
 write('cln_reconstruction','arm contrast n mean omit_min omit_max',sens)
 write('cln_fingerprint','url sha256',[('https://pmc-oa-opendata.s3.amazonaws.com/PMC8795187.1/41467_2022_28191_MOESM9_ESM.xlsx',sha(path))])
if __name__=='__main__':run(sys.argv[1])
