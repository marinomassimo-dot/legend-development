import json,subprocess,sys
O='/home/desktop/.claude/jobs/eba07919/tmp/mdt_arms'
P='/home/desktop/.claude/projects/-home-desktop-legend-development/eba07919-1b3b-44bb-ab16-0991fce051ef/subagents/agent-%s.jsonl'
rows=[l.rstrip('\n').split('\t') for l in open(O+'/agents.tsv')][1:]
print('case\tarm\trole\tturns\tmodel_turns\teffort_turns\toutput\tcache_read\tcache_creation')
to=tc=0
for c,a,r,ag in rows:
    d=json.loads(subprocess.check_output(['python3','/home/desktop/legend-development/framework/scripts/session_model_census.py','--json',P%ag]))[0]
    t=d['totals']; to+=t['output']; tc+=t['cache_read']
    print(f"{c}\t{a}\t{r}\t{d['turns']}\t{json.dumps(d['models'])}\t{json.dumps(d['efforts'])}\t{t['output']}\t{t['cache_read']}\t{t['cache_creation']}")
print(f"TOTAL\t\t\t\t\t\t{to}\t{tc}\t",file=sys.stderr)
