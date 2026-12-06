import re, sys, os, json, collections
root = sys.argv[1]
classes = {
 'INH_RECRUIT_GUARD': r'(preserv|maintain|intact|without (reduc|diminish|suppress)|spar)\w*.{0,70}(inhibitory (recruitment|charge|transmission|neuron|current|reserve)|PV|interneuron|fast-spiking)|(inhibitory (recruitment|charge)|PV recruitment|PV-cell).{0,70}(preserv|maintain|intact|unchanged|loss)',
 'INH_INCREASE': r'(increase|raise|add|restore|prolong|sustain|enhanc)\w*.{0,50}(inhibitory (recruitment|charge|transmission|current|drive)|GABA-ergic|PV)',
 'PV_IDENT': r'parvalbumin|\bPV\b|Pvalb|fast-spiking|fast spiking',
 'KV3': r'Kv3|KCNC',
 'HCN': r'\bHCN|voltage sag',
 'NRG_ERBB4': r'ErbB4|NRG1|neuregulin',
 'CHLORIDE_KCC2': r'KCC2|NKCC1|SLC12A|chloride (gradient|driving|reversal|handling)|GABA driving force|E_?GABA',
 'GABAA': r'GABA-?A\b|GABAA',
 'NA_STATE_INTERNEURON': r'(sodium|Na).{0,80}(interneuron|fast-spiking|PV)|(interneuron|fast-spiking|PV).{0,80}(sodium|Na-channel|use-dependent)|Nav1\.1|SCN1A',
 'INTERNEURON_ANY': r'interneuron',
}
decision_re = re.compile(r'reopen|decision|prespecified prediction|discriminat|advance|would favor|argues against|rule[sd]? out|falsif', re.I)
cards = sorted(d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d)))
res = {}
for c in cards:
    flags = collections.defaultdict(lambda: {'any': 0, 'decision': 0, 'readme': 0, 'files': set()})
    for dp, dn, fn in os.walk(os.path.join(root, c)):
        for f in fn:
            if not f.endswith('.md'):
                continue
            p = os.path.join(dp, f)
            for l in open(p, encoding='utf8'):
                for s in re.split(r'(?<=[.!?])\s+', l):
                    for k, rx in classes.items():
                        if re.search(rx, s, re.I):
                            flags[k]['any'] += 1
                            flags[k]['files'].add(os.path.relpath(p, root))
                            if f == 'README.md':
                                flags[k]['readme'] += 1
                            if decision_re.search(s):
                                flags[k]['decision'] += 1
    res[c] = {k: {'any': v['any'], 'decision': v['decision'], 'readme': v['readme']} for k, v in flags.items()}
tot = collections.Counter(); dec = collections.Counter(); rd = collections.Counter()
for c, d in res.items():
    for k, v in d.items():
        tot[k] += 1
        if v['decision']: dec[k] += 1
        if v['readme']: rd[k] += 1
print('cards', len(cards))
print('class                    cards_any  cards_with_decision_sentence  cards_in_README')
for k in classes:
    print(f'{k:24} {tot[k]:5} {dec[k]:8} {rd[k]:8}')
json.dump(res, open(sys.argv[2], 'w'))
