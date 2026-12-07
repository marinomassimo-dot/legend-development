#!/usr/bin/env python3
"""Check a translated chunk against its Italian original and emit record-scoped ops (IT, 2026-12-06).

Usage: it_validate.py CHUNK.old.json CHUNK.new.json OPS_OUT.json [--report REPORT.md]

CHUNK.new.json is a list of {"idx": ..., "new": ...}. Every item of the old file must appear once.
A translated line passes only when ALL of these hold; otherwise it is reported and NOT written to the ops file:
  * protected tokens are identical (multiset): URLs, wikilinks [[..]], backticked spans, numbers (a decimal comma is
    read as a decimal point), non-ASCII symbols/emoji, and the counts of '**', '|', '[[', '(' and ')';
  * ALL-CAPS tokens: controlled labels (DATO, INFERENZA, IPOTESI, PREMESSA, anything with an underscore or a digit) and
    every capitalised token that is not recognisably an Italian word (acronyms such as WWOX, GABA, English capitals
    already in the line) must survive unchanged; a recognisably Italian capitalised word (ITALIAN_CAPS or an Italian
    suffix) may be translated into up to two English capitalised words, or left as it is;
  * the leading `**Field:**` key is unchanged when the field name is a repository field key (protected_keys.json);
    a bold lead-in that is not a field key is prose and may be translated;
  * residual Italian: at most 1 strong Italian function word outside wikilinks, backticks and URLs;
  * length ratio new/old within 0.5..1.8, no newline inside the line;
  * a heading line (starts with '#') is HELD, not translated here (it would break wikilink anchors);
  * a line that is unchanged is a no-op (already English) and is dropped from the ops without complaint.
It never edits a registry; `record_scoped_edit.py apply --ops` does that, after a dry run.
"""
import argparse, collections, json, os, re, sys

CORE = set("di che il la gli una uno è del della dello dei delle degli nel nella nei nelle sono più anche questo questa questi queste "
           "suo sua suoi loro può possono già ancora senza sulla dalla dal dai alla agli alle essere stato stata hanno ha tutti tutte ogni "
           "così perché quindi cioè quale quali".split())
URL = re.compile(r'https?://\S+')
WIKI = re.compile(r'\[\[[^\]]*\]\]')
BT = re.compile(r'`[^`]*`')
NUM = re.compile(r'\d+(?:[.,]\d+)*')
CAPS = re.compile(r'\b(?:[A-Z][A-Z0-9]{3,}|[A-Z0-9]+_[A-Z0-9_]+)\b')
SYM = re.compile(r'[^\x00-ÿ‐-―‘-”…−]')  # emoji and symbols, not Latin-1 letters or common punctuation

CONTROLLED = {'DATO', 'INFERENZA', 'IPOTESI', 'PREMESSA'}
# plain Italian capitalised words seen in the state files (extend as found; never add a controlled label)
ITALIAN_CAPS = set("""CONCORRENTI ASSENTE ASSENTI NESSUNO NESSUNA SOLO MAI ATTENZIONE STESSO STESSA AGGIORNAMENTO CORREZIONE NOTA RISERVA SECONDO TERZO PRIMO
CONTRO SONO REGIONE RITIRATA RITIRATO RICONFERMATA RICONFERMATO INCOERENZA MEDIO ALTO ALTA BASSA BASSO MASSIMA MASSIMO DIMOSTRATA DIMOSTRATO
BLOCCABILE PREDETTO DECADIMENTO CORTO IPER INIBIZIONE CORRETTO RISOLTA RISOLTO RETTIFICA METADATI AGGIUDICATI DERIVATA CHIUSA CHIUSO
ESTERNO NEURONI SUPERATO LETTO LETTURA COMPLETA ESISTE MISURATO CONTRAPPESO ONESTO RICALIBRAZIONE TRASCRITTO NEURALE UMANO ALLORA
RIORIENTAMENTO INDEBOLITA RIAPERTO SUPERFICIE TESTUALE QUESTA RIFIUTATA
NESSUN NUOVI CAMBIA SEGNO NELLA DIREZIONE OPPOSTA NULLO PRESENTI DOPO STATO COLMATO QUATTRO HANNO FALLITO TUTTE NELLO PAZIENTE GIORNO VITA
DATI TEMPO GENOTIPI IPOMORFO FORTE RIDISTRIBUZIONE RISTRETTA FALSO APPENDICE DENTRO VOCE ANNOTATO ANTAGONISTA
DOVE SERA SOLA PRECOCI EQUIVALENTI MUOVONO DIVERSE NULLA PARZIALE PROGNOSTICO SFAVOREVOLE MECCANISMO VERDETTO ENTRAMBE PONTE BLOCCO STABILIZZA BLOCCA CHIUDERLO MEDIA POI PRIORITÀ""".split())
IT_SUFFIX = re.compile(r'.{3,}(?:ATO|ATA|ATI|ATE|ITO|ITA|UTO|UTA|ZIONE|ZIONI|MENTE|IBILE|ENTE|ANTE|OSO|OSA|ISTA)$')


