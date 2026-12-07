"""Atlas usage mining: structured tool_use calls in local session transcripts (read-only)."""
import glob, json, re, os, collections, subprocess, sys
OUT = sys.argv[1]
files = glob.glob('/home/desktop/.claude/projects/*/*.jsonl')
# prefilter: files that mention any keyword at all
kw = ['scientific_graph', 'legend_map', 'atlante', 'wwox-atlas', 'atlas-changes', 'agent_access']
cand = []
for f in files:
    r = subprocess.run(['grep', '-l', '-E', '|'.join(kw), f], capture_output=True, text=True)
    if r.stdout.strip(): cand.append(f)
rows = []
for f in cand:
    sid = os.path.basename(f)[:-6]
    first_user = ''
    first_ts = last_ts = ''
    calls = []
    nlines = 0
    for line in open(f, encoding='utf-8', errors='ignore'):
        nlines += 1
        try: d = json.loads(line)
        except Exception: continue
        ts = d.get('timestamp', '')
        if ts:
            first_ts = first_ts or ts; last_ts = ts
        m = d.get('message') or {}
        c = m.get('content')
        if d.get('type') == 'user' and not first_user:
            if isinstance(c, str): first_user = c[:200]
            elif isinstance(c, list):
                for b in c:
                    if isinstance(b, dict) and b.get('type') == 'text': first_user = b.get('text', '')[:200]; break
        if d.get('type') == 'assistant' and isinstance(c, list):
            for b in c:
                if not isinstance(b, dict) or b.get('type') != 'tool_use': continue
                nm = b.get('name', ''); inp = b.get('input', {}) or {}
                s = json.dumps(inp)
                if 'legend_map' in nm:  # 2026-12-07 ADV-593: tool NAME only; matching the input string counted writes and greps as MCP calls
                    calls.append(('mcp_legend_map', nm, s[:160]))
                elif nm == 'Bash' and 'scientific_graph.py' in s:
                    sub = re.search(r'scientific_graph\.py\s+(\w+)', inp.get('command', ''))
                    calls.append(('cli', sub.group(1) if sub else '?', inp.get('command', '')[:160]))
                elif re.search(r'atlante-wwox|wwox-atlas|atlas-changes', s):
                    calls.append(('html', nm, s[:160]))
    rows.append({'sid': sid[:8], 'proj': f.split('/')[-2][-40:], 'first_ts': first_ts, 'last_ts': last_ts, 'lines': nlines, 'first_user': first_user, 'calls': calls})
json.dump(rows, open(OUT, 'w'))
print('candidates', len(cand), 'with calls', sum(1 for r in rows if r['calls']))
