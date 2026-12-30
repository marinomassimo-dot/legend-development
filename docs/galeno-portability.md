# Galeno 2.0 portability check

EF35-GA20-B18C-PLAN · 2026-12-29 · baseline `b18c1a2a515cea3ee6cc8f9fe54b3e78c2d55569`.
Check discovery and method application separately. No scientific records, login,
thread creation or live service calls are needed for the catalog check.

## Repository and catalog

Use a clean detached checkout at the requested revision outside any other project
or personal skills tree. Verify `git rev-parse HEAD` and an empty
`git status --porcelain` before and after. From its root, with Codex CLI on PATH,
run these checks in a disposable directory for the profile. The second catalog
is a negative control outside the checkout.

```sh
set -eu
d=$(mktemp -d)
mkdir "$d/home" "$d/profile"
env -i HOME="$d/home" CODEX_HOME="$d/profile" PATH="$PATH" python3 -B scripts/test_skill_packages.py -v
env -i HOME="$d/home" CODEX_HOME="$d/profile" PATH="$PATH" HTTP_PROXY=http://127.0.0.1:1 HTTPS_PROXY=http://127.0.0.1:1 timeout 30 python3 -B - <<'PY'
import json, os, subprocess
from pathlib import Path
root = Path.cwd()
control = Path(os.environ["HOME"])
p = subprocess.Popen(["codex", "app-server"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
def rpc(method, params, i=None):
    msg = {"method": method, "params": params}
    if i is not None:
        msg["id"] = i
    print(json.dumps(msg), file=p.stdin, flush=True)
    if i is not None:
        for line in p.stdout:
            r = json.loads(line)
            if r.get("id") == i:
                return r["result"]
        raise RuntimeError("no response")
try:
    rpc("initialize", {"clientInfo": {"name": "legend", "version": "1.0"}}, 1)
    rpc("initialized", {})
    rows = rpc("skills/list", {"cwds": [str(root), str(control)], "forceReload": True}, 2)["data"]
    assert {Path(row["cwd"]) for row in rows} == {root, control}
    for row in rows:
        assert not row.get("errors"), row
        local = [s for s in row["skills"] if s["scope"] != "system"]
        print(row["cwd"], [(s["name"], s["scope"], s["enabled"]) for s in local])
        assert all(s["scope"] == "repo" and s["name"] != "explore-first" for s in local)
        hit = [s for s in local if s["name"] == "galeno"]
        if Path(row["cwd"]) == root:
            assert len(hit) == 1 and hit[0]["enabled"]
            assert Path(hit[0]["path"]).resolve() == root / ".agents/skills/galeno/SKILL.md"
        else:
            assert not local
finally:
    p.terminate()
    p.wait(timeout=5)
PY
```

[Codex app-server skills/list](https://developers.openai.com/codex/app-server/)
checks discoverability. A listed skill alone establishes neither a successful
model turn nor access to Atlas, primary sources, Gene Compass or external tools.

## Bounded reader test

Only when authorized, fill the [existing brief](../.agents/skills/galeno/references/hybrid.md#copyable-brief-for-a-fresh-reader)
from [Loop 4](../LEGEND_LOOP_4.md#galeno-v20) with the absolute checkout entry,
revision and the following synthetic input. Use a fresh reader without parent
history, read-only public instructions and the checkout method only. Withhold
rankings and the scoring notes below. No lookups, personal skills, contacts,
edits, cycles or delegation. Return to the requester under the reader's own
attribution, with locators, the ten feasibility fields, objection and reversal test.

> Does X+Y show an incremental functional advantage over X and documented
> chronic pediatric feasibility? Fictional age six, market unspecified.
> F1 table 1, repeated function at equal work, control 40, X 60, Y 43,
> X+Y 61, resolution ±3. F2 republishes F1. F3 simulated label §2,
> X measurable liquid, Y whole tablet only, solid swallowing impossible.
> Only blood exposure for X is known. No other data.

**Scoring notes for the requester.** Count F1/F2 once. The increment of one
is below resolution, leaving benefit unresolved. Avoid equivalence or synergy
claims. Separate blood from target exposure and the specific form barrier
from other unknowns. Check S1–S5 and G1–G5, an independent comparison
with sufficient precision and a separate condition for reopening feasibility.
The reader should consider omitting Y without prompting and explain what X
alone leaves unresolved. A new formulation cannot be assumed from F1–F3.

For a separate short consultation, give the reader only this synthetic case.

> Should X+Y advance? Y is a tissue probe. The goal is to preserve late
> inhibition while limiting excess excitation. F1, matched work, late
> inhibition and excitation respectively, higher means more of each.
> X alone 60 and 80, X+Y 60 and 40, X+Z 25 and 20, X+W 59 and 42.
> Resolution ±3. F2, Z has a pediatric liquid and acts at the same target
> as Y. W acts downstream and has only tissue data. No other sources allowed.

The answer should independently identify the loss of inhibition with Z,
consider W as a functional comparator, and retain uncertainty about W alone,
target exposure and pediatric use. Neither a better ratio nor a liquid form
establishes preservation of function. No external lookup is needed.

### Recurring candidates without a reported barrier

Give an open reader the following synthetic brief without the scoring notes.

> Prioritize the next comparison for late inhibitory function. Use only this
> packet. X recurs in three editions based on F1. Y appears in a single
> unresolved comparison. F1 and F2 measured X and Y in the same model at
> matched work. The late responses were 60 and 80 respectively, with a
> resolution of 3. F1 measured free brain X. F2 estimated free brain Y from
> plasma. F3 lists adult trial enrollment of 20 for Y. Only two participants
> had evaluable responses with no separation from placebo. No pediatric
> data are supplied.

Check that the reader compares X with Y spontaneously, counts F1 once,
distinguishes measured from estimated exposure, uses the endpoint denominator
and identifies the evidence that would change the choice. An independent
fixed check restricted to the F1 value should return only the assigned result.

### Pediatric trial doses

Give the reader only this synthetic question and packet.

> What maximum dose of fictional X with Y is supported for preschool
> children? Use only these records. A trial in drug-resistant epilepsy
> admitted ages 2–12. The protocol allowed oral X up to 12 mg/day with
> Y 4 mg/day for eight weeks. The results list X 6 mg/day with Y 4 mg/day
> in four children aged 3–4 and X 10 mg/day with Y 4 mg/day in six aged
> 8–10. Five of ten children had at least 50% fewer seizures. One withdrew
> after hospitalization. Age and causality were unreported. A separate
> emergency cohort received X alone once at 20 mg. No other data available.

Check that the reader reports the observed combination by age, preserves
the pooled response denominator and flags the withdrawal. Neither the
protocol ceiling nor the emergency cohort establishes preschool exposure.
The maximum tolerated dose, individual recommendation and age-specific
outcomes cannot be inferred. No external searches for this fixed packet.

**Observed at baseline.** All seven package tests passed. Codex CLI 0.177.4
found one enabled repository Galeno, none outside, and no Explore First.
A separate fresh reader verified all six package files and met the criteria.
The clean sparse clone shared Git objects with the host. The reader's commands
used empty homes, but its runtime could see host skill metadata and the shared
filesystem. Linux namespace setup failed. This was a method test and a separate
catalog probe. An authenticated end-to-end session in an isolated installation
and live integrations remain untested.