def is_italian_caps(t):
    if t in CONTROLLED or '_' in t or any(ch.isdigit() for ch in t):
        return False
    if t in ITALIAN_CAPS or (len(t) >= 7 and bool(IT_SUFFIX.match(t))):
        return True
    # Italian words end in a vowel; gene symbols and acronyms almost never do (exceptions listed)
    return len(t) >= 5 and t[-1] in 'AEIOÀ' and t not in VOWEL_ACRONYMS


VOWEL_ACRONYMS = {'ELISA', 'SIRNA', 'MIRNA', 'LNCRNA', 'PIRNA', 'SHRNA', 'MRNA', 'GWAS', 'ADHD', 'ALPHA', 'BETA', 'GAMMA', 'DELTA', 'KAPPA', 'OMEGA', 'SIGMA',
                  'PIPE', 'NONE', 'SAME', 'ONLY', 'NEVER', 'ABSENT', 'NOTE', 'CAUTION', 'WARNING', 'UPDATE', 'WRONG', 'FALSE', 'TRUE', 'LARGE', 'SMALL',
                  'ISOFORM', 'SPLICE', 'NOTCH', 'CELLE', 'AIDE'}


def caps_of(s):
    rest = BT.sub(' ', WIKI.sub(' ', URL.sub(' ', s)))
    return collections.Counter(CAPS.findall(rest))


def caps_problem(o, n):
    co, cn = caps_of(o), caps_of(n)
    lost = collections.Counter()
    for t, c in co.items():
        if is_italian_caps(t):
            continue
        if cn.get(t, 0) < c:
            lost[t] = c - cn.get(t, 0)
    if lost:
        return 'CAPS lost %s' % dict(lost)
    it_old = [t for t in co if is_italian_caps(t)]
    budget = 2 * sum(co[t] for t in it_old)
    extra = sum(max(0, c - co.get(t, 0)) for t, c in cn.items())
    if extra > budget:
        return 'CAPS added %d beyond %d allowed (Italian capitalised words in the original: %s)' % (extra, budget, sorted(it_old))
    return ''


def tokens(s):
    t = collections.Counter()
    for u in URL.findall(s):
        t['url:' + u.rstrip('.,;)')] += 1
    for w in WIKI.findall(s):
        t['wiki:' + w] += 1
    for b in BT.findall(s):
        t['bt:' + b] += 1
    rest = BT.sub(' ', WIKI.sub(' ', URL.sub(' ', s)))
    for n in NUM.findall(rest):
        t['num:' + n.replace(',', '.').rstrip('.')] += 1
    for y in SYM.findall(s):
        t['sym:' + y] += 1
    for k in ('**', '|', '[[', '(', ')'):
        t['cnt:' + k] = s.count(k)
    return t


def italian(s):
    s = BT.sub(' ', WIKI.sub(' ', URL.sub(' ', s)))
    w = re.findall(r"[A-Za-zÀ-ÿ']+", s.lower())
    return sum(1 for x in w if x in CORE)


