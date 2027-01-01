"""Local MCP stdio acceptance tests. The default profile and existing sessions are untouched."""
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]


async def run(entry, revision, expected, premises, previous=None):
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    args = ['-B', str(entry)]
    server = StdioServerParameters(command=sys.executable, args=args, cwd=str(ROOT))
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = {t.name for t in (await session.list_tools()).tools}
            required = {"legend_overview", "legend_map", "legend_consult", "legend_sources",
                        "legend_rankings", "legend_compound", "legend_history", "legend_dossier",
                        "legend_evidence"}
            assert required <= tools, required - tools
            print("Independent stdio tools/list",len(required),"of",len(required),flush=True)
            async def call(tool, **args):
                result = await session.call_tool(tool,args)
                if result.is_error:
                    raise RuntimeError(f'{tool} {args.get("view","")}: {result.content[0].text[:160]}')
                data = result.structured_content or json.loads(result.content[0].text)
                assert data['revision'] == revision, (tool, data.get('revision'), revision)
                return data

            async def consult(view, key='', **args):
                return await call('legend_consult', view=view, node_id=key, revision=revision, **args)
            overview = await call("legend_overview")
            assert overview["capabilities"]["memory_views"]
            source = await call("legend_sources",query="PMID:34190042",limit=1)
            assert source["total"] and source["results"]
            rank = await call("legend_rankings",goal="combinations",limit=1)
            assert rank["ranking"] and rank["total"]
            card = await call("legend_compound",name="Perampanel")
            assert card["ranked"] and card["dossiers"]
            dossier = await call("legend_dossier",dossier_id=card["dossiers"][0]["id"])
            assert dossier["path"] == card["dossiers"][0]["path"]
            history = await call("legend_history",name="Perampanel")
            assert history["found"] and history["goals"]
            evidence = await call("legend_evidence",pmid="34190042")
            assert evidence["pmid"]=="34190042" and evidence["derived_findings"]
            print("Published tools and source routes verified",flush=True)
            key = 'finding:relay-reserve'
            brief = await consult('brief',key)
            assert brief['record']['evidence_scope'] and brief['locator_count']>0
            assert 'locators' not in (await call('legend_map',node_id=key))['center']
            print('01 brief and default map PASS',flush=True)
            result = await consult('locators',key)
            assert result['items'][0]['citation']=='Figs. 2G and 4J–L'
            assert '5F' not in str(result['items'][0])
            assert (await call('legend_map',node_id=key,locators=True))['center']['locators']==result
            assert '5F' in (await consult('locators','finding:par-mi177'))['items'][0]['citation']
            print('02 finding-specific panels PASS',flush=True)
            assert result['items'][0]['status']=='cited' and not result['items'][0]['verified_panels']
            assert all(item['status']!='verified' for item in result['items'])
            print('03 citation and verification PASS',flush=True)
            evidence = await consult('evidence',key)
            assert evidence['coverage'] and evidence['verified_link_count']==0 and 'record' not in evidence
            assert not any('label' in item or 'finding' in item for item in evidence['items'])
            assert (await consult('evidence','PMID:11572989'))['total']>0
            print('04 evidence without verdicts PASS',flush=True)
            combo = (await consult('combination','b2-ubiquinol-creatine'))['comparison']
            assert 'b2-ubiquinol' in {x['id'] for x in combo['alternatives']}
            assert combo['limit'] and combo['delivery']['reason'] and combo['delivery']['test']
            assert 'uq1' in combo['exposure']['Ubiquinol']['references']
            print('05 exact combination and delivery limits PASS',flush=True)
            alias = await consult('search',query='Miro1')
            assert any(a['term']=='RHOT1' and a['type']=='gene' for a in alias['suggestions'])
            assert any(a['term']=='ubiquinol' for a in (await consult('search',query='CoQ10'))['suggestions'])
            print('06 typed aliases PASS',flush=True)
            dependency = await consult('dependencies','finding:vesicle-reuse-reverse',family='pmid-42971968')
            assert dependency['related_questions']['total'] and dependency['objections']
            assert (await consult('dependencies',key))['checks']
            print('07 objections and related questions PASS',flush=True)
            assert dependency['items'] and all('pmid-42971968' in x['shared'] for x in dependency['items'])
            assert all('pmid-42971968' not in x['remaining'] for x in dependency['items'])
            print('08 input-family exclusion PASS',flush=True)
            history = await consult('history','combination:b2-ubiquinol-creatine')
            assert any(x['rank_changed'] is False and x['changed_fields'] for x in history['items'])
            assert all(x['limit'] and x['test'] for x in history['items'])
            bad=await session.call_tool('legend_consult',{'view':'changes','node_id':key,'since':'unknown'})
            assert bad.is_error
            if previous:
                assert overview["capabilities"]["previous_revision"] == previous
                diff = await consult("changes", "finding:par-pulse-width")
                assert diff["since"] == previous
                assert diff == await consult("changes", "finding:par-pulse-width", since=previous)
                combo = await consult("changes", "combination:nam-pyruvate")
                assert combo["since"] == previous
            print('09 decisions and revision comparison PASS',flush=True)
            measure = await consult('search',query='second response at matched work')
            classified = [x for x in measure['items'] if x['kind']=='classified finding']
            assert classified and all(x['context'] and x['evidence_scope'] for x in classified)
            assert all(x['path'] for x in measure['items'])
            print('10 search by measure and context PASS',flush=True)
            unresolved = await consult('unresolved',key)
            assert unresolved['items'][0]['question']==brief['record']['evidence_scope']
            print('11 unresolved observations PASS',flush=True)
            stale = await session.call_tool('legend_consult',{'view':'brief','node_id':key,'revision':'stale'})
            assert stale.is_error
            print('Revision mismatch rejected',flush=True)
            await mcp(call, consult, expected)
            for view, node, query, reference in premises:
                result = await consult(view, node, query=query, limit=12)
                assert result == reference, (view, node, "CLI/MCP divergence")
                print("Premise", view, node, "PASS", flush=True)


