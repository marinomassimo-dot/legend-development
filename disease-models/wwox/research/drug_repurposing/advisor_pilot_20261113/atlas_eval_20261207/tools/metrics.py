import json,subprocess,glob,os,sys,datetime
ag=json.loads(subprocess.run(['/home/desktop/.local/bin/claude','agents','--all','--json'],capture_output=True,text=True).stdout)
out={}
for a in ag:
    n=a['name']
    if not n.startswith('sci_eval_T'): continue
    sid=a.get('sessionId') or a.get('id')
    fs=glob.glob(f'/home/desktop/.claude/projects/*/{sid}*.jsonl')
    if not fs: out[n]={'err':'no transcript '+str(sid)}; continue
    tin=tcr=tcc=tout=turns=tools=0; t0=t1=None; seen=set(); bash=[]
    for line in open(fs[0],encoding='utf-8',errors='ignore'):
        try:d=json.loads(line)
        except: continue
        ts=d.get('timestamp')
        if ts:
            t0=t0 or ts; t1=ts
        m=d.get('message') or {}
        if d.get('type')=='assistant' and isinstance(m,dict):
            u=m.get('usage') or {}
            mid=m.get('id')
            if mid in seen: pass
            else:
                seen.add(mid); turns+=1
                tin+=u.get('input_tokens',0); tcr+=u.get('cache_read_input_tokens',0); tcc+=u.get('cache_creation_input_tokens',0); tout+=u.get('output_tokens',0)
            for b in (m.get('content') or []):
                if isinstance(b,dict) and b.get('type')=='tool_use':
                    tools+=1
                    if b.get('name')=='Bash': bash.append((b.get('input') or {}).get('command','')[:100])
    f=lambda s: datetime.datetime.fromisoformat(s.replace('Z','+00:00'))
    dur=(f(t1)-f(t0)).total_seconds() if t0 and t1 else 0
    atlas=sum(1 for c in bash if 'scientific_graph' in c or 'atlante' in c or 'wwox-atlas' in c)
    out[n]={'turns':turns,'tools':tools,'in':tin,'cache_read':tcr,'cache_create':tcc,'out':tout,'sec':int(dur),'atlas_cmds':atlas}
json.dump(out,open('/home/desktop/.claude/jobs/a5e6f2ad/tmp/atlas_eval/metrics.json','w'),indent=1)
for k in sorted(out): print(k,out[k])
