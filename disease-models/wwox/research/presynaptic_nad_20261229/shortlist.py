"""Use Europe PMC abstracts only to route reads. No abstracts exported."""
import csv,html,re,json,urllib.parse as u,time,collections
from census import get,clean
def plain(t):return re.sub('<[^>]*>','',html.unescape(t)).lower()
rules={
'local':r'presynap|synaptosom|nerve terminal|synaptic transmission|synaptic vesicl|synaptic terminal|neurotransmitter release|end.?plate potential',
'evoked':r'evoked|train(s| stimulation)|conduction|action potential|electrophysiolog|synaptic function|potentiation|tetanus',
'cell':r'neur(on|it)|axon|gangli|hippocamp|cortical|synap|retin',
'synthesis':r'nmnat|nampt|biosynthe|nad\+? synthesis|nad\+? salvage|nad synthet|nmrk|naprt|ndp52|nad precursor',
'precursor':r'nicotinamide riboside|nicotinic acid riboside|nicotinamide mononucleotide|\bnar\b|\bnam\b|\bnr\b|\bnmn\b|niacinamide|nicotinamide treatment|nicotinamide supplementation|\bnrh\b',
'consumption':r'parp|poly.{0,10}(adp|ribose)|sarm1|sarm-1|cd38|nad(\+|p)?ase|nad consumption|nad\+ consumption|nad degradation',
'intervention':r'inhibitor|antagonist|compound|activator|modulator|treat(ment|ed)|pharmacologic|supplement|analog|analogue',
'dual':r'combin|simultaneous|synerg|concomitan|dual(ly| )|cotreat|co-treat',
'flux':r'isotop|[ -]flux|trac(er|ing)|label(l)?ed|mass spectro|lc[-– ]?ms',
'wwox':r'wwox|worea|woree'
}
d={r['pmid']:r for r in csv.DictReader(open('meta.tsv'),delimiter='\t')}
out=[]
for i in range(0,len(d),32):
 ids=list(d)[i:i+32]
 url='https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+u.urlencode(dict(format='json',resultType='core',pageSize=50,query='SRC:MED AND EXT_ID:('+' OR '.join(ids)+')'))
 try:results=get(url)['resultList']['result']
 except Exception as e: print('gap',ids);continue
 if set(a['id'] for a in results)!=set(ids):print('mismatch',i,len(results))
 for a in results:
  k=a['id'];t=plain(d[k]['title']);abstract=plain(a.get('abstractText',''));s=t+' '+abstract
  hits=[key for key,regex in rules.items() if re.search(regex,s)]
  out.append([k,'Y'if abstract else'N',' '.join(hits),d[k]['pubType'],t])
 if i%128==0:print(i,len(out),flush=True)
 time.sleep(0.55)
with open('routing.tsv','w')as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows([['pmid','abstract','tags','type','title']]+out)
print(len(out),sum(x[1]=='Y'for x in out))
