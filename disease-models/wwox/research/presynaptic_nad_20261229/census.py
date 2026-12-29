"""One-off Europe PMC metadata census. Public metadata only. Each family retrieved once."""
import urllib.request as req, urllib.parse as u,json,time,re,html,csv,datetime
from pathlib import Path
terms={
'wwox':'WWOX AND (NMNAT* OR SARM1 OR NAMPT OR nicotinamide OR NADase OR "NAD+" OR "NADH" OR PARP1 OR CD38)',
'conversion':'(NMNAT2 OR "NMNAT-2" OR "NMNAT 2") AND (compound* OR treatment OR pharmacol* OR drug OR modulators OR activator* OR inhibitor* OR receptor* OR synap* OR axonal)',
'consume':'SARM1 AND (inhibitor* OR modulation OR synap* OR combination OR activation OR agonist* OR precursor* OR compound*)',
'prod':'(NAMPT OR P7C3 OR "NAT-5r" OR SBI-797812 OR "NAD salvage") AND (neuron* OR cortical OR axonal OR synap* OR brain) AND (activat* OR inhibitor* OR rescue OR NAD)',
'joint':'(nicotinamide OR NAD OR "NMN" OR NR OR NaR) AND (CD38 OR PARP1 OR SARM1 OR "PARP inhibitor" OR NADase) AND (presynap* OR synaptosom* OR axon* OR terminal* OR neurotransmission OR neurotransmitter OR "synaptic transmission")',
'function':'(nicotinamide OR "NAD+" OR CD38 OR SARM1 OR NMNAT* OR NAMPT) AND (presynap* OR synaptosom* OR "synaptic vesicle" OR "synaptic terminals" OR "nerve terminals" OR "neurotransmitter release" OR "synaptic transmission")',
'other':'("nicotinic acid riboside" OR "NaMN" OR "NRH" OR "NMNH" OR "reduced nicotinamide riboside" OR "nicotinamide riboside" OR "NAD precursor") AND (neuroprotect* OR axon* OR synap* OR neuron* OR cortex OR SARM1)',
'cofactor':'(nicotinamide OR "NAD salvage" OR "NAD metabolism" OR "NAD precursor" OR NAMPT OR "NAD levels") AND (SARM1 OR "CD38 inhibitor" OR "PARP inhibitor" OR "PARP-1 inhibitor") AND (combination OR dual OR synergy OR synergist* OR combined OR cotreatment OR coadministration)',
}
def get(url):
 for pause in [1,3,7]:
  try:
   with req.urlopen(url,timeout=27) as f:return json.load(f)
  except Exception as e: print(str(e)[:100],flush=True);time.sleep(pause)
 raise RuntimeError(url)
def clean(v):return ' '.join(html.unescape(re.sub('<[^>]*>','',str(v or ''))).split())
def main():
 t=datetime.datetime.now(datetime.timezone.utc).isoformat();rows={};log=[]
 for label,q in terms.items():
  query='SRC:MED AND TITLE_ABS:('+q+') AND FIRST_PDATE:[1900-01-01 TO 2026-12-29]'
  cursor='*';n=0;total=None
  for i in range(10):
   url='https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+u.urlencode(dict(format='json',resultType='lite',pageSize=500,query=query,cursorMark=cursor))
   try:a=get(url)
   except Exception as e:print('error',label);break
   total=a['hitCount']
   for r in a.get('resultList',{}).get('result',[]):
    n+=1
    k=r['id'];d=rows.setdefault(k,{j:clean(r.get(j,'')) for j in ('pmid','doi','pmcid','pubYear','firstPublicationDate','pubType','isOpenAccess','title')})
    d['routes']=(d.get('routes','')+' '+label).strip()
   cursor=a.get('nextCursorMark')
   if not cursor or n>=total:break
   time.sleep(0.55)
  print(label,total,n,len(rows),flush=True);log.append([t,label,total,n,query]);time.sleep(0.5)
 with open('search.tsv','w') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows([['startUTC','route','hits','records','query']]+log)
 if rows:
  with open('meta.tsv','w')as f:
   w=csv.DictWriter(f,fieldnames=next(iter(rows.values())).keys(),delimiter='\t',lineterminator='\n');w.writeheader()
   for k,r in rows.items():w.writerow(r)
if __name__=='__main__':main()
