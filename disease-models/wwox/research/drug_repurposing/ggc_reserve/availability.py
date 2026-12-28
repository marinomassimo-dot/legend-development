"""Public sample-to-accession cross-check for the two mouse studies."""
from urllib.request import urlopen
import re,csv,time
from pathlib import Path
out=[]
def get(url):
    for i in range(3):
        try:return urlopen(url,timeout=22).read().decode()
        except OSError:time.sleep(2)
    return ''
for g in ['158681','158682']:
    url='https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={}&targ=self&form=text&view=full'
    for k in re.findall(r'!Series_sample_id = (GSM\d+)',get(url.format('GSE'+g))):
        txt=get(url.format(k))
        label=re.findall(r'!Sample_title = ([^\r\n]+)',txt)
        exp=re.findall(r'term=(SRX\d+)',txt)
        if not exp:continue
        src='https://www.ncbi.nlm.nih.gov/sra/'+exp[0]
        record=get(src)
        runs=set(re.findall(r'SRR\d+',record))
        status='not_yet_released' if 'This record has not yet been released' in record else 'linked' if runs else 'unresolved'
        out.append([g,k,label[0],exp[0],src,status,','.join(sorted(runs))])
        time.sleep(0.5)
with open('mouse_access.tsv','w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('series sample label experiment url status runs'.split())
    w.writerows(out)
