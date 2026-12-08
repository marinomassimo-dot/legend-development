import re,os,glob,json,sys
R='disease-models/wwox/research/drug_repurposing/continuous_compounds'
lines=open(f'{R}/README.md',encoding='utf-8').read().split('\n')
rows=[]
for l in lines[:239]:
    m=re.match(r'\|\s*(\d+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$',l)
    if m: rows.append((int(m.group(1)),m.group(2),m.group(3)))
# verdict paragraphs
paras=[l for l in lines[239:715] if l.strip()]
def folders(p): return set(re.findall(r'\(([a-z0-9_]+)/[^)]*\)',p))
dirs=sorted(d for d in os.listdir(R) if os.path.isdir(f'{R}/{d}'))
# map each paragraph to dirs by link
pmap={}
for p in paras:
    for f in folders(p):
        if f in dirs: pmap.setdefault(f,[]).append(p)
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
out=[]
GSE=['GSE158681','GSE158682','GSE158684','GSE156243','GSE215425','GSE126075']
for o,c,q in rows:
    # find folder by name similarity
    cn=norm(c.split(',')[0].split('(')[0])
    cand=[d for d in dirs if norm(d)==cn or norm(d) in cn or cn.startswith(norm(d))]
    out.append(dict(order=o,compound=c,strand=q,folder_guess=cand))
json.dump(dict(rows=out,dirs=dirs,paras_n=len(paras)),open(sys.argv[1],'w'),indent=0)
unm=[r for r in out if not r['folder_guess']]
print(len(out),'rows;',len(unm),'unmatched:',[(r['order'],r['compound'][:30]) for r in unm][:40])
