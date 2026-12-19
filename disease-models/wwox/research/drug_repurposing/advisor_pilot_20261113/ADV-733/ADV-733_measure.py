#!/usr/bin/env python3
"""ADV-733 measurement (read-only). For every SENT row in the detector's window, replay what the SENT-NOT-TAKEN flag
printed and compare it with what the repository held at that moment. Uses the detector's own token and rows.
Run from the repository root: python3 <this file> [--now ISO]"""
import re, sys, json, datetime as dt
from pathlib import Path
sys.path.insert(0, "framework/scripts")
import strategic_advisor as sa

C = Path("disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113")
now = sa._stamp(sys.argv[sys.argv.index("--now") + 1]) if "--now" in sys.argv else sa._now()
ref = sa.observed_ref(fetch=False, now=now)["ref"]
rows = sa.assignment_flow(C, now, ref)
oldest = min(sa._stamp(r["sent_utc"]) for r in rows) - dt.timedelta(minutes=5)
log = sa._git("log", ref, f"--since={oldest.strftime('%Y-%m-%dT%H:%M:%SZ')}", "--name-status", "--format=%x01%cI%x09%h%x09%s%x09%(trailers:key=Claude-Session,valueonly,separator=%x20)")
commits = []
for chunk in log.split("\x01")[1:]:
    head, _, body = chunk.partition("\n")
    when, _, rest = head.partition("\t"); sha, _, rest = rest.partition("\t"); subj, _, sess = rest.partition("\t")
    sess = sess.strip().rsplit("_", 1)[-1][-8:]
    adds = [l.split("\t", 1)[1] for l in body.splitlines() if l.startswith("A\t")]
    commits.append((sa._stamp(when), sha, subj, adds, sess))
res = []
for r in rows:
    rx = sa._flow_rx(r["id"]); sent = sa._stamp(r["sent_utc"])
    ev = []
    sender = next((c[4] for c in commits if any(f'/assignments/{r["id"]}.md' in a for a in c[3])), '')
    for at, sha, subj, adds, sess in commits:
        if at < sent: continue
        register = any(f"/assignments/{r['id']}" in a for a in adds)          # the commit that files the assignment is the send
        outs = [a for a in adds if rx.search(a) and "/assignments/" not in a and "/meetings/" not in a]
        named = bool(rx.search(subj))
        if register: continue
        if not (named or outs): continue
        kind = "adjudication" if re.search(r"adjudicat", subj, re.I) and named else ("result_file" if outs else "named_in_subject")
        ev.append((at, sha, kind, bool(re.match(r"\s*ADV\b", subj)), subj[:70], sess != sender))
    first_any = min(ev, key=lambda e: e[0]) if ev else None
    first_work = min([e for e in ev if e[2] != "adjudication"], key=lambda e: e[0], default=None)
    res.append((r, ev, first_any, first_work))
flagged = [x for x in res if x[0]["flag"]]
print(f"now {sa._utc(now)}  ref {ref}  SENT rows in window: {len(res)}  flagged now: {len(flagged)}")
print("rows with taken_utc set:", sum(1 for x in res if x[0]["taken_utc"]), "of", len(res))
print("rows with output_utc set (detector):", sum(1 for x in res if x[0]["output_utc"]), "of", len(res))
print("\nFLAGGED NOW (id recipient age | detector output | evidence in the repository after the send):")
fp = 0
for r, ev, fa, fw in flagged:
    work = [e for e in ev if e[2] != "adjudication"]
    has = bool(ev)
    fp += has
    print(f"{r['id']} {r['recipient'][:5]:5} {r['sent_age_min']:4}min | {'seen' if r['output_utc'] else 'none'} | " +
          (", ".join(f"{e[2]}@{sa._utc(e[0])[11:16]}{'(ADV-prefixed subject)' if e[3] else ''}" for e in sorted(ev, key=lambda e: e[0])[:4]) or "NOTHING NAMING THE ID AFTER THE SEND"))
other = [x for x in flagged if any(e[5] and e[2] != "adjudication" for e in x[1])]
print(f"\nFLAGGED NOW with a result file or a commit naming the id made by a session OTHER than the one that filed the assignment: {len(other)} of {len(flagged)}: " + " ".join(x[0]["id"] for x in other))
only_sender = [x for x in flagged if x[1] and x not in other]
print(f"flagged, evidence only from the sending session (adjudication or its own work): {len(only_sender)}: " + " ".join(x[0]["id"] for x in only_sender))
print(f"flagged with nothing naming the id after the send: {len([x for x in flagged if not x[1]])}: " + " ".join(x[0]["id"] for x in flagged if not x[1]))
print(f"\nFLAGGED NOW with any commit/result/adjudication after the send: {fp} of {len(flagged)}")
# replay: each assignment was flagged from sent+30 min until the detector's output or sent+24 h
tot = fpn = 0; mins_flag = mins_after = 0
for r, ev, fa, fw in res:
    sent = sa._stamp(r["sent_utc"])
    start = sent + dt.timedelta(minutes=sa.FLOW_NOT_TAKEN_MIN)
    seen = sa._stamp(r["output_utc"]) if r["output_utc"] else None
    end = min(seen, sent + dt.timedelta(hours=sa.FLOW_FLAG_H), now) if seen else min(sent + dt.timedelta(hours=sa.FLOW_FLAG_H), now)
    if end <= start: continue          # never flagged
    tot += 1
    oth = [e for e in ev if e[5] and e[2] != "adjudication"]
    t_real = min((e[0] for e in oth), default=None)
    after = (end - max(start, t_real)).total_seconds() / 60 if t_real and t_real < end else 0
    mins_flag += (end - start).total_seconds() / 60; mins_after += max(after, 0)
    if after > 0: fpn += 1
print(f"REPLAY: rows whose flag was ever printed: {tot} of {len(res)}; of them printed while a result or commit by a session other than the sender already existed: {fpn}")
print(f"flagged minutes {round(mins_flag)}; minutes flagged after that first other-session output existed {round(mins_after)}")
