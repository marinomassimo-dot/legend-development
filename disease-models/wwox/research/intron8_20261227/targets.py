import json
s=json.load(open('hum.json'));dna=s['dna'].upper()
r=next(r for r in json.load(open('wref.json'))['ncbiRefSeq'] if r['name'].startswith('NM_016373.'))
print(r['name'])
ex=[dna[int(a)-s['start']:int(b)-s['start']] for a,b in zip(r['exonStarts'].strip(',').split(','),r['exonEnds'].strip(',').split(','))]
with open('keys','w') as f:
 for i,j in [(i,i+1) for i in range(8)]+[(6,8),(5,8),(4,8),(7,0)]:
  print(f'J{i+1}_{j+1}',ex[i][-35:]+ex[j][:35],file=f)
 for i in range(9):
  k=len(ex[i])//2;m=min(30,k)
  print(f'E{i+1}',ex[i][k-m:k+m],file=f)
