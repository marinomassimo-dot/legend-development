"""Reconstruct the session and unit denominator from the public 0.5.0 tables."""
from remote import root
import csv,sys,hashlib,collections,json
from pathlib import Path
URL='https://visual-behavior-neuropixels-data.s3.us-west-2.amazonaws.com/visual-behavior-neuropixels/manifests/visual-behavior-neuropixels_project_manifest_v0.5.0.json'
def rows(name):
 p=root/(name+'.csv')
 assert hashlib.blake2b(p.read_bytes()).hexdigest()==json.loads((root/'manifest.json').read_text())['metadata_files'][name]['file_hash']
 with p.open() as f:yield from csv.DictReader(f)
def quality(x):
 return x['quality']=='good' and x['valid_data']=='True' and float(x['amplitude_cutoff'])<.1 and float(x['presence_ratio'])>.9 and float(x['isi_violations'])<.5
def roster():
 reg=('VISp','CA1')
 channels={int(c['ecephys_channel_id']):c['structure_acronym']for c in rows('channels')}
 s=list(rows('ecephys_sessions'))
 counts=collections.Counter()
 u=collections.defaultdict(list)
 for x in rows('units'):
    r=x['structure_acronym'];e=x['ecephys_session_id']
    if r not in reg:continue
    assert r==channels[int(x['ecephys_channel_id'])]
    counts[e,r]+=1
    if quality(x):u[e,r].append(int(x['unit_id']))
 seen=set()
 for x in sorted(s,key=lambda x:(x['date_of_acquisition'],x['ecephys_session_id'])):
    e=x['ecephys_session_id'];m=x['mouse_id']
    clear=not (x['abnormal_activity'] or x['abnormal_histology'])
    eligible=clear and all(len(u[e,r])>=8 for r in reg)
    first=eligible and m not in seen
    if first:seen.add(m)
    row=dict(session=e,file=x['file_id'],mouse=m,block=x['experience_level'],day=x['session_number'],set=x['image_set'],clear=int(clear),eligible=int(eligible),first=int(first))
    for r in reg:
        row[r]=counts[e,r];row[r+'_qc']=len(u[e,r])
        row[r+'_used']=','.join(str(k) for k in sorted(u[e,r],key=lambda k:hashlib.sha256(str(k).encode()).digest())[:8])
    yield row
if __name__=='__main__':
 a=list(roster())
 for row in a:
    if not row['CA1_used']:row['CA1_used']='NA'
 with open(sys.argv[1],'w') as f:
    w=csv.DictWriter(f,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
 for flag in ['session','clear','eligible','first']:
    x=[r for r in a if r[flag]]
    print(flag,len(x),len(set(i['mouse']for i in x)),collections.Counter(i['block'] for i in x),{j:sum(i[j] for i in x)for j in ('VISp','VISp_qc','CA1','CA1_qc')})