def _load_keys():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'protected_keys.json')
    try:
        return set(json.load(open(p, encoding='utf-8')))
    except Exception:
        return set()


PROTECTED_KEYS = _load_keys()


def key_of(s):
    """The leading `**Field:**` key is protected when the field name is one of the repository's field keys
    (protected_keys.json: keys used 8+ times in the five state files, plus keys the scripts read, some of them still
    Italian because repurposing_join.py / repurposing_view.py parse them). A bold lead-in that is not a field key is prose."""
    m = re.match(r'(\s*(?:[-*]\s+)?\*\*([^*]{1,60}?):\*\*)', s)
    if m and m.group(2).strip('` ') in PROTECTED_KEYS:
        return m.group(1)
    return ''


LABEL = re.compile(r'\*\*([^*\n]{1,60}?)(?::\*\*|\*\*\s*:)')


def labels_of(s):
    """Bold labels (`**Key:**` or `**Key**:`) anywhere in the line whose name is a protected field key."""
    return collections.Counter(m.group(1).strip('` ') for m in LABEL.finditer(s) if m.group(1).strip('` ') in PROTECTED_KEYS)


def check_line(o, n):
    """Return the list of reasons the translation n of the line o is refused (empty: it passes)."""
    why = []
    lo, ln = labels_of(o), labels_of(n)
    if lo - ln:
        # a protected label may not disappear; adding one is allowed (a translated key that a script reads, such as
        # `Causal statement`, only helps)
        why.append('LABELS protected field key lost: %s' % dict(lo - ln))
    to, tn = tokens(o), tokens(n)
    if to != tn:
        why.append('TOKENS lost %s added %s' % (dict(to - tn), dict(tn - to)))
    cp = caps_problem(o, n)
    if cp:
        why.append(cp)
    if key_of(o) and key_of(o) != key_of(n):  # a protected key may not change; an unprotected lead-in may become one
        why.append('KEY %r -> %r' % (key_of(o), key_of(n)))
    if italian(n) > 1:
        why.append('RESIDUAL_ITALIAN %d' % italian(n))
    r = len(n) / max(1, len(o))
    if not (0.5 <= r <= 1.8):
        why.append('LENGTH_RATIO %.2f' % r)
    if '\n' in n:
        why.append('NEWLINE_IN_LINE')
    return why


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('old'); ap.add_argument('new'); ap.add_argument('ops'); ap.add_argument('--report')
    a = ap.parse_args()
    old = json.load(open(a.old, encoding='utf-8'))
    new = {x['idx']: x['new'] for x in json.load(open(a.new, encoding='utf-8'))}
    ops, bad, same, held = [], [], 0, []
    extra = set(new) - {o['idx'] for o in old}
    for o in old:
        n = new.get(o['idx'])
        if n is None:
            bad.append((o['idx'], 'MISSING')); continue
        if n == o['old']:
            same += 1; continue
        if o['old'].lstrip().startswith('#'):
            held.append(o['idx']); continue
        why = check_line(o['old'], n)
        if why:
            bad.append((o['idx'], '; '.join(why)))
            continue
        op = {'op': 'replace-within', 'old': o['old'], 'new': n}
        op.update(o['addr'])
        ops.append(op)
    json.dump(ops, open(a.ops, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    rep = ['items %d  pass %d  unchanged %d  rejected %d  extra-ids %d' % (len(old), len(ops), same, len(bad), len(extra))]
    for i in held:
        rep.append('HEADING_HELD %s (a heading: translating it breaks wikilink anchors; dedicated batch later)' % i)
    for i, w in bad:
        rep.append('REJECT %s: %s' % (i, w[:700]))
    for i in sorted(extra):
        rep.append('EXTRA %s' % i)
    txt = '\n'.join(rep)
    print(txt)
    if a.report:
        open(a.report, 'w', encoding='utf-8').write(txt + '\n')
    sys.exit(1 if bad or extra else 0)


if __name__ == '__main__':
    main()