VIEWS = ("why", "revive", "what_if", "turning_points", "conflicts", "analogies")
DIS = "dismissal_ledger_current:DIS-001"
CASES = (
    ("why", DIS, {"limit":6}),
    ("revive", DIS, {}),
    ("what_if", "finding:vesicle-reuse-reverse", {"family":"pmid-42971968"}),
    ("turning_points", "combination:gln-pyruvate", {"limit":30}),
    ("conflicts", "PMID:20418874", {"query":"5c","limit":30}),
    ("analogies", "", {"query":"Does inhibition recover and then decline?"}),
)

def validation(view, result):
    items=result["items"]
    assert result["total"] and items, (view,"missing coverage")
    if view=="why":
        assert result["record"]["id"]==DIS and any(x.get("relation")=="premise" and x.get("premise_id") for x in items)
        assert any("Q230P" in x.get("text","") and "tested" in x.get("text","") for x in items)
    if view=="revive":
        row=items[0]
        assert row["record"]["id"]==DIS
        outcome=row["disposition"]["text"].replace("*","").lower()
        assert "experimental probe" in outcome and "not as a therapeutic target" in outcome and "q230p" in outcome
    if view=="what_if":
        assert all("pmid-42971968" in x["shared"] and "pmid-42971968" not in x["remaining"] for x in items)
    if view=="turning_points":
        moves={(x.get("previous_rank"),x.get("rank")) for x in items}
        assert {(23,24),(24,3)} <= moves, (view,moves)
        assert all(x.get("reason") and x.get("limit") for x in items if x.get("rank_changed"))
        recent=result["recent_rank_changes"]
        assert [(x["previous_rank"],x["rank"]) for x in recent]==[(24,3),(23,24)]
        assert len({x["history_offset"] for x in recent})==2
    if view=="conflicts":
        pairs={(x["phase"],tuple(x["denominator"])) for x in items}
        assert {("during",(10,6)),("after",(6,5))} <= pairs, (view,pairs)
        assert all(x["pmid"]=="20418874" and x["verification"]=="denominator unverified" for x in items)
    if view=="analogies":
        assert all(x["transfer_check"] and x["evidence_scope"] and x["context"] for x in items)
        assert all({"return","sustained"} <= set(x["phases"]) for x in items)

def cli(root, revision):
    script=root/'framework/scripts/scientific_graph.py'
    command=[sys.executable,'-B',str(script),'--rev',revision,'--json']
    def call(args):
        result=subprocess.run(command+args,cwd=root,text=True,capture_output=True,check=True,timeout=90)
        data=json.loads(result.stdout)
        assert data['revision']==revision
        return data
    overview=call(['overview'])
    assert set(VIEWS)<=set(overview["capabilities"]["memory_views"])
    results={}
    for view,key,opts in CASES:
        args=['consult',view]+([key] if key else [])
        for field,value in opts.items():
            args+=['--'+field,str(value)]
        data=call(args)
        validation(view,data)
        results[view]=data
        print("CLI",view,"PASS",data["total"],flush=True)
    return results

async def mcp(call, consult, expected):
    info=await call("legend_overview")
    assert set(VIEWS)<=set(info["capabilities"]["memory_views"])
    for view,key,opts in CASES:
        result=await consult(view,key,**opts)
        validation(view,result)
        if view=="turning_points":
            result_for_turns=result
        assert result == expected[view], (view, "CLI/MCP divergence")
        print("MCP",view,"PASS",result["total"],flush=True)
    missing=await consult("conflicts","PMID:999999999",query="5c")
    assert missing["total"]==0 and not missing["items"] and "inconclusive" in missing["scope"]
    print("Missing denominator coverage remains inconclusive",flush=True)
    brief=await consult("turning_points","combination:gln-pyruvate",limit=1)
    assert len(brief["items"])==1
    assert brief["recent_rank_changes"]==result_for_turns["recent_rank_changes"]
    print("Both rank changes visible on the first page",flush=True)
