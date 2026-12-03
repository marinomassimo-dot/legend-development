import re,html
T='/home/desktop/.claude/jobs/20c9eb55/tmp/'
def rd(p):
    return open(p,errors='replace').read()
def ctx(p,w,n=100,strip=False):
    t=rd(p)
    if strip: t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
    t=t.replace('\\u003c','<').replace('\\u003e','>')
    out=[]
    for m in re.finditer(re.escape(w),t,re.I):
        out.append(t[max(0,m.start()-n):m.end()+n].replace('\n',' ')); 
        if len(out)>=1:break
    print(('FOUND ' if out else 'ABSENT'),p.split('/')[-1],'|',w,'|',out[0] if out else '')
for p,ws in [('mgi/MGI_5499851.html',['0 strains available','0 lines available']),
 ('mgi/MGI_4415791.html',['1 strain available','60.99 cM']),
 ('jax/s028057.html',['Cryorecovery','recovered in 12-16 weeks','Heterozygous or Wildtype for','2 carriers minimum','viable and fertile with no reported abnormalities','could vary from that originally described on a mixed']),
 ('jax/s005628.html',['Available for Registering Interest','Not available for ordering yet']),
 ('jax/s005359.html',['third to fourth postnatal week']),('jax/s017320.html',['unwanted germline recombination']),
 ('jax/s003966.html',['male germline']),('mgi/rosa.html',['52.73 cM']),('mgi/c_MGI_2684610.html',['37.21 cM']),
 ('impc/wwox_gene.json',['null_allele_production_status'])]:
    for w in ws: ctx(T+p,w)
for l in rd(T+'mgi/phenoallele.rpt').splitlines():
    if 'Wwox<tm2Ria>' in l or 'Wwox<tm1Mald>' in l: print('RPT',l[:300])
for l in rd(T+'imsr/al_MGI_4415791.tsv').splitlines():
    if 'JAX:028057' in l: print('AL',l.split('\t')[:5])
for l in rd(T+'imsr/cre_MGI_2684610.tsv').splitlines():
    if 'JAX:005628' in l: print('CRE',l.split('\t')[:5])
F='/home/desktop/legend-development/files/fulltext/'
for w in ['Rosa26-loxp-STOP-tdTomato','mixed genetic background','Olig2','GFAP-Cre']:
    ctx(F+'PMID33914858_Repudi2021_Brain_operator_supplied.txt',w)
for w in ['Abdeen et al., 2013','JAX stock #003966','between 3 and 4 postnatal weeks']:
    ctx(F+'PMID34634460_PMC8609180_efetch_2026-12-01.xml',w,strip=True)
rows=rd(T+'imsr/wwox_states.tsv').splitlines()
h=rows[0].split('\t');s=set();jax=0
for l in rows[1:]:
    c=l.split('\t')
    if c[8].startswith('Wwox<'):
        s.add((c[1],c[4]))
        if c[1].startswith('JAX:'):jax+=1
print(len(s),sorted(s),'jaxrows',jax)
