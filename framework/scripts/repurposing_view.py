#!/usr/bin/env python3
"""Regenerable local exploration view of the drug-repurposing module: ONE self-contained HTML file.

Reads the module's own outputs (coverage/, catalog/, needs/, cards/, join/) and writes
disease-models/wwox/research/drug_repurposing/view/index.html. Inline CSS and JS, data embedded as
JSON, no network, no server: open the file by double-click. Every displayed count is derived from
the source JSON at build time; the build reads no clock, so the output is deterministic.

Non-canonical research material. Nothing shown is a ranking of treatments, a probability of benefit
or medical advice. Public disease and reference-genotype level only.

  python3 -B framework/scripts/repurposing_view.py run      # (re)generate view/index.html
  python3 -B framework/scripts/repurposing_view.py check    # exit 1 if the file differs from a fresh build
  python3 -B framework/scripts/repurposing_view.py run --source shareable   # the shareable view (allowlisted rows only)
  python3 -B framework/scripts/repurposing_view.py audit-shareable          # proof: no non-allowlisted value is in the shareable bytes
  python3 -B framework/scripts/repurposing_view.py package [--zip PATH]     # view/shareable_package/ (distributable edition; publication is the operator's act)
  python3 -B framework/scripts/repurposing_view.py --help
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import html
import csv
import json
import re
import sys
import textwrap
import time
from collections import Counter
from pathlib import Path

COUNTED_KINDS = {"intervention_target", "disease_gene_product", "pathway_member"}   # = LINK_KINDS | PATHWAY_KINDS of repurposing_search.py

# ------------------------------------------------------------------ Dashboard interface and optional translations
# English wording is the source. Optional translated interface files use stable
# "<table>.<key>" identifiers. Authored passages use the hash of the source
# text. A stale or missing translation is marked as original language text.
# Scientific identifiers, numbers and evidential status use the same data in every edition.
LANGS = ("en", "it", "fr", "es", "de")
OUTPUT_LANGS = ("en", "fr", "es", "de")  # Italian remains an internal source-inventory render.
PUBLIC_LANGS = ("en",)  # the hosted and downloadable dashboard
LANG_FILE = {"en": "index.html", "it": "it.html", "fr": "fr.html", "es": "es.html", "de": "de.html"}      # names inside the shareable package
CUR = {"lang": "it", "collect": None}
TRANS: dict = {}
MISSING: set = set()
I18N_SUBDIR = "i18n"


def load_translations(dr: Path) -> None:
    _UI_SRC.clear()
    TRANS.clear()
    for lang in LANGS:
        for kind in ("ui", "content"):
            f = dr / "view" / I18N_SUBDIR / f"{kind}_{lang}.json"
            if f.exists():
                TRANS.setdefault(lang, {}).setdefault(kind, {}).update(json.loads(f.read_text(encoding="utf-8")))
    load_authored_inventory(dr)


def text_hash(text: str) -> str:
    return hashlib.sha256(str(text).encode("utf-8")).hexdigest()[:12]


class _Loc(dict):
    """An interface text table that answers in the page language. Its stored wording is English."""

    def __init__(self, name, base):
        super().__init__(base)
        self._name = name

    def _leaf(self, path, value):
        lang = CUR["lang"]
        if lang == "it" or not isinstance(value, str) or not re.search(r"[^\W\d_]", value):
            return value
        found = TRANS.get(lang, {}).get("ui", {}).get(f"{self._name}.{path}")
        if found is None:
            MISSING.add((lang, f"{self._name}.{path}"))
            return value
        return found

    def _tr(self, key, value, path=None):
        path = str(key) if path is None else path
        if isinstance(value, dict):
            return {k2: self._tr(key, v2, f"{path}.{k2}") for k2, v2 in value.items()}
        if isinstance(value, (tuple, list)):
            return type(value)(self._tr(key, v2, f"{path}.{i}") for i, v2 in enumerate(value))
        return self._leaf(path, value)

    def leaves(self):
        """Key and source text of every translatable leaf."""
        out = []

        def walk(path, v):
            if isinstance(v, dict):
                for k2, v2 in v.items():
                    walk(f"{path}.{k2}", v2)
            elif isinstance(v, (tuple, list)):
                for i, v2 in enumerate(v):
                    walk(f"{path}.{i}", v2)
            elif isinstance(v, str) and re.search(r"[^\W\d_]", v):
                out.append((f"{self._name}.{path}", v))

        for k, v in dict.items(self):
            walk(str(k), v)
        return out

    def __getitem__(self, key):
        return self._tr(key, super().__getitem__(key))

    def get(self, key, default=None):
        return self._tr(key, super().__getitem__(key)) if key in self else default

    def items(self):
        return [(k, self._tr(k, v)) for k, v in super().items()]

    def values(self):
        return [self._tr(k, v) for k, v in super().items()]


def source_identity(text: str) -> str:
    """Restore English redaction formulas before hashing a passage for lookup."""
    for loc, it_text in CUR.get("unswap") or ():
        if loc in text:
            text = text.replace(loc, it_text)
    return _ui_source_map(CUR["lang"]).get(text, text)           # a whole passage that is itself a translated interface string (iv_withheld) is known by its English source


def localise_formulas(found: str) -> str:
    """Insert the page language's redaction formulas into a translated passage."""
    for it_text, loc in CUR.get("swaps") or ():
        if it_text in found:
            found = found.replace(it_text, loc)
    return found


_UI_SRC: dict = {}


def _ui_source_map(lang: str) -> dict:
    """page-language wording -> English source, for every translated interface string whose wording is unique (an ambiguous wording is left out, never guessed)."""
    if lang not in _UI_SRC:
        out: dict = {}
        dup: set = set()
        for name in LOC_TABLES:
            for path, it_text in globals()[name].leaves():
                found = TRANS.get(lang, {}).get("ui", {}).get(path)
                if found and found != it_text:
                    if out.get(found, it_text) != it_text:
                        dup.add(found)
                    out[found] = it_text
        _UI_SRC[lang] = {k: v for k, v in out.items() if k not in dup}
    return _UI_SRC[lang]


def lx(text, tag="span") -> str:
    """Reader-facing curated English text in the page language. English pages and untranslated passages keep the original with lang="en"; an untranslated passage on another
    language's page also carries the `orig` marker (a visible 'original language only' badge)."""
    text = str(text)
    if CUR["collect"] is not None:
        CUR["collect"][text_hash(text)] = {"text": text, "src": "en"}
    lang = CUR["lang"]
    if lang == "en":
        return f'<{tag} lang="en">{E(text)}</{tag}>'
    found = TRANS.get(lang, {}).get("content", {}).get(text_hash(text)) or TRANS.get(lang, {}).get("content", {}).get(text_hash(source_identity(text)))
    if found:
        return f'<{tag} lang="{lang}">{E(localise_formulas(found))}</{tag}>'
    return f'<{tag} lang="en" class="orig" title="{E(UI_IT["orig_only_title"])}">{E(text)}</{tag}>'



IT_WORDS = re.compile(r"\b(di|che|il|la|le|sono|una|del|della|dei|nel|nella|è|può|più|gli|dal|alla|nei|anche|ogni|questo|questa|degli|delle|dello|nelle|nello|tra|fra)\b")
EN_WORDS = re.compile(r"\b(the|of|and|with|is|are|to|for|that|which|from|not|no)\b")
TEXT_NODE = re.compile(r">([^<>]+)<")
AUTH_IT: dict = {}                                   # hash -> Italian authored passage (loaded from content_source.json), localised by the node pass


AUTH_EN: dict = {}                                   # hash -> English-authored passage of the ADV-131 scope (en_scope.json), localised by the node pass when a translation exists
EN_SCOPE: set = set()                               # hashes of the English-authored raw text nodes that ADV-131 translates, batch by batch (a measured scope, not the whole edition)


def load_en_scope(dr: Path) -> None:
    EN_SCOPE.clear()
    f = dr / "view" / I18N_SUBDIR / "en_scope.json"
    if f.exists():
        EN_SCOPE.update(json.loads(f.read_text(encoding="utf-8")))


def load_authored_inventory(dr: Path) -> None:
    AUTH_IT.clear()
    AUTH_EN.clear()
    load_en_scope(dr)
    f = dr / "view" / I18N_SUBDIR / "content_source.json"
    if f.exists():
        inv = json.loads(f.read_text(encoding="utf-8"))
        AUTH_IT.update({h: v["text"] for h, v in inv.items() if v.get("src") == "it"})
        AUTH_EN.update({h: v["text"] for h, v in inv.items() if v.get("src") == "en" and h in EN_SCOPE})


def localize_authored_nodes(page: str) -> str:
    """Italian-authored passages that reach the page from data files (work order, context verdicts, overview narrative) are not in the interface tables: their text nodes
    are found by hash in the inventory and replaced by the translation; with none, the Italian original stays with the `orig` marker. Script and style are untouched."""
    lang = CUR["lang"]
    if lang == "it" or not AUTH_IT:
        return page
    tr = TRANS.get(lang, {}).get("content", {})

    def swap(m):
        raw = m.group(1)
        t = html.unescape(raw).strip()
        h = text_hash(t)
        if h not in AUTH_IT or AUTH_IT[h] != t:
            return m.group(0)
        lead = raw[: len(raw) - len(raw.lstrip())]
        trail = raw[len(raw.rstrip()):]
        if h in tr:
            return f">{lead}{E(tr[h])}{trail}<"
        return f'><span lang="it" class="orig" title="{E(UI_IT["orig_only_title"])}">{lead}{raw.strip()}{trail}</span><'

    parts = re.split(r"(<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>)", page, flags=re.S)
    return "".join(x if x.startswith(("<script", "<style")) else TEXT_NODE.sub(swap, x) for x in parts)


EN_SCOPE_SECTIONS = ("overview", "ranking")   # ADV-131: the two sections of the measured first batch; the same English text elsewhere stays English (and labelled) until a batch covers that section


def localize_english_scope(page: str) -> str:
    """ADV-131 (2026-11-21): swap an English-authored raw text node of the scope (`en_scope.json`) for its catalogue translation, only inside the OWN text of the sections in `EN_SCOPE_SECTIONS`
    (nested sections and script/style are left alone). A node with no translation is left as it is; the section notice labels it. Not applied to the English and Italian pages."""
    lang = CUR["lang"]
    if lang in ("it", "en") or not AUTH_EN:
        return page
    tr = TRANS.get(lang, {}).get("content", {})
    masked = re.sub(r"<script\b.*?</script>|<style\b.*?</style>", lambda m: " " * len(m.group(0)), page, flags=re.S)
    spans, stack = [], []
    for m in SECTION_TAG.finditer(masked):
        if m.group(0).startswith("</"):
            if stack:
                spans.append((*stack.pop(), m.end()))
        else:
            stack.append((m.start(), m.end()))
    own = []
    for start, open_end, end in spans:
        if not re.search(r'\bid="(?:%s)"' % "|".join(EN_SCOPE_SECTIONS), masked[start:open_end]):
            continue
        last = open_end
        for a, b in sorted((a, b) for a, _, b in spans if start < a and b < end):
            if a > last:
                own.append((last, a))
            last = max(last, b)
        own.append((last, end - len("</section>")))
    edits = []
    for a, b in own:
        for m in TEXT_NODE.finditer(masked, max(a - 1, 0), b):
            if m.start(1) < a:
                continue
            raw = page[m.start(1):m.end(1)]
            t = html.unescape(raw).strip()
            h = text_hash(t)
            if AUTH_EN.get(h) == t and h in tr:
                lead, trail = raw[: len(raw) - len(raw.lstrip())], raw[len(raw.rstrip()):]
                edits.append((m.start(1), m.end(1), lead + E(localise_formulas(tr[h])) + trail))
    for a, b, rep in sorted(edits, reverse=True):
        page = page[:a] + rep + page[b:]
    return page


# ADV-130 (2026-11-21): the authored English passages of the full edition (evidence, method and ranking text) are team working text and are not translated on the fr/de/es pages (nor on the
# Italian one). The language state is made honest instead: a one-line notice at the head of each section whose OWN text (not that of a nested section) holds English-authored text.
SEC_EN_MIN = 3   # English-looking text nodes of a section's own text that make it an English-authored section
OWN_WORDS = {
    "it": frozenset("di che il la le sono una del della dei nel nella è può più gli dal alla nei anche ogni questo questa degli delle dello nelle nello tra fra non per con e in un".split()),
    "fr": frozenset("le la les des du de un une et en pour avec par dans sur est sont pas ce cette ces au aux ou qui que dont non aucun donnée données".split()),
    "de": frozenset("der die das den dem des ein eine und in für mit von nicht ist sind war zu auf oder wird bei aus nur keine kein daten".split()),
    "es": frozenset("el la los las del de un una y en para con por no es son este esta estos al o que se sin datos solo".split()),
}
EN_SRC_WORDS = frozenset("the of and to in for with by from not no is are was were that this these those as at on or be has have had its their which when than into only data record time access fatty acids acid none radial glia".split())
SECTION_TAG = re.compile(r"<section\b[^>]*>|</section>")
# ADV-134 / HE-E (2026-11-21): these sections paint their cards and lists with the page script, from the embedded data object, which the static scan above masks; their English-authored passages
# (open questions, hypothesis headings) are therefore invisible to it. Measured on the fr shareable page: 19 sections hold painted English-authored passages of the ADV-131 batch; 16 are need cards
# nested in `priorities-cur`, which carries a notice above them, and these three have none. A truthful partial-wording notice (`sec_en_part`: some passages, not the whole text) is inserted by id.
SCRIPT_PAINTED_ENGLISH_SECTIONS = ("explore", "navigate", "candidates")


def english_authored_node(text: str, lang: str) -> bool:
    t = re.sub(r"\s+", " ", html.unescape(text)).strip()
    w = re.findall(r"[a-zà-ü]+", t.lower())
    return len(t) >= 8 and len(w) >= 2 and sum(x in EN_SRC_WORDS for x in w) >= 2 and not any(x in OWN_WORDS[lang] for x in w)


def mark_english_sections(page: str) -> str:
    """Insert the `sec_en_src` notice after the heading of every section that carries English-authored text of its own, on a page that is not English. Marked passages (`orig`, `lang`), script,
    style and the text of a nested section are not counted; a section that already carries a notice (the technical-data one) is left alone."""
    lang = CUR["lang"]
    if lang == "en" or lang not in OWN_WORDS:
        return page
    masked = re.sub(r"<script\b.*?</script>|<style\b.*?</style>", lambda m: " " * len(m.group(0)), page, flags=re.S)
    spans, stack = [], []
    for m in SECTION_TAG.finditer(masked):
        if m.group(0).startswith("</"):
            if stack:
                spans.append((*stack.pop(), m.end()))
        else:
            stack.append((m.start(), m.end()))
    inserts = []
    for start, open_end, end in spans:
        inner = masked[open_end:end - len("</section>")]
        nested = [(a - open_end, b - open_end) for a, _, b in spans if start < a and b < end]
        own, last = [], 0
        for a, b in sorted(nested):
            own.append(inner[last:a]); last = max(last, b)
        own.append(inner[last:])
        text = "".join(own)
        if "technote" in text or "sec-en-note" in text:
            continue
        text = re.sub(r"<(\w+)\b[^>]*(?:class=\"orig\"|lang=\"(?:it|en)\")[^>]*>.*?</\1>", "", text, flags=re.S)
        sid = re.search(r'\bid="([^"]+)"', masked[start:open_end])
        sid = sid.group(1) if sid else ""
        key = "sec_en_part" if sid in EN_SCOPE_SECTIONS else "sec_en_src"   # a section whose measured passages are translated says "some passages", not "the text"
        if sum(english_authored_node(t, lang) for t in set(TEXT_NODE.findall(text))) < SEC_EN_MIN:
            if sid not in SCRIPT_PAINTED_ENGLISH_SECTIONS:
                continue
            key = "sec_en_part"
        head = re.search(r"</h[1-6]>", inner)
        first_nested = min((a for a, _ in nested), default=len(inner))
        at = open_end + (head.end() if head and head.end() <= first_nested else 0)
        inserts.append((at, '<p class="mini mut sec-en-note">' + E(UI_IT[key]) + '</p>'))
    for at, frag in sorted(inserts, reverse=True):
        page = page[:at] + frag + page[at:]
    return page


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DR = ROOT / "disease-models/wwox/research/drug_repurposing"
REGEN_CMD = "python3 -B framework/scripts/repurposing_coverage.py run && python3 -B framework/scripts/repurposing_view.py run"
SCHEMA = "legend.wwox.repurposing_view/2"
MAX_BYTES = 6_000_000
SOURCES = ("full", "shareable")
# IT11 P5: indexing choice of the shareable page. DEFAULT = not indexed (decision proposed in IT9, operator confirmation pending). Set to "" to accept indexing,
# then regenerate: it changes index.html and its digests. A project Pages site cannot serve a host-root robots.txt, so the meta tag is the only lever.
SHAREABLE_ROBOTS_META = '<meta name="robots" content="noindex,nofollow">'

OUT_NAME = {"full": "index.html", "shareable": "index_shareable.html"}


def out_name(src: str, lang: str) -> str:
    """The English render of each edition keeps the established default filename."""
    base = OUT_NAME[src]
    if lang == "en":
        return base
    return base.replace(".html", f".{lang}.html")


def check_langs_for(src: str, lang):
    """Check the maintained default page of each edition unless a language is named."""
    return langs_for(src, lang)


def langs_for(src: str, lang):
    """The hosted build is English. Other locales can still be rendered explicitly."""
    if lang in (None, ""):
        return list(PUBLIC_LANGS)
    return list(OUTPUT_LANGS) if lang == "all" else [lang]


LEVELS = ["L1_documented_link", "L2_mechanistic_coherence", "L3_observed_effect", "L4_observed_recovery_in_wwox_system"]

# Source-state vocabulary. Each class is displayed distinctly; none is ever rendered as "empty".
STATE_CLASSES = ["ok", "failed", "incomplete", "stale", "truncated", "not_fetched", "other"]


def classify_state(status) -> str:
    s = str(status or "").strip().upper()
    if s == "OK":
        return "ok"
    if "STALE" in s:  # STALE_EXPORT, STALE_AFTER_FAILED_REFRESH: tested before FAIL on purpose
        return "stale"
    if any(w in s for w in ("FAIL", "ERROR")):
        return "failed"
    if "INCOMPLETE" in s:
        return "incomplete"
    if any(w in s for w in ("TRUNC", "PARTIAL", "INTERRUPT")):
        return "truncated"
    if any(w in s for w in ("NOT_FETCHED", "NEVER", "UNTRIED", "NOT_ATTEMPTED", "ABSENT", "MISSING")):
        return "not_fetched"
    return "other"


def jload(p: Path):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def pct(num, den):
    return round(100.0 * num / den, 1) if den else None


def card_path(dr: Path, card_id: str):
    for d in ("cards", "cards_early"):
        if (dr / d / f"{card_id}.card.json").exists():
            return f"../{d}/{card_id}.card.json"
    return None


TITLES_NAME = "view/source_titles.json"
ESUMMARY = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
ESUMMARY_BATCH = 100      # ids per call
ESUMMARY_SLEEP = 0.5      # seconds between calls (>= 0.4: keyless E-utilities allow three requests per second)


def load_titles(dr: Path) -> dict:
    """PMID -> {"title","journal","year"}. Reads ONLY files (offline, deterministic): the tracked cache view/source_titles.json first,
    then the titles already fetched into join/pubmed_cache. Refresh the first with: repurposing_view.py titles --refresh"""
    out: dict = {}
    pc = dr / "join/pubmed_cache"
    if pc.exists():
        for f in sorted(pc.glob("*.json")):
            j = jload(f)
            if j.get("status") == "MATCH_FOUND" and j.get("title"):
                out[str(j.get("pmid"))] = {"title": j["title"], "journal": None, "year": None}
    p = dr / TITLES_NAME
    if p.exists():
        for k, v in (jload(p).get("titles") or {}).items():
            if v.get("title"):
                out[str(k)] = {"title": v["title"], "journal": v.get("journal"), "year": v.get("year")}
    return out


def cite_of(titles: dict, pmid) -> str | None:
    t = titles.get(str(pmid)) if pmid else None
    if not t:
        return None
    return f'{t["title"]}' + (f' ({", ".join(x for x in (t.get("journal"), t.get("year")) if x)})' if (t.get("journal") or t.get("year")) else "")


def referenced_pmids(dr: Path = None) -> list[str]:
    """Every PMID the cards and the needs point to (what the page prints a source line for)."""
    cur = build_payload(dr or DEFAULT_DR, "full")["cur"]
    ids = {p["id"] for c in cur["cands"] for p in c["pmids"]} | {str(o["pmid"]) for n in cur["needs"] for o in n["obs"] if o.get("pmid")}
    return sorted(ids)


def esummary_batch(ids: list[str], opener=None) -> dict:
    """ONE keyless NCBI esummary call for up to 100 ids. No e-mail, no tool parameter, no contact string of any kind."""
    import urllib.request
    from urllib.parse import urlencode
    url = ESUMMARY + "?" + urlencode({"db": "pubmed", "retmode": "json", "id": ",".join(ids)})
    req = urllib.request.Request(url, headers={"User-Agent": "legend-repurposing-view"})
    with (opener or urllib.request.urlopen)(req, timeout=60) as r:
        res = json.loads(r.read().decode("utf-8")).get("result") or {}
    out = {}
    for i in ids:
        e = res.get(i)
        if isinstance(e, dict) and e.get("title"):
            y = re.match(r"(\d{4})", str(e.get("pubdate") or ""))
            out[i] = {"title": " ".join(str(e["title"]).split()), "journal": e.get("source") or None, "year": y.group(1) if y else None}
    return out


def refresh_titles(dr: Path = None, ids: list[str] | None = None, fetch=None, sleep=None, refetch: bool = False) -> dict:
    """Fill view/source_titles.json for the referenced PMIDs that it does not hold (all of them with refetch=True)."""
    import time
    dr = dr or DEFAULT_DR
    path = dr / TITLES_NAME
    cache = jload(path) if path.exists() else {}
    have = cache.get("titles") or {}
    want = [i for i in (ids if ids is not None else referenced_pmids(dr)) if refetch or i not in have]
    fetch = fetch or esummary_batch
    nsleep = ESUMMARY_SLEEP if sleep is None else sleep
    for k in range(0, len(want), ESUMMARY_BATCH):
        if k:
            time.sleep(nsleep)
        have.update(fetch(want[k:k + ESUMMARY_BATCH]))
    doc = {"schema": "legend.wwox.source_titles/1", "source": "NCBI E-utilities esummary (db=pubmed), keyless, one call per 100 ids",
           "refresh": "python3 -B framework/scripts/repurposing_view.py titles --refresh", "titles": dict(sorted(have.items()))}
    path.write_text(json.dumps(doc, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    return doc


def source_rows(manifest: dict, stats: dict, summary: dict) -> list[dict]:
    """One row per catalogue source: state class, raw status, detail, retrieval time, version, licence."""
    out = []

    def sstate(k):
        v = (summary.get("source_states") or {}).get(k)
        if isinstance(v, dict):
            return v.get("state"), v.get("detail")
        return v, None

    ver = (stats.get("source_verification") or {})
    names = sorted((set((manifest.get("sources") or {}).keys()) | set((summary.get("source_states") or {}).keys())) - {"dgidb_note"})
    for k in names:
        m = (manifest.get("sources") or {}).get(k, {})
        la = m.get("last_attempt") or {}
        data = m.get("data") or {}
        sum_status, sum_detail = sstate(k)
        status = la.get("status") or sum_status or "NOT_RECORDED"
        if sum_status and classify_state(sum_status) != "ok" and classify_state(status) == "ok":
            status = sum_status  # the module's own summary says not OK: never display OK
        out.append({
            "id": k, "name": m.get("name", k), "status": status, "state_class": classify_state(status),
            "summary_status": sum_status, "summary_detail": sum_detail,
            "detail": sum_detail if (sum_detail and classify_state(sum_status) != "ok") else la.get("detail"), "attempt_utc": la.get("utc"),
            "retrieved_utc": data.get("retrieved_utc") or (((stats.get("sources") or {}).get(k) or {}).get("retrieved_utc")),
            "version": data.get("version") or (((stats.get("sources") or {}).get(k) or {}).get("version")),
            "licence": m.get("licence") or (((stats.get("sources") or {}).get(k) or {}).get("licence")),
            "terms": m.get("terms"),
            "problems": (ver.get(k) or {}).get("problems") or data.get("problems") or [],
        })
    return out


# ------------------------------------------------------------------ data boundary (full | shareable)
ALLOW_TEXT_PATHS = ("withheld_phrase", "file_token_replacement", "regeneration_text")


def allow_leaves(allow: dict) -> dict:
    """English shareability-policy wording that readers see."""
    pol = allow.get("prose_policy") or {}
    out = {f"ALLOW.{k}": pol[k] for k in ALLOW_TEXT_PATHS if isinstance(pol.get(k), str)}
    out.update({f"ALLOW.input_labels.{k}": v for k, v in (pol.get("input_labels") or {}).items() if isinstance(v, str)})
    return out


def load_allowlist(dr: Path) -> dict:
    p = dr / "view/shareable_sources.json"
    allow = jload(p) if p.exists() else {"dgidb_claim_sources": {}, "name_sources": {}, "access_scope_prefixes": {}, "own_text": {"allowed": True}}
    lang = CUR["lang"]
    CUR["unswap"] = []
    CUR["swaps"] = []
    if lang != "it" and isinstance(allow.get("prose_policy"), dict):
        tr = TRANS.get(lang, {}).get("ui", {})
        swaps = {}                                                   # English wording -> wording in the page language, also inside the English replacement texts that quote it
        pol = dict(allow["prose_policy"])
        for key, it_text in allow_leaves(allow).items():
            found = tr.get(key)
            if found is None:
                MISSING.add((lang, key))
                continue
            swaps[it_text] = found
            if key.startswith("ALLOW.input_labels."):
                pol["input_labels"] = dict(pol.get("input_labels") or {}, **{key[len("ALLOW.input_labels."):]: found})
            else:
                pol[key.split(".", 1)[1]] = found
        allow = dict(allow, prose_policy=pol)
        CUR["swaps"] = sorted(((a_, b_) for a_, b_ in swaps.items() if b_ != a_), key=lambda t: -len(t[0]))
        CUR["unswap"] = sorted(((b_, a_) for a_, b_ in swaps.items() if b_ != a_), key=lambda t: -len(t[0]))      # page wording -> English wording, for the identity of a text only

        def sub(x):
            if isinstance(x, str):
                for a_, b_ in swaps.items():
                    if a_ in x:
                        x = x.replace(a_, b_)
                return x
            if isinstance(x, dict):
                return {k: sub(v) for k, v in x.items()}
            if isinstance(x, list):
                return [sub(v) for v in x]
            return x
        allow = {k: (sub(v) if k != "licence_texts" else v) for k, v in allow.items()}
    return allow


def assoc_tag(a: dict) -> str:
    """Provenance tag of one association row: 'ChEMBL' or 'DGIdb:<claim source>' (claim source read from the row, else from its limits text)."""
    if a.get("link_source") == "ChEMBL curated mechanism":
        return "ChEMBL"
    cs = a.get("claim_source")
    if not cs:
        for lim in a.get("limits") or []:
            m = re.search(r"claim source (\S+?)[;,]", lim)
            if m:
                cs = m.group(1)
                break
    return "DGIdb:" + (cs or "unknown")


def tag_allowed(tag: str, allow: dict) -> bool:
    return tag.startswith("DGIdb:") and tag[6:] in (allow.get("dgidb_claim_sources") or {})


def access_category_allowed(cat: str, allow: dict) -> tuple[bool, str | None]:
    """(embeddable, source label) for one per-compound access category in the shareable build (IT5 P13).
    A category is kept only when the catalogue states it from a class-A scope (openFDA NDC, MATRIX); 'experimental' (ChEMBL)
    and 'supplement' (DSLD) are withheld from individual compounds; 'unknown/unverified' is an absence statement, not source content."""
    if cat == "unknown/unverified":
        return True, None
    for label, spec in (allow.get("access_scope_sources") or {}).items():
        if cat in (spec.get("categories") or []):
            return spec.get("class") == "A", label
    return False, None   # a category no source claims is not embedded (fail closed)


def share_excluded_rows(ex: dict) -> dict:
    """Shareable: an excluded row is a DGIdb row (compound name + gene); only its catalogue identifier and the counts are kept (IT5 P13: the string audit found the names here)."""
    out = dict(ex)
    if "alias_risk_rows_unresolved" in out:
        out["alias_risk_rows_unresolved"] = [{"catalogue_id": x.get("catalogue_id")} for x in out["alias_risk_rows_unresolved"]]
    return out


FILE_TOKEN_RE = re.compile(r"(?<![\w/.-])(?:[\w.-]+/)*[\w.-]+\.(?:md|tsv|py|jsonl|json|csv|gz)(?:#[\w-]+)?")
PACKAGE_FILE_NAMES = {"README.md", "NOTICE.md", "COMPARISON.md", "manifest.json", "TEXT_PROVENANCE.json", "index.html"}


def scrub_file_tokens(text: str, allow: dict) -> str:
    """Shareable: a repository file name cannot be used outside the repository; it is replaced by a plain description."""
    rep = (allow.get("prose_policy") or {}).get("file_token_replacement") or "a repository record"
    return FILE_TOKEN_RE.sub(lambda m: m.group(0) if m.group(0) in PACKAGE_FILE_NAMES or m.group(0).startswith("class_b/") else rep, text)


def _map_strings(o, fn):
    if isinstance(o, dict):
        return {k: _map_strings(v, fn) for k, v in o.items()}
    if isinstance(o, list):
        return [_map_strings(v, fn) for v in o]
    return fn(o) if isinstance(o, str) else o


def apply_prose_policy(P: dict, allow: dict) -> dict:
    """Shareable data boundary for prose (IT5 P13 fix): explicit, exact redactions of sentences that state a class-B/C compound-target pair, a catalogue-only compound or a
    per-compound status from a class-B/C source (rule: shareable_sources.json prose_policy), then repository file names. A redaction that matches nothing is a build error."""
    pol = allow.get("prose_policy") or {}
    # cards: substring replacements over every string of the cards' subtree
    hits = Counter()

    def cards_fn(t):
        for i, r in enumerate(pol.get("card_substrings") or []):
            if r["find"] in t:
                hits[("card", i)] += 1
                t = t.replace(r["find"], r["replace"])
        return t
    P["cur"]["cands"] = _map_strings(P["cur"]["cands"], cards_fn)
    for i, r in enumerate(pol.get("card_substrings") or []):
        if not hits[("card", i)]:
            raise SystemExit(f"stale prose redaction (no card text contains it): {r['find'][:80]}")
    leads = [dict(d) for d in P["leads"]]
    for j, r in enumerate(pol.get("lead_fields") or []):
        d = next((x for x in leads if x["id"] == r["id"]), None)
        if d is None or not str(d.get(r["field"]) or "").startswith(r["expect_startswith"]):
            raise SystemExit(f"stale lead redaction: {r['id']}.{r['field']}")
        d[r["field"]] = r["replace"]
    for r in pol.get("lead_substrings") or []:
        d = next((x for x in leads if x["id"] == r["id"]), None)
        if d is None or r["find"] not in str(d.get(r["field"]) or ""):
            raise SystemExit(f"stale lead redaction: {r['id']}.{r['field']}")
        d[r["field"]] = d[r["field"]].replace(r["find"], r["replace"])
    for d in leads:   # record and card files are repository paths: described, not printed
        if d.get("card"):
            d["card"] = UI_IT["card_word"] + " " + Path(d["card"]).name.split(".")[0]
        if d.get("record"):
            d["record"] = "research log of the repository (not included in this package)"
    P["leads"] = leads
    t = P["tech"]
    t["regeneration"] = pol.get("regeneration_text") or "see the package README"
    labels = pol.get("input_labels") or {}
    t["generated_from"] = {labels.get(k, k): v for k, v in (t.get("generated_from") or {}).items()}
    t["catalog_file"] = dict(t.get("catalog_file") or {}, path=labels.get("catalog.jsonl.gz", "catalogo dei composti"))
    for k in ("leads", "tech", "cur", "needs", "funnel", "strings", "access", "observations", "dispositions", "level_defs", "excluded_detail", "card_leads"):
        P[k] = _map_strings(P[k], lambda x: scrub_file_tokens(x, allow))
    for k in ("leads_note", "pair_unit", "ranking_note", "no_probability"):
        if isinstance(P.get(k), str):
            P[k] = scrub_file_tokens(P[k], allow)
    return P


def read_associations(dr: Path) -> list[dict]:
    ap = dr / "coverage/associations.jsonl.gz"
    out = []
    if ap.exists():
        with gzip.open(ap, "rt", encoding="utf-8") as fh:
            for line in fh:
                out.append(json.loads(line))
    return out


def catalog_names(dr: Path, rep_ids: set) -> dict:
    """name_source and access-evidence scopes of the representative catalogue records (shareable mode only)."""
    out = {}
    with gzip.open(dr / "catalog/catalog.jsonl.gz", "rt", encoding="utf-8") as fh:
        for line in fh:
            e = json.loads(line)
            if e["id"] in rep_ids:
                out[e["id"]] = {"name_source": e.get("name_source"), "access": [(x.get("category"), x.get("scope") or "") for x in e.get("access") or []]}
    return out


# ------------------------------------------------------------------ curated layer
SCOPES = [  # code, label, glyph. Glyph + label always travel together; colour is never the only carrier.
    ("WWOX_EXPERIMENT_IN_DEE_SYSTEM", "WWOX experiment in a DEE system", "●"),
    ("WWOX_CLINICAL_CASE", "WWOX clinical case report (uncontrolled)", "◐"),
    ("WWOX_BIOLOGY_OTHER_CONTEXT", "WWOX biology in another context", "■"),
    ("OTHER_DISEASE_PRECEDENT", "Other-disease precedent", "▲"),
    ("COMPUTATIONAL_RESULT", "Computational result", "◆"),
    ("TARGET_ENGAGEMENT", "Enzyme or cell-free assay", "□"),
    ("EXTERNAL_DATABASE_RECORD", "External database record", "▤"),
    ("SAFETY_SIGNAL", "Safety signal", "!"),
    ("UNVERIFIED_HYPOTHESIS", "Unverified hypothesis", "?"),
    ("UNCLASSIFIED", "Scope not recorded at assertion level", "–"),
]
KIND_TO_SCOPE = {"readout_in_wwox_system": "WWOX_EXPERIMENT_IN_DEE_SYSTEM", "case_report_wwox_clinical": "WWOX_CLINICAL_CASE", "readout_other_disease": "OTHER_DISEASE_PRECEDENT",
                 "target_engagement_assay": "TARGET_ENGAGEMENT", "safety_signal": "SAFETY_SIGNAL"}
GOALS = {"deep_recovery": "Broad, durable recovery (restore the lost WWOX function)", "partial_benefit": "Useful partial benefit (drugs, supplements, diets)"}
ROUTE_TO_GOAL = {"RECUPERO_PROFONDO": "deep_recovery", "BENEFICIO_PRECOCE": "partial_benefit"}
TRACKS = {"A": "Track A: variant-independent (acts whatever the WWOX allele)", "B": "Track B: variant- or lesion-specific (an allele class, a splice site, a stop codon)"}
THREAD_TEXT = {
    "WWOX restoration": "Bring WWOX itself back: add the gene, correct the transcript, read through a stop codon, rescue a misfolded protein, or raise endogenous expression.",
    "Stress signalling and metabolism": "Cell-stress and energy pathways that look disturbed when WWOX is lost: integrated stress response, pyruvate and lactate handling, mitochondrial respiration, redox balance.",
    "Network excitability": "Why neurons fire too much: excitatory gain, weak inhibition, the chloride and GABA premise, T-type calcium channels.",
    "Signalling": "Growth and survival signalling that WWOX normally restrains: GSK3beta, Wnt/beta-catenin, mTOR and autophagy.",
    "Development and glia": "Brain development and support cells: myelin, progenitor proliferation (MYC), neuroinflammation and gliosis.",
    "Symptom-level": "Symptoms treated in their own right: seizures and spasms, blood glucose and growth.",
}
# ---------------------------------------------------------------------------------------------
# Research-priority positions (IT5 P11). One position per card AND per need. There is no global
# position of a card: the profile lists one position per need and the overview shows the SET of
# need-level positions. A position names the REASON a next study is interesting; it is not a rank,
# a score or a probability. All rules live in assign_need_position() so that they have one home.
# ---------------------------------------------------------------------------------------------
KIND_FAV, KIND_COUNTER, KIND_PREMISE = "favourable_hypothesis", "counter_evidence_clarification", "premise_missing"
GROUPS = [
    {"id": "F1", "kind": KIND_FAV, "label": "F1: Favourable hypothesis, controlled WWOX readout", "why": "Reason to study: a favourable result in a WWOX system, read against an untreated comparator of the same genotype from a full or partial text, with no null, unfavourable or mixed WWOX-system result beside it (rows outside WWOX are not part of this test and are shown as a tag), and a next step named. The page names the row that carries it; it is a reading-quality screen, not a size of effect."},
    {"id": "F2", "kind": KIND_FAV, "label": "F2: Favourable hypothesis, thin WWOX readout", "why": "Reason to study: a favourable result in a WWOX system, but uncontrolled (case reports, wild-type-only comparison) or of limited depth or specificity, with no null, unfavourable or mixed WWOX result beside it, and a next step named. The next study is to learn whether the signal is real."},
    {"id": "F3", "kind": KIND_FAV, "label": "F3: Favourable hypothesis from the target, intervention not tested in WWOX", "why": "Reason to study: the need has WWOX-system observations and the intervention has no readout in a WWOX system; what exists comes from other diseases or from target-engagement assays, with no counter-signal alone. A next step is named."},
    {"id": "C1", "kind": KIND_COUNTER, "label": "C1: Counter-evidence to clarify, null or unfavourable WWOX result", "why": "Reason to study: the only signed WWOX-system result is null or unfavourable. The next study is to learn whether that result is real (dose, timing, genotype, depth of reading), not to confirm a hope."},
    {"id": "C2", "kind": KIND_COUNTER, "label": "C2: Counter-evidence to clarify, mixed WWOX result", "why": "Reason to study: favourable and null or unfavourable WWOX results stand side by side for this need. The next study is to learn which one holds."},
    {"id": "C3", "kind": KIND_COUNTER, "label": "C3: Counter-evidence to clarify, harm or null signal from outside WWOX", "why": "Reason to study: no signed WWOX-system result, and what exists outside WWOX (other disease, safety, label) is harm or null with no favourable signal beside it. The next study is to learn whether that signal applies to WWOX."},
    {"id": "P1", "kind": KIND_PREMISE, "label": "P1: Premise missing, abstention", "why": "The card is an abstention: a datum is missing before any test can be designed. The missing datum is the first thing to obtain."},
    {"id": "P2", "kind": KIND_PREMISE, "label": "P2: Premise missing, no next step named", "why": "The card names no next step for this need, so no study can be put forward from it."},
    {"id": "P3", "kind": KIND_PREMISE, "label": "P3: Premise missing, nothing favourable recorded for this intervention on this need, or no WWOX-system observation on the need", "why": "No signed WWOX-system result of the intervention, no outside-WWOX counter-signal to clarify, and either no favourable support for the intervention recorded on this need or no WWOX-system observation on the need. The card links the need by mechanism only; what is missing is stated in the criteria."},
]
POS_BY_ID = {g["id"]: g for g in GROUPS}
GROUP_NOTE = ("Each candidate-need link has its own position, and the position states the REASON a study is interesting: a favourable hypothesis (F), a counter-evidence to clarify (C) or a missing premise (P). "
              "A card has no single position: its profile lists one per need, and the overview shows the set of need-level positions, never the best of them. "
              "The order in which positions are listed is a grouping by kind of reason, not a ranking; inside a position the order is alphabetical and means nothing. "
              "The criteria met and not met are printed with each position. There is no score, no probability and no cure ranking.")
# ---------------------------------------------------------------------------------------------
# Italian orientation texts (physician mode). DATA, not logic: the page reads them from the payload
# (D.ui) and from the server-side renderers; assets use {{key}} tokens. Scientific citations
# (titles, quotes, identifiers, source passages, compound names) are never translated.
# P13 (shareable package) reuses these dicts as they are.
# ---------------------------------------------------------------------------------------------
UI_IT = {
    # page frame
    "page_title": "WWOX: drugs and interventions to study",
    "h1": "WWOX: what to study, and on what evidence",
    "sub": "Research material, not medical advice nor a ranking of treatments. Level of the disease and of the reference genotype, no individual-level data.",
    "skip": "Skip to content",
    "src_share": "Shareable version: third-party rows are limited to the permitted list.",
    "src_full": "Complete local version: includes third-party rows, not for redistribution.",
    "nav_label": "Sections",
    "nav_overview": "Overview", "nav_threads": "Threads", "nav_charts": "Charts", "nav_navigate": "Explore", "nav_cards": "Cards",
    "nav_priority": "Priorities", "nav_compare": "Comparison", "nav_tech": "Technical details",
    "eg_detail_hint": "Select a node (click, Enter or Tab) to see its relations, their direction and type, and the sources.",
    "eg_rel_in": "Receives from",
    "eg_rel_out": "Leads to",
    "eg_rel_none": "No relation recorded for this node.",
    "eg_node_cards": "Card",
    "ft_found_link": "WWOX Foundation research",
    "eg_col_0": "WWOX observation",
    "eg_col_1": "Need",
    "eg_col_2": "Mechanism",
    "eg_col_3": "Intervention",
    "eg_col_4": "Evidence",
    "eg_col_5": "Experiment",
    "brand": "LEGEND",
    "brand_ctx": "Drug repurposing · WWOX-related encephalopathy",
    "brand_state": "Research preview, in development",
    "brand_state_title": "Priorities are curated and under review: they say which discriminating test is worth doing, not how well a treatment works.",
    "np_pri": "Research priorities",
    "np_bio": "Biology and mechanisms",
    "np_cmp": "Compounds and interventions",
    "np_evi": "Evidence and comparisons",
    "np_all": "All sections",
    "iv_link": "Link to this investigation",
    "source_limited": "Some sources have a limited status",
    "source_limited_tail": "A missing datum is not a conclusion about the biology.",
    "see_tech": "see the technical details",
    # overview
    "ov_h": "Overview",
    "need_gloss": "A “need” is a biological aim: an observed alteration in a WWOX system on which an intervention could act.",
    "ov_lead": "Which existing drugs, supplements, diets and other interventions are worth studying for the WWOX-related developmental and epileptic encephalopathy (WWOX-DEE)? This page shows what is observed in WWOX, what comes from other diseases or from predictions, what argues against, and which evidence is missing.",
    "warn_h": "To keep in mind",
    "warn_1": "Research material for discussion with the treating clinical team: it is not medical advice nor an indication of treatment.",
    "warn_2": "A priority letter says why an intervention is worth studying, not how well it works: it is not a score nor a probability.",
    "warn_3": "That a piece of information is missing (access, outcome, counter-evidence) does not mean that it is negative: it means that it has not been obtained.",
    "how_h": "How to read in four steps", "how_sum": "How to read the page",
    "how_1": "Choose a biological thread below.",
    "how_2": "Look at the reason for the priority: the letter F, C or P.",
    "how_3": "Open the candidate card for the six short answers.",
    "how_4": "Read the evidence that is missing and the informative next step.",
    "legend_h": "What the letters mean",
    "legend_note": "The letters are reasons, not grades. Each link between candidate and need has its own letter; a card may have more than one, and there is no “best” one.",
    "fam_F": "Favourable hypothesis to be verified",
    "fam_C": "Counter-evidence to be clarified",
    "fam_P": "Missing premise",
    "fam_F_txt": "a favourable result, in WWOX or from the target, justifies the study",
    "fam_C_txt": "a neutral, mixed or unfavourable result must be clarified before the hypothesis is considered",
    "fam_P_txt": "a datum is missing: it is the first thing to obtain",
    "facts_h": "In figures (each number has its own unit)",
    "unit_needs": "needs", "unit_threads": "biological threads", "unit_cards": "candidate cards", "unit_abst": "abstentions",
    "d_needs": "points where an alteration on which an intervention could act has been observed in a WWOX system",
    "d_threads": "groups of needs that share the same biology",
    "d_cards": "interventions, classes or axes already read and written up in a card",
    "d_abst": "cards that name the missing datum instead of a test",
    "unit_note": "A need is a biological question, a card is a written candidate, a record is a source entry, a family is a grouping of records: they are not summed nor compared as a single number.",
    "data_date": "Data updated to",
    "perimeter": "Perimeter",
    "perimeter_txt": "WWOX-DEE, reference genotype class; public literature and databases; no individual-level data.",
    "goals_h": "Two open possibilities, two separate dimensions",
    "goal_links": "Candidate–need links by letter (according to the aim of the need)",
    "goal_cross": "The {total} candidate–need links are all counted, each once, under the aim of the need; {cross} of them link a card and a need with different aims, which is why the number of cards of an aim and the number of its links do not coincide.",
    "goals_note": "Broad recovery and partial benefit are not added up and are not compared. The Track (A: variant-independent; B: specific to the variant or the lesion) is a third, independent field.",
    "goal_deep": "Broad and lasting recovery",
    "goal_partial": "Useful partial benefit",
    "goal_deep_long": "Broad and lasting recovery (restoring the lost WWOX function)",
    "goal_partial_long": "Useful partial benefit (drugs, supplements, diets)",
    "needs_with_aim": "Needs with this aim",
    "cards_with_aim": "Cards with this aim",
    "of_which_abst": "of which {n} abstentions",
    "track_field": "Track (separate field)",
    "track_none": "not indicated",
    "track_A": "Track A: variant-independent (acts whatever the WWOX allele)",
    "track_B": "Track B: variant- or lesion-specific (an allele class, a splice site, a stop codon)",
    "track_A_s": "Track A (variant-independent)", "track_B_s": "Track B (variant- or lesion-specific)", "track_none_s": "Track: not indicated in the card",
    # threads
    "th_h": "Biological threads: where to start",
    "th_note": "Each box summarises a group of needs that share the biology: the aim, the candidates, the reason for the priority, the type of evidence and the decisive gap.",
    "th_aim": "Aim",
    "th_needs_n": "needs",
    "th_deep": "of broad recovery", "th_partial": "of partial benefit",
    "th_cands": "Compounds and interventions to study",
    "th_cands_none": "no candidate card",
    "th_more": "more",
    "th_why": "Reason for the priority (one candidate–need link each)",
    "th_evid": "Type of evidence observed in the needs",
    "th_evid_none": "no observation recorded",
    "th_gap": "Decisive gap",
    "th_gap_wwox": "needs without any observation in a WWOX system",
    "th_gap_l4": "needs for which no intervention has an observed recovery in WWOX",
    "th_gap_card": "Missing datum declared in the card",
    "th_explore": "Explore this thread",
    "th_obs_note": "(volume of observations, not strength of evidence)",
    # charts
    "ch_h": "Charts: an overview",
    "ch_note": "Five charts only where they clarify. No chart measures efficacy: the number of biological pathways touched, of publications or of records enters no priority.",
    "g1_h": "1. From the catalogue to the cards: what is counted, in which unit",
    "g1_how": "How to read: each row has its own unit. The bars are to scale only within the same unit (records with records, families with families); cards are not a fraction of families.",
    "g1_records": "Catalogue records", "g1_families": "Families (groupings of those records)",
    "g1_fam_link": "Families with a listed target", "g1_fam_act": "Families with a stated action on a target of a need", "g1_cards": "Candidate cards",
    "g1_u_records": "records", "g1_u_families": "families", "g1_u_cards": "cards",
    "g1_rec_sub": "Same quantity in records: {link} records with a listed target; {act} records with a stated action on a target of a need.",
    "g1_share": "of the {den} families",
    "g1_note": "“Listed target” is a statement by a source about a target, not modulation and not recovery. “Stated action” says what the compound does on the target (inhibitor, agonist…): still a statement by a source, not evidence of an effect in WWOX. A family is not a distinct drug.",
    "g1_cards_note": "Different unit: compounds or interventions that have a written and read card.",
    "g2_h": "2. Access categories (predominantly US evidence)",
    "g2_how": "How to read: each bar is the share of the {den} catalogue records with that access category. The categories overlap (a record can have both OTC and prescription evidence), so the bars do not add up to the total.",
    "g2_unit": "records", "g2_of": "of", "g2_unknown": "without any access evidence",
    "g2_note": "Access evidence from openFDA and NIH DSLD (specific to the United States) and from ChEMBL and MATRIX (not specific to a country: for example the “investigational” status in ChEMBL does not indicate a country), at the retrieval dates given in the technical details. No country other than the United States was queried directly. “Unknown” means not obtained, not “unavailable”. It is not an approval, nor suitability for a person, nor a safety claim.",
    "acc_supplement": "supplement", "acc_OTC": "over the counter (OTC)", "acc_prescription": "prescription", "acc_experimental": "investigational", "acc_unknown/unverified": "unknown or unverified",
    "g3_h": "3. Needs by interventions: the letter of each link",
    "g3_how": "How to read: one table per thread. Rows: candidate cards; columns: needs. Each cell gives the letter and its meaning in words; the empty cell (·) means no link. Colour is never the only signal: the letter, the border and the text count.",
    "g3_cand": "Candidate", "g3_empty": "no link",
    "g3_cell_F1": "hypothesis, controlled WWOX readout", "g3_cell_F2": "hypothesis, weak WWOX readout", "g3_cell_F3": "hypothesis from the target, no test in WWOX",
    "g3_cell_C1": "counter-evidence: neutral or unfavourable WWOX readout", "g3_cell_C2": "counter-evidence: mixed WWOX readout", "g3_cell_C3": "counter-evidence from outside WWOX",
    "g3_cell_P1": "abstention: a datum is missing", "g3_cell_P2": "no next step", "g3_cell_P3": "premise missing",
    "g4_h": "4. Mechanism and candidates: which targets are touched by which compounds",
    "g4_how": "How to read: on the left the target, on the right the candidates for which a source states an action on that target. It is a statement by a source about the target, not an effect in WWOX. “Opposite” means contrary to the wanted direction for the need; “direction unresolved” means the wanted sign is not known.",
    "g4_target": "Target", "g4_cands": "Candidates and stated action", "g4_needs": "Needs on which the target is listed",
    "g4_none": "No stated action on a target is recorded in the cards.",
    "g4_none_share": "In this shareable version the actions stated by sources not included in the permitted list are not reported: this does not mean they do not exist. The full local version contains them.",
    "g4_note": "These are the catalogue rows linked to the cards; the number of biological pathways is not shown because it does not measure efficacy.",
    "act_down": "reduces", "act_up": "increases", "act_unresolved": "action unresolved",
    "cons_consistent": "consistent with the wanted direction", "cons_opposed": "opposed to the wanted direction", "cons_direction_unresolved": "direction unresolved",
    "g5_h": "5. What has been measured in a WWOX system and what has not",
    "g5_how": "How to read: for each need, four questions with an answer in text. “Yes” and “no” are not value judgements: they only say whether the datum exists in the registers.",
    "g5_need": "Need",
    "g5_c1": "Observations of the need in a WWOX system", "g5_c2": "Linked cards", "g5_c3": "Cards with an intervention readout in a WWOX system", "g5_c4": "Recovery observed in WWOX (level L4)",
    "g5_yes": "yes", "g5_no": "no", "g5_obs": "observations", "g5_obs1": "observation", "g5_cards": "cards", "g5_cards1": "card",
    "g5_note": "The count of observations is a volume, not a strength of evidence; “no” in the L4 column is not a negative result: no intervention has yet been observed to recover that need in WWOX.",
    # navigate
    "nv_h": "Explore: need, mechanism, compounds and interventions, evidence, next question",
    "nv_note": "Each row follows a biological need: what was observed, which mechanism could be moved, which candidate cards target it, what evidence exists and which question comes next. The filters apply to this section, to the cards, to the priorities and to the comparison.",
    "f_label": "Filters for the curated views",
    "f_thread": "Biological thread", "f_need": "Need", "f_access": "Access category (predominantly US evidence)", "f_country": "Evidence by country", "f_scope": "Type of evidence",
    "f_track": "Track", "f_goal": "Recovery aim", "f_status": "Research status", "f_q": "Search text",
    "f_q_ph": "name, id, ChEMBL id, need",
    "f_any_thread": "all threads", "f_any_need": "all needs", "f_any_access": "all categories", "f_any_country": "all", "f_any_scope": "all types", "f_any_track": "all Tracks", "f_any_goal": "all aims", "f_any_status": "all statuses",
    "f_reset": "clear the filters",
    "f_note": "Country: access evidence comes partly from US sources (openFDA, DSLD) and partly from sources not specific to a country (ChEMBL, MATRIX); no other country was queried directly, so the filter only separates “access evidence found” from “none obtained”. Aim: that of a need belongs to the need; that of a card is the purpose written in the card, and the two may differ.",
    "nv_c_need": "Need", "nv_c_mech": "Mechanism", "nv_c_comp": "Compounds and interventions", "nv_c_evid": "Evidence", "nv_c_next": "Next question",
    "nv_mech_lab": "Mechanism (what would be moved)",
    "nv_dir": "Intended direction", "nv_on": "subject", "nv_targets": "Targets", "nv_none": "none listed",
    "nv_uncertain": "uncertain sign: exploration only",
    "nv_comp_none": "no card ({n} catalogue families have a listed target; a list is not a candidate)",
    "nv_evid_none": "no observation recorded",
    "nv_evid_line": "{w} in a WWOX system (of which {c} uncontrolled clinical cases); counter-evidence entries on the need: {k}",
    "nv_next_none": "No candidate card indicates a next step for this need.",
    "nv_missing": "missing data",
    "nv_shown": "{a} of {b} needs shown",
    "nv_nomatch": "No need matches these filters (this is a result of the filter, not a conclusion).",
    "count_line": "{n1} of {n2} needs and {c1} of {c2} cards match the filters",
    "dir_restore": "restore", "dir_down": "reduce", "dir_up": "increase", "dir_uncertain": "uncertain",
    # cards
    "cd_h": "Candidate cards",
    "cd_shown": "shown",
    "cd_note": "Each card briefly answers six questions; the technical details and the full tables are one click further down. Evidence types are never merged: a WWOX experiment in a DEE system, WWOX biology in another context, a precedent from another disease, a computational result and an unverified hypothesis each have their own labels.",
    "cd_order": "Order", "cd_o_group": "by set of link letters, then A-Z", "cd_o_name": "A-Z",
    "cd_sel": "Selection",
    "cd_sel_none": "No card selected. Tick “select for comparison or export” on two to four cards.",
    "cd_sel_clear": "clear the selection", "cd_sel_export": "Export the selection (print / PDF)",
    "cd_none": "No card matches these filters.",
    "cd_pick": "select for comparison or export",
    "cd_export": "Export this card (print / PDF)",
    "cd_status": "Status", "cd_access": "Access (predominantly US evidence)", "cd_access_none": "Access: no catalogue identity or no evidence obtained",
    "cd_no_need": "no linked need",
    "cd_noscope": "No assertion about the intervention has an evidence type in this card.",
    "q1": "1. Why it is listed", "q2": "2. Result in WWOX", "q3": "3. External precedent or prediction", "q4": "4. Counter-evidence", "q5": "5. Missing evidence", "q6": "6. Next step",
    "q1_needs": "Needs it would address", "q1_noneed": "No need is linked to this card.",
    "q2_own": "This intervention, tried in a WWOX system", "q2_none": "The card records no outcome of this intervention in a WWOX system.",
    "q2_ctx": "Observations on the linked needs in WWOX systems (context: they may concern other interventions)", "q2_noctx": "The linked needs have no observations in WWOX systems.",
    "more_in_tech": "{n} more in the technical details.", "more_in_tech1": "{n} more in the technical details.",
    "q3_none": "None recorded.",
    "q4_note": "As written in the card (pro and con together, not itemised)",
    "q4_need": "Need", "q4_none": "No counter-evidence is listed in this card (absence in the card is not a negative result).",
    "q5_miss": "Missing data", "q5_nomiss": "No missing data indicated.", "q5_reopen": "Reopening condition",
    "q6_next": "Informative next step", "q6_none": "No next step is indicated (abstention or axis card).",
    "full_text": "full text",
    "pos_why_h": "Why it has this letter, need by need",
    "pos_for": "for",
    "tech_sum": "Technical details and complete tables",
    "tc_identity": "Identity and mechanism (as written in the card)", "tc_mech": "Mechanism", "tc_novelty": "Novelty and routes already known", "tc_pharm": "Pharmacology", "tc_cut": "… shortened in this edition: the full paragraph, with its limits, is in the full edition.", "tc_access": "Access",
    "tc_links_h": "All linked needs and why the letter is this one", "tc_need": "Need", "tc_pos": "Letter", "tc_crit": "Criteria",
    "tc_asserts": "Claims about the intervention in the card", "tc_scope": "Type of evidence", "tc_stmt": "Claim", "tc_sys": "System", "tc_depth": "Depth of reading", "tc_src": "Sources",
    "tc_obs": "Observations in the registers of the linked needs", "tc_against": "All the counter-evidence of the card", "tc_for": "Evidence in favour, as written in the card", "tc_notknown": "Not known",
    "tc_actions": "Catalogue actions on the targets of the needs (source statements, not modulation in a WWOX system)", "tc_target": "Target", "tc_action": "Action", "tc_rel": "Relation to the intended direction",
    "tc_sources": "Sources by public identifier", "tc_nosrc": "No public identifier is linked to this card.", "tc_compound_id": "compound identity",
    "tc_cardfile": "Card file (path in the repository, local use only)", "tc_assess": "Assessment", "tc_bridge": "summary of the direction",
    "q2_other": "Other material on WWOX (calculation on WWOX data, or a type of evidence not recorded in the card)",
    "ex_lim_card": "Limits written in the card (original text in English):",
    "tc_text_en": "Technical text taken from the card, in English; it may cite internal references (CLAIM n, A-xxx-n, T1, DL-…) that are not needed for reading and cannot be consulted outside the repository.",
    "opposed": "OPPOSED to the intended direction",
    "limits_note": "limits",
    # priority
    "pr_h": "Research priorities: what to study further, and why",
    "pr_note": "This is a grouping by the reason why a study is interesting, not an order of cards and not a ranking of efficacy: the number of publications, the number of biological pathways touched or an L4 cell do not enter into it. Each candidate–need link has its own position: favourable hypothesis (F), counter-evidence to clarify (C) or missing premise (P). The order of the positions is a grouping by type of reason; within a position the order is alphabetical and means nothing. The criteria met and not met are printed with each position.",
    "pr_view": "View", "pr_by_need": "by need", "pr_by_goal": "by recovery aim",
    "pr_sort": "Order within a group", "pr_s_az": "A-Z (no implied order)", "pr_s_wwox": "more outcomes in WWOX systems (a volume, not a strength)", "pr_s_counter": "more counter-evidence entries (a volume, not a verdict)",
    "pr_links": "links", "pr_link": "link",
    "pr_nolink": "No candidate link.",
    "pr_need_nocard": "No candidate card is linked to this need. For {n} catalogue families a target is listed, but it is a source statement and not a candidate.",
    "pr_axis_h": "Axis cards with no linked need", "pr_axis_note": "Endpoint or anchoring axes: no letter applies; they are listed so that the complete list remains reachable.",
    "pr_open": "open the profile", "pr_open_card": "open the candidate profile",
    "pr_goal_aim_diff": "the aim of the card differs from that of the need",
    "pr_reasons": "reasons for this position (criteria met and not met, and the facts that support them)",
    "pr_sum_wwox": "Outcome in WWOX", "pr_sum_counter": "Counter-evidence", "pr_sum_item": "entries", "pr_sum_item1": "entry", "pr_sum_prose": "in prose", "pr_sum_next": "Next step", "pr_next_yes": "indicated in the card", "pr_next_no": "not indicated",
    "pr_goal_needs": "needs with this aim", "pr_goal_links": "candidate–need links",
    "res_favourable": "favourable", "res_mixed": "mixed", "res_null": "neutral", "res_unfavourable": "unfavourable", "res_unresolved": "unresolved", "res_none": "no outcome in WWOX systems",
    "pr_w_counts": "outcomes in WWOX systems: {w}; neutral: {nul}; unfavourable: {unf}",
    "crit_met": "met", "crit_not": "not met",
    "tag_tool": "tool compound, not a candidate drug", "tag_outside": "counter-evidence from outside WWOX in {n} rows", "tag_wt": "{n} comparison(s) with wild type only, counted in no direction",
    "tag_qual": "next to an arm “not normalised to wild type”",
    # compare
    "cp_h": "Comparison of a few candidates",
    "cp_note": "Select two to four cards in the candidate cards section. Overlaps, complementary coverage and opposite actions are shown. Sharing a need, or covering different needs, never implies synergy.",
    "cp_pick": "Select two to four cards to compare them.",
    "cp_caption": "Comparison of {n} candidate cards",
    "cp_dim": "Dimension", "cp_aim": "Recovery aim", "cp_track": "Track", "cp_status": "Status and letters", "cp_needs": "Targeted needs (wanted direction)",
    "cp_actions": "Catalogue actions on the targets of the needs", "cp_scopes": "Evidence types (assertions in the card)", "cp_against": "Counter-evidence entries in the card", "cp_missing": "Missing datum",
    "cp_noact": "no catalogue action row (class, gene-based or axis card: the direction comes from the need register)",
    "cp_noscope": "none with an evidence type", "cp_prose": "prose only", "cp_none": "none", "cp_nostated": "not stated",
    "cp_overlap": "Overlap", "cp_all": "Needs shared by all selected cards", "cp_two": "Needs shared by at least two", "cp_tg": "Targets in common between the needs of two or more cards",
    "cp_comp": "Complementarity (different needs, not a joint effect)", "cp_alone": "— needs covered only by this card", "cp_nothing": "none: the other candidates already cover the same needs",
    "cp_opp_h": "Opposite actions", "cp_opp_none": "No opposite action is recorded among these cards, either in the catalogue rows or in the wanted directions of their needs. This is a statement about the available data, not a demonstration that none exists.",
    "cp_opp_acts": "acts on", "cp_opp_dir": "in the opposite sense to the wanted direction for", "cp_raises": "increases while", "cp_lowers": "reduces", "cp_on": "On", "cp_wanted_diff": "The wanted direction on {t} differs between needs",
    "cp_nosyn": "No synergy is inferred.", "cp_nosyn_txt": "Sharing a need, or covering different ones, says nothing about whether the interventions work together: interactions, doses and combined safety are not assessed here.",
    "cp_max": "At most four cards can be compared. Remove one first.",
    "cp_opp_word": "OPPOSITE",
    # export
    "ex_back": "Back to the view", "ex_print": "Print or save as PDF", "ex_dl": "Download as standalone HTML", "ex_n": "Cards exported: {n}. The links are public identifiers and remain valid outside this folder.",
    "ex_unknown": "Unknown card identifier.", "ex_title": "Export",
    "ex_card": "Card", "ex_data_date": "Data updated to", "ex_needs_rec": "needs register", "ex_cat_build": "catalogue version",
    "ex_perim": "Scope", "ex_perim_txt": "WWOX-related developmental and epileptic encephalopathy (WWOX-DEE), reference genotype class; public literature and databases only; no individual data. Research material for discussion with the treating clinical team: it is not medical advice, not a treatment recommendation, not a probability of benefit.",
    "ex_rationale": "Rationale", "ex_needs": "Needs addressed", "ex_evid": "Evidence, by type", "ex_ctx": "Observations recorded on the linked needs: context only, they may concern other interventions.",
    "ex_need_obs": "observation on the need", "ex_no_assert": "No assertion with an evidence type is recorded in the card.",
    "ex_counter": "Counter-evidence", "ex_counter_none": "None listed in the card (absence is not a negative result).", "ex_asw": "As written in the card",
    "ex_limits": "Limits", "ex_lim_1": "Association is not modulation, and modulation is not recovery; a precedent from another disease is not a WWOX result.",
    "ex_lim_2": "Evidence types remain separate and are never merged; shared sources are not independent confirmations.",
    "ex_lim_3": "Access categories are access evidence found in the sources (predominantly US) at the retrieval dates (not approval, not suitability for a person, not safety)",
    "ex_lim_4": "The text of the cards may cite internal repository references (for example “CLAIM 031”, “A-VGB-5”, “T1”, “DL-…”, “blind check”, “no receipt in the ledger”): they are not needed for reading and cannot be consulted outside the repository. Only the identifiers in the sources table are public.",
    "ex_miss": "Missing evidence and next experiment", "ex_next": "Next step", "ex_srcs": "Sources (public identifiers)",
    "ex_gen": "Generated by repurposing_view.py", "ex_share": "Shareable version: see the page footer for the sources included.", "ex_full": "Full local version: not for redistribution.",
    "ex_std_title": "WWOX candidate card",
    # IT6 P13: one-page synthesis (route #brief=)
    "cd_brief": "Brief (1 page)", "cd_sel_brief": "Brief (1 page) of the selection",
    "bf_title": "One-page brief", "bf_std_title": "One-page WWOX brief", "bf_card": "Card",
    "bf_n": "Briefs exported: {n}. One A4 page per card; the links are public identifiers and remain valid outside this folder.",
    "bf_f1": "Question (the need)", "bf_f2": "Candidate / intervention", "bf_f3": "WWOX result", "bf_f4": "External precedent", "bf_f5": "Counter-evidence, by category",
    "bf_f6": "Missing datum", "bf_f7": "Next step", "bf_f8": "Essential sources (at most 5)",
    "bf_f5_note": "order by category: first safety and harm, then neutral or unfavourable results in WWOX systems, then counter-evidence from outside WWOX; within the category, the order of the card; it is not a judgement of weight",
    "bf_counter_more": "{n} more in the card",
    "bf_data_date": "Data updated to", "bf_cat_build": "Catalogue built on", "bf_dates_note": "three different dates: the latest update of the research (cards, needs, cycle logs), the date of the needs register and the build of the compound catalogue",
    "bf_dossier": "Full dossier (3-4 pages, appendix)", "bf_dossier_open": "Open the full dossier",
    "bf_dossier_std": "In the standalone file the full dossier is not included: it opens from the main page with",
    "bf_warn": "Research material for discussion with the treating clinical team: it is not medical advice and not a ranking of treatments. Association is not modulation, and modulation is not recovery.",
    "bf_wwox_ctx": "No result of the intervention in a WWOX system; observation of the linked need",
    "bf_wwox_none": "No result recorded in a WWOX system",
    "bf_ext_none": "No external precedent recorded (absence is not a negative result)",
    "bf_counter_none": "No counter-evidence recorded in the card (absence is not a negative result)",
    "bf_missing_none": "No missing datum named by the card", "bf_next_none": "No next step in the card",
    "bf_src_none": "No source with a public identifier", "bf_unknown": "Unknown card identifier.", "bf_no_need": "no linked need",
    # IT6 P13: small evidence graph (server-rendered SVG)
    "nav_chains": "Evidence chains",
    "eg_h": "Evidence chains: from observation to experiment",
    "eg_lead": "Five chains taken from the most recent work cycles, read from left to right: observation in a WWOX system, need, mechanism, intervention, evidence, experiment. It is not a knowledge network and does not measure efficacy: it shows what each step rests on and what is missing.",
    "eg_note_en": "Node labels are scientific text kept in the original language (English).",
    "eg_legend_h": "Legend", "eg_leg_line": "Edge type (line style and letter)", "eg_leg_nodes": "Line under the node: scope of the datum",
    "eg_leg_R": "experimental result: the cited experiment measured precisely that link",
    "eg_leg_I": "inference: reasoning or transfer from another context, not measured",
    "eg_leg_A": "association: co-occurrence, correlation or listing, without proof of modulation",
    "eg_scope_wwox": "WWOX system", "eg_scope_wwox_other": "WWOX, other context", "eg_scope_non_wwox": "outside WWOX (another disease or protein)",
    "eg_scope_computational": "analysis on public data", "eg_scope_proposed": "proposed, not performed", "eg_scope_none": "",
    "eg_state_astensione": "abstention", "eg_state_ipotesi": "hypothesis", "eg_state_non_risolto": "UNRESOLVED", "eg_unres": "UNRESOLVED",
    "eg_scroll": "The figure scrolls horizontally within itself; the page does not.",
    "eg_no_interactome": "A list of interactors (interactome) is never drawn as a causal edge.",
    "eg_table_sum": "Alternative text: edge table", "eg_th_from": "From", "eg_th_to": "To", "eg_th_type": "Type", "eg_th_src": "Source", "eg_th_note": "Note",
    "eg_svg_desc": "{n} nodes and {m} edges; the full list is in the edge table below the figure.",
    "eg_date": "Chains written on", "eg_cue": "Scroll the figure horizontally to see all the columns →", "wo_brief": "At a glance", "bf_needs_rec": "Needs register of", "ex_n1": "Card exported: 1. The links are public identifiers and remain valid outside this folder.", "bf_n1": "Brief exported: 1. One A4 page per card; the links are public identifiers and remain valid outside this folder.", "eg_open_card": "open the profile",
    # IT6 P13: updated priorities and order of work
    "wo_h": "Verification plan by need",
    "wo_note": "A list by need, in the order of the needs register: it is not a work sequence, not a ranking of needs or of treatments and has no score. For each need: the reason for the next study (verify a hypothesis, clarify a counter-evidence or resolve a premise, coherent with the F, C, P positions of the need), a line in English, the question, the data that could resolve it, what would change and the feasibility actually known (“unknown” when it is not).",
    "wo_update": "Research update", "wo_catalogue": "Catalogue built on", "wo_dates_note": "two different dates: the first is the last update of this work order, the second the construction of the catalogue of the compounds",
    "wo_kind": "Reason for the next study", "wo_kind_v": "test a hypothesis", "wo_kind_c": "clarify counter-evidence", "wo_kind_p": "resolve a premise", "sec_funnel": "Funnel from the catalogue to those evaluated: what was counted, in which unit", "sec_access": "Distribution by access category", "sec_filters": "Filters for the full matrix", "sec_filters_note": "following sections", "sec_needs": "Needs: direction, Track, objective, evidence, levels, gaps", "sec_matrix": "Matrix: interventions and compound families x needs", "sec_prio": "Dispositions: one per pair, with reasons per criterion", "sec_leads": "Leads derived from the catalogue and their dispositions", "sec_limits": "Stated limits", "sec_tech": "Versions, sources, fingerprints and regeneration", "sec_footer": "Sources and licences", "dc_sum": "Deepened cases side by side", "dc_sum_short": "Deepened cases", "dc_n_note": "deepened cases are available in the local full edition; this edition does not report the compound names.", "dc_intro": "Each case answers the same questions. The level says what kind of support exists, not how promising the compound is: no level is an efficacy score and the coverage of a pathway describes connections, not a share of disease treated. A functional measurement may be non-specific (for example reducing seizures also in wild type). Unknown does not mean negative.", "dc_note_short": "In this edition the cases report the compound class and not the individual names. The external precedent and the pharmacological measurements (values and texts derived from ChEMBL, CC BY-SA 3.0, and from third-party works) remain in the local full edition: no potency value is reported here.", "dc_h_q": "Biological question and level", "dc_h_cls": "Compound class and action", "dc_h_cmp": "Compound and action", "dc_h_ev": "WWOX evidence", "dc_h_pharm": "Pharmacological measure and its limits", "dc_limits": "Limits:", "pl_sum": "Matching v3: compound, action, context and benefit — pilot", "sec_en_src": "The text of this section is written in English, the original language in which the group wrote it: it is not translated.", "sec_en_part": "Some passages of this section are in English, the original language in which the group wrote them: they are not translated.", "pl_intro": "Interpretations of the existing cards. Research priority and development requirements stay separate. Unknown does not mean negative; a class result is not proof for the single molecule. No efficacy score.", "pl_h_ctx": "Context and benefit", "pl_h_next": "Next research", "pl_h_req": "Requirements for development", "pl_benefit": "Hypothesised benefit:", "pl_why": "Why it emerged", "pl_support": "Supporting evidence", "pl_refute": "What could refute it", "pl_sources": "Sources and logic", "pl_despite": "Why it deserves research despite the unresolved requirements:", "pl_none": "no WWOX result attributed to this molecule", "wo_q": "Question", "wo_data": "Data that could resolve it", "wo_change": "What would change", "wo_feas": "Feasibility (only what is known)",
    "wo_date": "Date", "wo_upd": "Updated by", "wo_cards": "Cards involved", "wo_pos": "Positions of the need", "wo_no_pos": "no linked card",
    "ws_prevented_early_window": "prevention (early window)", "ws_recovered_post_onset_model": "recovery after onset (in a model only)",
    "ws_symptom_suppression_reversible": "reversible symptomatic suppression", "ws_unmeasured": "not measured",
    "wo_window": "Window of intervention", "bf_window": "Window of intervention",
    "wo_fig_unit": "Counting unit", "wo_fig_src": "Source", "wo_fig_tab": "Table of the values of the figure", "wo_fig_ev": "events", "wo_fig_tot": "total", "wo_fig_n": "n", "wo_fig_val": "value", "wo_fig_spr": "spread", "wo_fig_axis": "scale", "wo_see": "verification plan of this need", "wo_text_en": "Scientific text in English, as stored.", "wo_more": "Details: data, effect, feasibility",
    # technical drill-down
    "td_sum": "Technical details",
    "td_note": "Versions, fingerprints, regeneration command, source states and the complete screening of the catalogue. They are separate from the exploration above, in technical English, exhaustive and unordered: they are not lists of candidates.",
    "td_sources_h": "Source status",
    "td_full_h": "Full data level (the screening behind the curated view)",
    "td_full_note": "The following sections are the complete screening of the catalogue: funnel, access categories, needs, complete matrix of pairs, every priority disposition, leads, limits and technical details. They are exhaustive, unordered and are not lists of candidates. Technical text in English.",
    "td_cit_note": "Titles, citations and identifiers of the sources are reported in the original form.",
    # footer
    "ft_h": "Sources, licences and attribution",
    "ft_build": "version",
    "ft_embedded": "Included as content", "ft_counts": "Contribute only identifiers or counts (content not included)", "ft_rows": "association rows included",
    "ft_ids": "Bibliographic identifiers (PubMed, DOI, ChEMBL) are public identifiers of cited works; the titles shown come from PubMed records collected in the module. Nothing reported here is medical advice.",
    "ft_version": "version",
    "ft_idsrc": "Identifiers and bibliographic facts (no third-party content beyond the identifier)",
    "ft_classb": "Share-alike content distributed in a separate file, not on this page",
    "ft_classb_note": "ChEMBL content (CC BY-SA 3.0) is not embedded in this page: the ChEMBL records and the curated mechanisms of the compounds on the cards are in a separate file, with its own licence text and its own credit line. This page and that file are distributed together but not merged.",
    "ft_classb_where": "File in the package:",
    "ft_note_share": "Shareable version: a third-party row is included only if its provenance is in the repository's list of permitted sources. Everything else appears as an identifier or a count. No attribution has been removed. Licences and attributions are reported in their original form.",
    "ft_note_full": "Full local version: includes third-party rows (ChEMBL, DGIdb, openFDA, MATRIX) under their terms; rows derived from DGIdb are not authorised for public distribution and ChEMBL content is CC BY-SA 3.0. Use the shareable version for circulation.",
    # misc
    "chip_goal": "Aim",
    "pub_year": "year",
    "ui_lang_note": "Orientation texts in English; titles, citations, identifiers, source passages and compound names remain in the original form.",
}

UI_IT7 = {
    # navigation
    "nav_selection": "Selection", "nav_hyp": "Hypotheses compared", "nav_pred": "Test and contexts",
    "sec_print": "Print this section (A4)", "sec_title": "Section", "sec_unknown": "Unknown section.",
    # selection funnel
    "sel_h": "Selection of compounds: from the catalogue to the next test",
    "sel_lead": "A funnel built from measured units, in this order: catalogued, usable with a calculation, actually evaluated, pertinent by mechanism, ready for a named test. Each indicator states its unit and its denominator; unknown or excluded compounds are counted with the reason. It is not a ranking and not a screen of the catalogue.",
    "sel_units": "Units. A record is a source entry (a salt or a stereoisomer each count once, and are not distinct drugs). A family is the “compound” of this census and the number of families is an upper bound of the distinct compounds, because source-only entries are never merged by name. A card is an intervention or a class studied, not a compound.",
    "sel_pv_h": "Present in the catalogue does not mean evaluated",
    "sel_pv_present_h": "Present in the catalogue", "sel_pv_present": "source entries and families listed: a presence in a list, not a judgement on the compound.",
    "sel_pv_eval_h": "Evaluated", "sel_pv_eval0": "by the two methods on the catalogue", "sel_pv_eval1": "families in the pilot comparison (exploratory subset, not a screen)", "sel_pv_eval2": "records with a pertinent readout in a WWOX system",
    "sel_c_ind": "Indicator", "sel_c_unit": "Unit", "sel_c_rec": "Records", "sel_c_fam": "Families", "sel_c_den": "Denominator", "sel_c_note": "What it means and what is missing",
    "sel_u_rf": "records and families", "sel_u_f": "families", "sel_u_r": "records", "sel_u_rows": "target rows", "sel_u_cards": "cards", "sel_u_needs": "needs",
    "sel_of": "of", "sel_testable": "of the testable", "sel_all": "of the total", "sel_pilot": "of the pilot subset",
    "sel_s_catalogued": "1. Catalogued", "sel_s_usable": "2. Usable with a calculation", "sel_s_evaluated": "3. Actually evaluated", "sel_s_pertinent": "4. Pertinent by mechanism", "sel_s_ready": "5. Ready for a named test",
    "sel_i_catalogued": "Catalogued", "sel_n_catalogued": "The families are an upper bound: the same drug may appear as a ChEMBL family and as a source-only family.",
    "sel_i_source_only": "of which source-only families, identity unresolved", "sel_n_source_only": "They are never merged by name.",
    "sel_i_l1": "With at least one target row", "sel_n_l1": "A row of curated mechanism or interaction: it is a presence in a database.",
    "sel_i_l2": "With documented action, passing the anti-artefact rules", "sel_n_l2": "The action is what the source declares, not necessarily a pharmacological modulation: immunisation antigens, exogenous proteins and sequestering agents are also admitted.",
    "sel_i_mnet": "Usable by the network method (M-net): signed action on a human target with a stable identifier", "sel_n_mnet": "A sign declared by the source, not measured: it is not potency and not relevance to WWOX.",
    "sel_i_mnet_corr": "of which with a row corroborated by ChEMBL or GtoPdb", "sel_n_mnet_corr": "The three sources are not independent votes: they overlap.",
    "sel_i_mnet_dgidb_only": "of which entries from DGIdb alone, mode unknown", "sel_n_mnet_dgidb_only": "An antibody or a peptide is not distinguished from a small molecule; the DGIdb lists are taken as declared.",
    "sel_i_rows_excluded": "Target rows excluded by the anti-artefact rules", "sel_n_rows_excluded": "Reasons: identity not confirmed, source artefacts, alias risk.",
    "sel_i_msig_testable": "Testable by the signature method (M-sig): they have a structural key", "sel_n_msig_testable": "It is the correct denominator for the M-sig shares.",
    "sel_i_msig_unknown": "Unknown for M-sig: no structural key", "sel_n_msig_unknown": "It is not a negative result: without structure the signature cannot be searched. Reasons, in records:",
    "sel_b_dgidb_only": "DGIdb only", "sel_b_chembl_selected": "ChEMBL without structure", "sel_b_openfda_unii_only": "openFDA only", "sel_b_matrix_only": "MATRIX only",
    "sel_i_msig_any": "With a compound signature in any cell context (M-sig)", "sel_n_msig_any": "The share on the testable alone is the correct reading; the share on the total underestimates it because most cannot be tested.",
    "sel_i_msig_neural": "With a signature in cells of neural lineage (M-sig, strict definition)", "sel_n_msig_neural": "Neural cells of unknown genotype, no perturbation of WWOX, no glia, signatures mostly at a single concentration.",
    "sel_i_eval_methods": "Evaluated by the two methods across the whole catalogue", "sel_n_eval_methods": "Zero: “usable” is a requirement on the input, not a result; no compound was scored or ordered by the methods on the catalogue.",
    "sel_i_eval_p3": "Evaluated in the pilot comparison", "sel_n_eval_p3": "Families chosen for data availability among those of the pilot subset: this is NOT a screen of the catalogue. The result measures the opposition of a module in wild-type neural cells, not an effect in cells lacking WWOX.",
    "sel_i_eval_wwox_readout": "With a pertinent readout in a WWOX system", "sel_n_eval_wwox_readout": "Interventions with a pertinent WWOX observation: this is different from the score of the methods.",
    "sel_i_need_link": "With a documented link to a need (intervention target)", "sel_n_need_link": "Target association: it is neither a directional prediction nor an observed effect.",
    "sel_i_need_action": "of which with a declared action on a target of the need", "sel_n_need_action": "The action is declared by the source; the direction towards the need is resolved only where a role row allows it.",
    "sel_i_card_linked": "Families linked to a curated card", "sel_n_card_linked": "The subset that has a written hypothesis and a next step.",
    "sel_i_cards": "Curated cards", "sel_n_cards": "Interventions or classes, not compounds: they include diet, vectors and supplements.",
    "sel_i_cards_next": "Cards with a named next step (abstentions excluded)", "sel_n_cards_next": "“Ready for a named test” does not mean “recommended”: no compound is recommended and no individual-level data are used.",
    "sel_i_needs_plan": "Needs with an entry in the verification plan", "sel_n_needs_plan": "The plan follows the order of the needs register, without a ranking.",
    "sel_ov_h": "Overlap of the two methods (strict neural signature versus network), on the testable alone",
    "sel_ov_note": "In the “neither one nor the other” of the total also fall the compounds without a structural key, whose M-sig state is unknown and not negative: for this reason here the denominator is the testable alone.",
    "sel_ov_both": "both", "sel_ov_net": "network only", "sel_ov_sig": "signature only", "sel_ov_none": "neither", "sel_ov_den": "denominator",
    "sel_k_h": "What each number counts: biological links and experimental results",
    "sel_k_note": "Unit: cells (family or intervention × need) of the matrix; the levels are never summed and none is a share of disease treated.",
    "sel_k_l1": "Biological link: intervention target documented for the need (association)", "sel_k_l2": "Mechanistic coherence: direction coherent with the need / opposite / direction unresolved",
    "sel_k_l3": "Effect observed, of which in a WWOX system", "sel_k_l4": "Recovery observed in a WWOX system, of which experimental",
    "sel_warn_share": "A share of biological pathways or of linked targets is not a share of disease treated: a target link is a documented association, not a directional prediction nor an observed effect.",
    "sel_warn_prob": "No calibrated clinical probability is shown, because none has been validated; the model percentile is not shown at all.",
    # hypotheses
    "hyp_model_none": "no model position for this hypothesis",
    "hyp_axis": "Comparison of methods on the glycolysis/lactate axis: no demonstrated advantage, exploratory",
    "hyp_axis_note": "This concerns the ranking methods on the pilot subset, not a judgement on the compound: for this compound the model gives no position.",
    "hyp_r_firewalled": "Deliberately excluded from the comparison of methods because it has a curated card (so that the comparison could not be tuned to the compounds already discussed).",
    "hyp_r_not_compound": "It is not a compound with a target row: the network method does not apply.",
    "hyp_r_outside_question": "Outside the question of the comparison, which concerned a glycolysis/lactate transcript module: proteins, receptors and glia were not its subject.",
    "hyp_usable": "The compounds are in the census of the usable ones (they have the input a method requires) but have not been evaluated.",
    "hyp_intro_model": "Model position: what the comparison of methods says about this hypothesis (the predictive test, further below). Today it says nothing positive for any of the nine: “no position” means not evaluated, not rejected, and “no demonstrated advantage” concerns a method on the pilot subset, never a compound.",
    "hyp_key": "Key to the letters: F favourable hypothesis, C counter-evidence to be clarified, P missing premise; the number says where the support comes from (1 controlled in a WWOX system, 2 thin in WWOX, 3 from the target or from another disease). They are positions, not an order.",
    "ctx_d_higher": "higher", "ctx_d_lower": "lower", "ctx_d_no_resolvable_sign": "no resolvable sign", "ctx_d_UNKNOWN": "unknown", "ctx_d_higher_sign_only": "higher (sign only)",
    "ctx_d_lower_sign_only": "lower (sign only)", "ctx_d_lower_non_specific": "lower, non-specific", "ctx_d_set_dependent": "depends on the gene set", "ctx_d_sparse": "data too sparse",
    "ctx_d_at_null_edge": "at the edge of the noise", "ctx_d_changed_unsigned": "changed, unsigned", "ctx_c_note": "Note", "ctx_v_no_resolved_sign": "no resolved sign in the measured systems",
    "pred_ci_first": "90% confidence interval",
    "hyp_h": "Hypotheses compared: research priority, model position and observed evidence",
    "hyp_lead": "Nine hypotheses covering the two research aims and several types of intervention, chosen for coverage and not for merit. Three things remain separate, in distinct blocks: the research priority (position F, C or P and reason from the verification plan: it says where to take the next study, not whether the drug works), the model position and the evidence observed in a WWOX system. No combined score, no order.",
    "hyp_note_en": "The scientific text of the blocks is in English, as in the original comparison. Concentrations and percentages cited from the sources describe external studies: they are not a guide to dosing and are not WWOX evidence.",
    "hyp_prio": "Research priority", "hyp_prio_card": "card", "hyp_prio_on": "on the need", "hyp_plan": "Verification plan",
    "hyp_model": "Model position",
    "hyp_obs": "Evidence observed in a WWOX system", "hyp_dem": "Favourable: premise demonstrated", "hyp_opp": "Opposing: opposite effects or counter-evidence", "hyp_missing": "Missing: premise not demonstrated",
    "hyp_ext": "External precedents (they are not WWOX evidence)", "hyp_ctx": "Context of applicability", "hyp_track": "Track and genotype", "hyp_depth": "Depth of the benefit sought", "hyp_next": "Next experiment", "hyp_status": "Experiment status",
    "hyp_more": "Details: context, favourable, opposing and missing evidence, next experiment",
    "hyp_none_plan": "no entry in the plan",
    # predictive test
    "pred_h": "Predictive test: an exploratory comparison of methods", "pred_label": "EXPLORATORY: a computational result is not therapeutic efficacy",
    "pred_q": "Question", "pred_methods": "Methods", "pred_prereg": "Pre-registration", "pred_prereg_txt": "Question, methods, thresholds and criteria were registered before any evaluation value was opened; an amendment froze the inputs again, still before any was opened. No criterion was changed after a result.",
    "pred_universe": "Universe evaluated", "pred_universe_txt": "families with {s} signatures, chosen for data availability among the {p} of the pilot subset ({c} families in the catalogue): an exploratory subset, NOT a screen of the catalogue.",
    "pred_threshold": "Registered threshold and power", "pred_threshold_txt": "Threshold rho {t}; with {n} families the minimum detectable effect is about {m}: smaller effects are not excluded. “No advantage” means no detectable gain, not that the compounds do not act on the module.",
    "pred_verdict_h": "Verdict by method", "pred_c_cmp": "Comparison", "pred_c_verdict": "Verdict", "pred_c_num": "Numbers", "pred_c_reopen": "Reopens if",
    "pred_v_no_added_value": "no advantage demonstrated according to the preregistered criteria", "pred_v_not_detected_not_excluded": "effect not detected, not excluded", "pred_v_inconclusive": "inconclusive",
    "pred_limits_h": "Limits",
    "pred_methods_ids": "REF-1 unsigned reference; NET-EXT signed external-only network; NET-WWOX network with four duplicated HIF1A edges (already in the external network); SIG signature pathway",
    # contexts
    "ctx_h": "Comparison across contexts: concordances and discordances between systems with WWOX loss",
    "ctx_lead": "For each quantity, what the systems in which WWOX is lost show. Transcript level unless stated otherwise; contexts outnumber independent models.",
    "ctx_facts": "{cells} cells ({contexts} contexts × {quantities} quantities): {measured} with a measurement or a reported datum and {unknown} unknown. The unknowns are gaps, not zeros. Counting models and not columns, the independent systems number about {models}.",
    "ctx_no_subgroup": "No patient subgroup is supported by these data: no response label, no computational group offered as a biomarker. The contexts are model systems, not patients.",
    "ctx_models_h": "Models", "ctx_c_q": "Quantity", "ctx_c_hi": "higher (no. of contexts)", "ctx_c_lo": "lower (no. of contexts)", "ctx_c_ns": "no sign (no. of contexts)", "ctx_c_unk": "unknown (no. of contexts)", "ctx_c_models": "models with resolved sign", "ctx_c_verdict": "Reading",
    "ctx_v_concordant": "concordant", "ctx_v_discordant": "discordant", "ctx_v_single_system": "single system", "ctx_v_no_data": "no data",
    "ctx_def": "The reading is derived from the rule, not assigned by hand. Discordant: resolved signs of opposite direction. Concordant: the same resolved sign in at least two models and none opposed. Single system: sign resolved in one model only. No resolved sign: the measured cells are all within the noise. No data: nothing is measured. A sign is “resolved” only if it is distinguishable from the noise by the criterion of the source, and models are counted, not columns. The cautious reading of the original document may be more conservative: the note on each row says so.",
    "ctx_full": "Full matrix (quantity × context)", "ctx_total": "Total",
}
UI_IT.update(UI_IT7)


POS_IT = {
    "F1": {"short": "favourable hypothesis, controlled WWOX readout",
           "label": "F1 · Favourable hypothesis, controlled WWOX readout",
           "plain": "A favourable result in a WWOX system, read against an untreated group of the same genotype from a full or partial text, with no neutral, unfavourable or mixed results in WWOX alongside it, and with a next step named. It is a check of reading quality, not the measurement of an effect."},
    "F2": {"short": "favourable hypothesis, weak WWOX readout",
           "label": "F2 · Favourable hypothesis, weak WWOX readout",
           "plain": "A favourable result in a WWOX system, but uncontrolled (clinical cases, comparison with wild type only) or of limited depth or specificity, with no neutral or unfavourable results alongside it. The study serves to understand whether the signal is real."},
    "F3": {"short": "favourable hypothesis from the target, not proven in WWOX",
           "label": "F3 · Favourable hypothesis from the target, not proven in WWOX",
           "plain": "The need has observations in WWOX systems, but the intervention has not been tested in WWOX; what exists comes from other diseases or from target assays, with no counter-signals. A next step is named."},
    "C1": {"short": "counter-evidence to be clarified, neutral or unfavourable WWOX readout",
           "label": "C1 · Counter-evidence to be clarified, neutral or unfavourable WWOX readout",
           "plain": "The only signed result in WWOX is neutral or unfavourable. The study serves to understand whether that result is real (dose, timing, genotype, depth of reading), not to confirm a hope."},
    "C2": {"short": "counter-evidence to be clarified, mixed WWOX readout",
           "label": "C2 · Counter-evidence to be clarified, mixed WWOX readout",
           "plain": "For this need, favourable results and neutral or unfavourable results in WWOX stand side by side. The study serves to understand which of the two holds."},
    "C3": {"short": "counter-evidence to be clarified, harm or neutral from outside WWOX",
           "label": "C3 · Counter-evidence to be clarified, harm or neutral signal from outside WWOX",
           "plain": "No signed result in WWOX; what exists outside WWOX (another disease, safety, label) is harmful or neutral, with no favourable signal alongside it. The study serves to understand whether this also applies to WWOX."},
    "P1": {"short": "missing premise, abstention",
           "label": "P1 · Missing premise, abstention",
           "plain": "The card is an abstention: a datum is missing before a test can be designed. The missing datum is the first thing to obtain."},
    "P2": {"short": "missing premise, no next step",
           "label": "P2 · Missing premise, no next step named",
           "plain": "The card names no next step for this need, so no study can be proposed from it."},
    "P3": {"short": "missing premise, no favourable element recorded",
           "label": "P3 · Missing premise, no favourable element recorded",
           "plain": "No signed result of the intervention in WWOX and no counter-evidence to be clarified from outside WWOX; in addition, either every favourable support recorded for this need is missing, or every observation of the need in WWOX systems is missing. The card links the need by mechanism only; what is missing is stated in the criteria."},
}
SCOPE_IT = {
    "WWOX_EXPERIMENT_IN_DEE_SYSTEM": "WWOX experiment in a DEE system",
    "WWOX_CLINICAL_CASE": "WWOX clinical case (uncontrolled)",
    "WWOX_BIOLOGY_OTHER_CONTEXT": "WWOX biology in another context",
    "OTHER_DISEASE_PRECEDENT": "Precedent in another disease",
    "COMPUTATIONAL_RESULT": "Computational result",
    "TARGET_ENGAGEMENT": "Enzymatic or cell-free assay",
    "EXTERNAL_DATABASE_RECORD": "Entry of an external database",
    "SAFETY_SIGNAL": "Safety signal",
    "UNVERIFIED_HYPOTHESIS": "Unverified hypothesis",
    "UNCLASSIFIED": "Type of evidence not recorded at the assertion level",
}
GOALS_IT = {"deep_recovery": "Broad and lasting recovery (restoring the lost WWOX function)", "partial_benefit": "Useful partial benefit (drugs, supplements, diets)"}
THREAD_IT = {
    "WWOX restoration": ("WWOX restoration", "Bringing back WWOX itself: adding the gene, correcting the transcript, overcoming a stop codon, rescuing a misfolded protein or increasing endogenous expression."),
    "Stress signalling and metabolism": ("Cellular stress and metabolism", "Stress and energy pathways that appear altered when WWOX is absent: integrated stress response, handling of pyruvate and lactate, mitochondrial respiration, redox balance."),
    "Network excitability": ("Network excitability", "Why neurons fire too much: excitatory gain, weak inhibition, the chloride and GABA premise, T-type calcium channels."),
    "Signalling": ("Growth and survival signalling", "Growth and survival pathways that WWOX normally restrains: GSK3beta, Wnt/beta-catenin, mTOR and autophagy."),
    "Development and glia": ("Development and glia", "Brain development and supporting cells: myelin, progenitor proliferation (MYC), neuroinflammation and gliosis."),
    "Symptom-level": ("Symptoms", "Symptoms treated in their own right: seizures and spasms, glycaemia and growth."),
}
NEED_IT = {
    "NEED-WWOX-GENE-ADDITION": "Restoring WWOX protein in neurons by adding the gene",
    "NEED-WWOX-SPLICE-CORRECTION": "Restoring the correct WWOX transcript in an allele with an altered canonical splice acceptor",
    "NEED-WWOX-PTC-READTHROUGH": "Overcoming a premature stop codon in a WWOX nonsense allele",
    "NEED-WWOX-MISSENSE-PROTEIN-RESCUE": "Rescuing a WWOX protein destabilised by a missense variant of the SDR domain",
    "NEED-WWOX-ENDOGENOUS-BOOST": "Increasing endogenous WWOX expression",
    "NEED-ISR-ATTENUATION": "Integrated stress response",
    "NEED-PDH-PYRUVATE-AXIS": "Entry of pyruvate into the Krebs cycle",
    "NEED-LACTATE-LDH": "Lactate and lactate dehydrogenase activity",
    "NEED-MITOCHONDRIAL-RESPIRATION": "Mitochondrial respiration and oxidative phosphorylation capacity",
    "NEED-EXCITATORY-GAIN-GLUTAMATE-RECEPTOR": "Network excitatory gain and burst discharges",
    "NEED-INHIBITORY-HYPOFUNCTION": "Inhibitory control",
    "NEED-GABA-CHLORIDE-GRADIENT": "Chloride gradient and GABA polarity",
    "NEED-SEIZURE-CONTROL-SYMPTOMATIC": "Control of seizures and spasms as a symptomatic need",
    "NEED-T-TYPE-CALCIUM": "Ethosuximide sensitivity of the provoked seizure in Wwox loss",
    "NEED-INTRINSIC-EXCITABILITY": "Depolarised resting potential, larger sag and rebound in Wwox-deficient pyramidal neurons (Ih current as a proposed node)",
    "NEED-MYELINATION": "Hypomyelination",
    "NEED-GSK3B-DEREPRESSION": "Derepression of GSK3beta",
    "NEED-WNT-BETA-CATENIN": "Elevated Wnt/beta-catenin signal in WWOX-deficient organoids",
    "NEED-MYC-PROGENITOR-PROLIFERATION": "Increase in MYC and shift in progenitor state in WWOX-deficient radial glia",
    "NEED-MTOR-AUTOPHAGY": "mTOR signalling and autophagy",
    "NEED-NEUROINFLAMMATION-GLIA": "Neuroinflammation and gliosis",
    "NEED-REDOX-NRF2": "Redox state and NRF2 tone (ROS, cytokines Il6/Il1b)",
    "NEED-REDOX-OXIDATIVE-STRESS": "Redox balance and reactive oxygen species",
    "NEED-SYSTEMIC-GLYCAEMIA-GROWTH": "Systemic metabolic decompensation",
}
STATUS_IT = {"abstention": "abstention", "hypothesis": "hypothesis", "controversial": "controversial", "deferred with reason": "deferred with reason"}
COUNTRY_IT = {"US evidence found": "access evidence found (predominantly US)", "no country evidence obtained": "no country evidence obtained"}
CRIT_IT = {
    "the card is not an abstention": "the card is not an abstention",
    "a next step is named": "a next step is named",
    "a signed result of the intervention in a WWOX system exists": "a signed result of the intervention in a WWOX system exists",
    "no null, unfavourable or mixed result in a WWOX system": "no neutral, unfavourable or mixed result in a WWOX system",
    "a favourable WWOX readout has an untreated same-genotype comparator": "a favourable WWOX readout has an untreated comparator of the same genotype",
    "a favourable WWOX readout is from a full or partial text reading": "a favourable WWOX readout comes from a full-text or partial-text reading",
    "a favourable WWOX readout carries no reading-limit flag": "a favourable WWOX readout carries no reading limit (depth, graphical reading, micrographs only, partial reading)",
    "a favourable WWOX readout carries no design-limit flag": "a favourable WWOX readout carries no experimental-design limit (instrumental compound, non-specific even in wild type, a single experiment, single case, no instrument, no knockout arm)",
    "the signed rows behind this position were read beyond abstract, query or unknown depth": "the signed rows behind this position were read beyond the abstract, the query or an unknown depth",
    "one and the same readout meets all four": "one and the same readout meets all four criteria",
    "an outside-WWOX harm or null signal stands without a favourable outside signal": "outside WWOX there is a harm or neutral signal, with no favourable outside signal",
    "some favourable support for the intervention is recorded on this need (other-disease readout or target-engagement assay)": "some favourable support for the intervention is recorded for this need (a readout in another disease or a target-engagement assay)",
    "the need has a WWOX-system observation": "the need has an observation in a WWOX system",
}

FAV_SIGNS = {"benefit", "partial_benefit", "normalised_vs_wild_type"}
CARRIER_SIGNS = {"benefit"}   # IT6 P2: a partial benefit (postponement, intermediate level) is favourable for the result but never carries F1
WWOX_KINDS = {"readout_in_wwox_system", "case_report_wwox_clinical", "genotype_comparison_vs_wild_type"}
OUT_KINDS = {"readout_other_disease", "safety_signal", "label_statement", "case_report_uninformative"}
# IT6 P2: how well the source was read is kept apart from how sound the experiment was; both weaken F1, only the page says which
READING_FLAGS = ("reading_depth", "graphical", "micrographs", "partial_read", "abstract_only")
DESIGN_FLAGS = ("tool_compound", "nonspecific", "one_experiment", "case_level", "no_instrument", "no_knockout_arm")
WEAK_FLAGS = READING_FLAGS + DESIGN_FLAGS
NOT_RECOVERY = "not_a_recovery_comparison"
FIRM_DEPTHS = {"complete_fulltext_read", "partial_fulltext_read"}


def classify_rows(rows: list[dict], depth_of: dict | None = None) -> dict:
    """Facts for one card x one need from pertinence rows (keys: assertion_id, evidence_kind, sign, flags, comparator). Pure."""
    depth_of = depth_of or {}
    w_all = [r for r in rows if r.get("evidence_kind") in WWOX_KINDS]
    # a wild-type-only comparison flagged not_a_recovery_comparison is listed but counts neither way
    w = [r for r in w_all if NOT_RECOVERY not in str(r.get("flags") or "")]
    o = [r for r in rows if r.get("evidence_kind") in OUT_KINDS]
    cnt = Counter(r.get("sign") for r in w)
    n_fav = sum(cnt[s] for s in FAV_SIGNS)
    n_null, n_unf, n_mix = cnt["null"], cnt["harm"], cnt["mixed"]
    if n_fav and not (n_null or n_unf or n_mix):
        result = "favourable"
    elif n_fav or n_mix:
        result = "mixed" if (n_null or n_unf or n_mix) else "favourable"
    elif n_unf:
        result = "unfavourable"
    elif n_null:
        result = "null"
    elif w_all:
        result = "unresolved"
    else:
        result = "none"
    firm, ctrl_any, deep_any, clean_r_any, clean_d_any, weak_r, weak_d, tool = [], False, False, False, False, set(), set(), False
    for r in w:
        fl = str(r.get("flags") or "")
        tool = tool or "tool_compound" in fl
        if r.get("sign") in CARRIER_SIGNS and r.get("evidence_kind") == "readout_in_wwox_system":
            controlled = str(r.get("comparator") or "").startswith(("untreated_same_genotype", "before_and_after"))
            deep = depth_of.get(r.get("assertion_id")) in FIRM_DEPTHS
            bad = [f for f in fl.split(";") if f and any(k in f for k in WEAK_FLAGS)]
            bad_r = [f for f in bad if any(k in f for k in READING_FLAGS)]
            bad_d = [f for f in bad if f not in bad_r]
            ctrl_any, deep_any, clean_r_any, clean_d_any = ctrl_any or controlled, deep_any or deep, clean_r_any or not bad_r, clean_d_any or not bad_d
            weak_r.update(bad_r)
            weak_d.update(bad_d)
            if controlled and deep and not bad:
                firm.append(r.get("assertion_id"))
    qualifiers = [r.get("assertion_id") for r in w_all if r.get("sign") == "not_normalised_vs_wild_type"]
    te = [r for r in rows if r.get("evidence_kind") == "target_engagement_assay"]
    o_fav = sum(1 for r in o if r.get("evidence_kind") == "readout_other_disease" and r.get("sign") in FAV_SIGNS)
    # IT6 P2: a target-engagement assay that shows no or poor engagement is counter-evidence like any other null (it was invisible: DR-E02-001/004)
    o_counter = sum(1 for r in o if r.get("sign") in ("harm", "null")) + sum(1 for r in te if r.get("sign") in ("harm", "null"))
    return {"result": result, "n_fav": n_fav, "n_null": n_null, "n_unf": n_unf, "n_mix": n_mix, "n_incomplete": sum(1 for r in w_all if r.get("sign") == "not_normalised_vs_wild_type"), "n_unresolved": cnt["unresolved"] + cnt["unquantified"],
            "n_wwox_rows": len(w_all), "n_counted_rows": len(w), "n_not_recovery": len(w_all) - len(w), "firm": firm, "ctrl_any": ctrl_any, "deep_any": deep_any, "clean_read_any": clean_r_any, "clean_design_any": clean_d_any, "weak_reading": sorted(weak_r), "weak_design": sorted(weak_d), "tool": tool, "qualifiers": qualifiers, "o_fav": o_fav, "o_counter": o_counter, "n_other_rows": len(o), "n_target_engagement": sum(1 for r in rows if r.get("evidence_kind") == "target_engagement_assay"),
            "n_engagement_fav": sum(1 for r in te if r.get("sign") in FAV_SIGNS)}


def display_facts(rows: list[dict], depth_of: dict | None = None) -> dict:
    """IT6 P2: facts that are SHOWN and never decide a position (kept out of classify_rows so that the guard hash covers decisions only).
    shallow_* = no signed row of that sign set was read beyond abstract, query or unknown depth; the sign set is the one that gives the position its family
    (F1/F2: favourable WWOX rows; C1/C2: null, harm or mixed WWOX rows; F3: favourable outside rows; C3: harm or null outside rows)."""
    depth_of = depth_of or {}
    w = [r for r in rows if r.get("evidence_kind") in WWOX_KINDS and NOT_RECOVERY not in str(r.get("flags") or "")]
    te = [r for r in rows if r.get("evidence_kind") == "target_engagement_assay"]
    o = [r for r in rows if r.get("evidence_kind") in OUT_KINDS] + te
    sets = {"F_w": [r for r in w if r.get("sign") in FAV_SIGNS], "C_w": [r for r in w if r.get("sign") in ("null", "harm", "mixed")],
            "F_o": [r for r in o if r.get("sign") in FAV_SIGNS and r.get("evidence_kind") in ("readout_other_disease", "target_engagement_assay")], "C_o": [r for r in o if r.get("sign") in ("harm", "null")]}
    shallow = {k: bool(v) and not any(depth_of.get(r.get("assertion_id")) in FIRM_DEPTHS for r in v) for k, v in sets.items()}
    n = {k: len(v) for k, v in sets.items()}
    downstream = sorted({r.get("assertion_id") for r in w if "endpoint_downstream_of_need" in str(r.get("flags") or "")})
    return {"shallow": shallow, "n_set": n, "downstream": downstream}


def card_compounds(cid: str, pert: list[dict], links: dict) -> set:
    """ChEMBL ids a card is about: those linked in catalog/card_links.json plus those named as the subject of its pertinence rows. Pure."""
    ids = {x["chembl_id"] for x in (links.get(cid) or {}).get("links", []) if x.get("chembl_id")}
    ids |= {r["subject"] for r in pert if r["card_id"] == cid and str(r.get("subject") or "").startswith("CHEMBL")}
    return ids


def sibling_counters(cid: str, nid: str, pert: list[dict], links: dict) -> dict:
    """IT6 P2: harm or null rows on the SAME need that other cards hold for a compound this card is also about. {other card: n rows}.
    A position is computed from the card's own rows; this makes visible what a sibling card of the same compound found on the need. Pure."""
    mine = card_compounds(cid, pert, links)
    out: dict = {}
    if not mine:
        return out
    for r in pert:
        if r["card_id"] == cid or r["need_id"] != nid or r.get("sign") not in ("harm", "null"):
            continue
        subj = str(r.get("subject") or "")
        theirs = {subj} if subj.startswith("CHEMBL") else card_compounds(r["card_id"], pert, links)
        if theirs & mine:
            out[r["card_id"]] = out.get(r["card_id"], 0) + 1
    return out


def assign_need_position(facts: dict, abstention: bool, has_next_step: bool, need_has_wwox_obs: bool) -> tuple[str, list[tuple[str, bool]]]:
    """THE rule: (position id, criteria as (plain-words statement, met)) for one card x one need. No score, no best-of-needs.
    facts is the output of classify_rows. Order of tests: abstention; no next step; the WWOX-system result; what exists outside WWOX; the need's own observations."""
    res = facts["result"]
    crit = [("the card is not an abstention", not abstention), ("a next step is named", has_next_step)]
    if abstention:
        return "P1", crit
    if not has_next_step:
        return "P2", crit
    crit += [("a signed result of the intervention in a WWOX system exists", res in ("favourable", "mixed", "null", "unfavourable"))]
    if res in ("favourable", "mixed", "null", "unfavourable"):
        crit += [("no null, unfavourable or mixed result in a WWOX system", res == "favourable")]
        if res == "favourable":
            firm = bool(facts["firm"])
            crit += [("a favourable WWOX readout has an untreated same-genotype comparator", facts["ctrl_any"]),
                     ("a favourable WWOX readout is from a full or partial text reading", facts["deep_any"]),
                     ("a favourable WWOX readout carries no reading-limit flag" + (" (found: " + ", ".join(facts["weak_reading"]) + ")" if facts["weak_reading"] else ""), facts["clean_read_any"]),
                     ("a favourable WWOX readout carries no design-limit flag" + (" (found: " + ", ".join(facts["weak_design"]) + ")" if facts["weak_design"] else ""), facts["clean_design_any"]),
                     ("one and the same readout meets all four", firm)]
            return ("F1" if firm else "F2"), crit
        return {"mixed": "C2", "null": "C1", "unfavourable": "C1"}[res], crit
    support = facts["o_fav"] + facts["n_engagement_fav"]   # IT6 P2: C3 and F3 now read the same support (a favourable engagement assay is a favourable outside signal)
    crit += [("an outside-WWOX harm or null signal stands without a favourable outside signal", facts["o_counter"] > 0 and support == 0)]
    if facts["o_counter"] > 0 and support == 0:
        return "C3", crit
    crit += [("some favourable support for the intervention is recorded on this need (other-disease readout or target-engagement assay)", support > 0), ("the need has a WWOX-system observation", need_has_wwox_obs)]
    return ("F3" if (need_has_wwox_obs and support > 0) else "P3"), crit


def overview_positions(links: dict) -> list[str]:
    """The overview of a card: the SET of its need-level positions, in the fixed display order of GROUPS. Never a single winner."""
    have = {l["group"] for l in links.values()}
    return [g["id"] for g in GROUPS if g["id"] in have]


# 2026-11-20 (IT, via ADV): the card page clipped a card's pharmacology paragraph at 360 characters; 14 of the 30 cards are longer (8 above 900, the longest 2,351), and for 12 of the 14 the cut-off text holds
# caveat sentences (up to 10 per card). The FULL edition shows every card in full (8,000; the longest paragraph, F02, grew from 2,351 to 4,509 characters during 2026-11-20 as packet changes added text, and
# `CheckAndClip` fails if any full-edition paragraph is cut). The SHAREABLE edition stays at 360 (ADV interim decision, 2026-11-20, after F02 carried the name of a conditional-hypothesis agent beyond
# character 360 and `test_live_conditional_rows_are_never_qualified_and_shareable_names_stay_out` failed): the guard's name list is not changed, the public pages lose nothing they had, and whether the
# shareable build should redact such names at render so long paragraphs can be public, or show a 'full text in the full edition' marker, is an operator item. (The clip is in Python only.)
PHARM_CLIP = 8000                      # the full edition
PHARM_CLIP_SHAREABLE = 360             # the shareable edition (interim)


def clip(t, n=300):
    t = " ".join(str(t or "").split())
    if len(t) <= n:
        return t
    cut = t[:n]
    i = max(cut.rfind(". "), cut.rfind("; "))
    if i > n * 0.5:
        return cut[: i + 1]
    return cut[: cut.rfind(" ")] + " …"


def pharm_view(text, shareable: bool) -> dict:
    """The card's pharmacology paragraph as the page shows it. The full edition shows it whole (PHARM_CLIP). The shareable edition keeps the interim clip, and whenever the paragraph is cut it says so:
    `pharm_cut` makes the page print a translated notice after the text (2026-11-20, operator INTEGRATION: an unmarked cut left a favourable sentence without the qualifier that narrows it; 16 of the 19
    cut paragraphs ended at a sentence boundary with no sign that anything was hidden). The key exists only for a cut paragraph, so a paragraph shown whole is unchanged."""
    whole = " ".join(str(text or "").split())
    if not shareable:
        return {"pharm": clip(whole, PHARM_CLIP)}
    shown = clip(whole, PHARM_CLIP_SHAREABLE)
    if len(whole) <= PHARM_CLIP_SHAREABLE:
        return {"pharm": shown}
    return {"pharm": shown.rstrip(" …"), "pharm_cut": True}


PMID_RE = re.compile(r"PMID[\s:_]*(\d{6,8})")
DOI_RE = re.compile(r"\b(10\.\d{4,9}/[^\s\"'<>;,)\]]+)")


def short_need(label: str) -> str:
    t = re.split(r" \(|: ", label or "", maxsplit=1)[0]
    return clip(t, 90)


def pf(card: dict) -> dict:
    return card["input"].get("p4_card") or card["input"].get("p4_roadmap_fields") or {}


DEGRADED_LOOKUP_LIMITS = ("QUERY_ERROR is", "NO_MATCH_FOUND is", "Coverage is incomplete")


def limits_for_page(card: dict) -> list:
    """The card's limits for the page, which shows only the first few. The limit that says a source search FAILED, came back EMPTY or covered LESS than
    asked is written by the bridge after the generic limits, so it sat beyond the cut and never reached the reader (IT32 P12: a QUERY_ERROR card showed
    three generic lines). It is moved to the front, in its original order, when the label lookup is in one of those states; nothing is dropped or
    reworded, and a card whose lookup was complete or not attempted keeps the bridge's order."""
    limits = list(card.get("limits") or [])
    ll = card.get("label_lookup") or {}
    if ll.get("status") not in ("QUERY_ERROR", "NO_MATCH_FOUND") and ll.get("coverage") != "COVERAGE_INCOMPLETE":
        return limits
    front = [t for t in limits if str(t).startswith(DEGRADED_LOOKUP_LIMITS)]
    return front + [t for t in limits if t not in front]


def card_status(card: dict) -> tuple[str, str]:
    """(normalised research status, raw text). The early axis cards write the status in Italian-vocabulary prose; both are kept."""
    raw = str(pf(card).get("status") or ("abstention" if card.get("abstention") else "hypothesis"))
    t = raw.lower()
    if t.startswith("astension") or "abstention" in t:
        return "abstention", raw
    if "controvers" in t:
        return "controversial", raw
    if "deferred" in t:
        return "deferred with reason", raw
    if t.startswith("ipotesi") or "hypothesis" in t:
        return "hypothesis", raw
    return "other", raw


def load_cards(dr: Path) -> dict:
    cards = {}
    for d in ("cards", "cards_early"):
        if (dr / d).exists():
            for f in sorted((dr / d).glob("*.card.json")):
                cards[f.name[: -len(".card.json")]] = (jload(f), d)
    return cards


# ------------------------------------------------------------------ IT6 P13: one-page brief, small evidence graph, work order
GRAPH_NAME = "view/evidence_graph.json"
WORK_ORDER_NAME = "view/work_order.json"
GRAPH_SCHEMA = "legend.wwox.evidence_graph/1"
WORK_ORDER_SCHEMA = "legend.wwox.work_order/1"
GRAPH_COLUMNS = ["osservazione WWOX", "bisogno", "meccanismo", "intervento", "evidenza", "esperimento"]


def col_label(col: str) -> str:
    """The column names are keys of the chain files (Italian, validated); the reader sees them in the page language."""
    return UI_IT["eg_col_" + str(GRAPH_COLUMNS.index(col))]
EDGE_TYPES = ["risultato sperimentale", "inferenza", "associazione"]
EDGE_CODE = {"risultato sperimentale": "R", "inferenza": "I", "associazione": "A"}
NODE_SCOPES = ("wwox", "wwox_other", "non_wwox", "computational", "proposed", "none")
CHAIN_STATES = ("astensione", "ipotesi", "non risolto")
WO_KINDS = ["verificare un'ipotesi", "chiarire una controevidenza", "risolvere una premessa"]
KIND_OF_FAMILY = {"F": WO_KINDS[0], "C": WO_KINDS[1], "P": WO_KINDS[2]}
# The work-order `kind` is a data enum written in Italian (validated against WO_KINDS). It is never printed raw: each value has an interface string per page language
# (UI_IT wo_kind_v/c/p; 2026-11-20: the raw value reached the English, French, Spanish and German pages in 28 places).
KIND_KEY = {WO_KINDS[0]: "wo_kind_v", WO_KINDS[1]: "wo_kind_c", WO_KINDS[2]: "wo_kind_p"}
WO_KEYS = {"need", "kind", "question", "data", "would_change", "feasibility", "date", "updated_by", "cards", "docs", "window_state", "summary_it", "feasibility_it", "figure"}
FIG_KINDS = ("incidence", "values")
FIG_KEYS = {"title", "kind", "unit", "caption", "source", "rows", "value_unit", "spread_label"}
FIG_ROW_KEYS = {"incidence": {"label", "events", "total"}, "values": {"label", "n", "mean", "spread"}}
FIG_FORBIDDEN_RE = re.compile(r"score|rank|probab|p_?value|trend", re.I)
FIG_LABEL_MAX = 44
WINDOW_STATES = ("prevented_early_window", "recovered_post_onset_model", "symptom_suppression_reversible", "unmeasured")   # P7, rescue_window_it6 section 5: the 'window state' column
WINDOW_WORDING_RE = re.compile(r"early-window", re.I)   # a prevented/early-window state must be stated in the card or need wording itself
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
INTERACTOME_RE = re.compile(r"interactom|interactor|pull-?down|co-?ip\b", re.I)
NODE_LABEL_MAX = 150
BRIEF_SOURCES_MAX = 5


def allowed_kinds(groups) -> set:
    """Kinds of next study a need may carry, from the F/C/P positions the view assigns to it: a favourable hypothesis allows verifying it, counter-evidence allows clarifying it, a missing premise allows resolving it.
    A need with no card position has no hypothesis and no counter-evidence on record, so only its premise can be addressed."""
    kinds = {KIND_OF_FAMILY[g[0]] for g in groups if g and g[0] in KIND_OF_FAMILY}
    return kinds or {WO_KINDS[2]}


def _doc_problems(docs, dr, where) -> list[str]:
    errs = []
    if not isinstance(docs, dict) or not docs:
        return [f"{where}: docs must be a non-empty map id -> {{path, label}}"]
    for k, v in docs.items():
        if not isinstance(v, dict) or not v.get("label") or not v.get("path"):
            errs.append(f"{where}: doc {k!r} needs a path and a label")
        elif dr is not None and not (dr / v["path"]).exists():
            errs.append(f"{where}: doc {k!r} points to a file that does not exist: {v['path']}")
    return errs


def validate_evidence_graph(doc: dict, card_ids, need_ids, titles: dict, dr: Path | None = None) -> list[str]:
    """Problems of the hand-authored graph (empty list = valid). Every card id, need id and PMID must exist; every edge has a type from the closed list, a source id that exists, and goes forward through the
    columns; every chain has the six columns and is connected from an observation to an experiment; an interactome or list of interactors is never an endpoint of a causal edge."""
    errs: list[str] = []
    if doc.get("schema") != GRAPH_SCHEMA:
        errs.append(f"schema must be {GRAPH_SCHEMA}")
    if doc.get("columns") != GRAPH_COLUMNS:
        errs.append(f"columns must be exactly {GRAPH_COLUMNS}")
    if doc.get("edge_types") != EDGE_TYPES:
        errs.append(f"edge_types must be exactly {EDGE_TYPES}")
    docs = doc.get("docs")
    errs += _doc_problems(docs, dr, "graph")
    docs = docs if isinstance(docs, dict) else {}
    chains = doc.get("chains")
    if not isinstance(chains, list) or not chains:
        return errs + ["no chains"]
    seen_chain = set()
    card_ids, need_ids = set(card_ids), set(need_ids)
    for ch in chains:
        cid = ch.get("id")
        w = f"chain {cid!r}"
        if not cid or cid in seen_chain:
            errs.append(f"{w}: missing or duplicate chain id")
        seen_chain.add(cid)
        for k in ("title", "question"):
            if not ch.get(k):
                errs.append(f"{w}: {k} is empty")
        if ch.get("state") not in CHAIN_STATES:
            errs.append(f"{w}: state must be one of {CHAIN_STATES}")
        nodes: dict = {}
        for n in ch.get("nodes") or []:
            nid = n.get("id")
            if not nid or nid in nodes:
                errs.append(f"{w}: missing or duplicate node id {nid!r}")
                continue
            nodes[nid] = n
            if n.get("col") not in GRAPH_COLUMNS:
                errs.append(f"{w}/{nid}: column {n.get('col')!r} is not one of the six")
            lab = n.get("label")
            if not lab or len(lab) > NODE_LABEL_MAX:
                errs.append(f"{w}/{nid}: label empty or longer than {NODE_LABEL_MAX} characters")
            if n.get("scope") not in NODE_SCOPES:
                errs.append(f"{w}/{nid}: scope must be one of {NODE_SCOPES}")
            for c in n.get("cards") or []:
                if c not in card_ids:
                    errs.append(f"{w}/{nid}: dangling card id {c!r}")
            for x in n.get("needs") or []:
                if x not in need_ids:
                    errs.append(f"{w}/{nid}: dangling need id {x!r}")
            for p in n.get("pmids") or []:
                if str(p) not in titles:
                    errs.append(f"{w}/{nid}: PMID {p!r} is not in the source-title cache (unknown PMID)")
            if n.get("col") == "bisogno" and not n.get("needs"):
                errs.append(f"{w}/{nid}: a need node must reference a need id")
            if n.get("col") == "intervento" and not n.get("cards"):
                errs.append(f"{w}/{nid}: an intervention node must reference a card id")
        for col in GRAPH_COLUMNS:
            if not any(n.get("col") == col for n in nodes.values()):
                errs.append(f"{w}: no node in column {col!r}")
        idx = {c: i for i, c in enumerate(GRAPH_COLUMNS)}
        out_e: dict = {k: [] for k in nodes}
        in_e: dict = {k: [] for k in nodes}
        for e in ch.get("edges") or []:
            a, b = e.get("from"), e.get("to")
            we = f"{w} edge {a!r}->{b!r}"
            if a not in nodes or b not in nodes:
                errs.append(f"{we}: dangling node id")
                continue
            if e.get("type") not in EDGE_TYPES:
                errs.append(f"{we}: edge type {e.get('type')!r} is not one of {EDGE_TYPES}")
            src = str(e.get("source") or "")
            kind, _, sid = src.partition(":")
            if kind == "PMID":
                if sid not in titles:
                    errs.append(f"{we}: source PMID {sid!r} is not in the source-title cache (unknown PMID)")
            elif kind == "DOC":
                if sid not in docs:
                    errs.append(f"{we}: source document {sid!r} is not declared in docs")
            else:
                errs.append(f"{we}: an edge needs a source id, 'PMID:<id>' or 'DOC:<id>'")
            if idx.get(nodes[a].get("col"), 0) >= idx.get(nodes[b].get("col"), 0):
                errs.append(f"{we}: an edge must go forward through the columns")
            for nid in (a, b):
                nd = nodes[nid]
                if (nd.get("interactome") or INTERACTOME_RE.search(nd.get("label") or "")) and e.get("type") != "associazione":
                    errs.append(f"{we}: an interactome or a list of interactors is an association, never a causal edge ({nid})")
            out_e[a].append(b)
            in_e[b].append(a)
        for nid, nd in nodes.items():
            if not out_e[nid] and not in_e[nid]:
                errs.append(f"{w}/{nid}: node is on no edge")

        def reach(start, nxt):
            seen, stack = set(start), list(start)
            while stack:
                for m in nxt[stack.pop()]:
                    if m not in seen:
                        seen.add(m)
                        stack.append(m)
            return seen
        firsts = [k for k, n in nodes.items() if n.get("col") == GRAPH_COLUMNS[0]]
        lasts = [k for k, n in nodes.items() if n.get("col") == GRAPH_COLUMNS[-1]]
        fw, bw = reach(firsts, out_e), reach(lasts, in_e)
        for nid in nodes:
            if nid not in fw:
                errs.append(f"{w}/{nid}: not reachable from an observation")
            if nid not in bw:
                errs.append(f"{w}/{nid}: does not lead to an experiment")
    return errs


def _is_int(v) -> bool:
    return isinstance(v, int) and not isinstance(v, bool)


def _is_num(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and v == v and abs(v) != float("inf")


def validate_figure(fig, w: str) -> list[str]:
    """Problems of the optional small comparison figure of a work-order entry (counts or values given in the data; no score, rank, probability, p-value or trend)."""
    if not isinstance(fig, dict):
        return [f"{w}: figure must be an object"]
    errs: list[str] = []
    for k in sorted(set(fig) - FIG_KEYS):
        errs.append(f"{w}: figure has unknown field {k!r}")
    kind = fig.get("kind")
    if kind not in FIG_KINDS:
        errs.append(f"{w}: figure kind {kind!r} is not one of {FIG_KINDS}")
    for k in ("title", "unit", "caption", "source"):
        if not str(fig.get(k) or "").strip():
            errs.append(f"{w}: figure {k} is empty")
    if not re.search(r"independent", str(fig.get("caption") or ""), re.I):
        errs.append(f"{w}: figure caption must state that units from one animal are not independent")
    if kind == "values":
        for k in ("value_unit", "spread_label"):
            if not str(fig.get(k) or "").strip():
                errs.append(f"{w}: figure of kind values needs {k}")
    rows = fig.get("rows")
    if not isinstance(rows, list) or not rows:
        return errs + [f"{w}: figure rows must be a non-empty list"]
    allowed = FIG_ROW_KEYS.get(kind, set())
    for i, r in enumerate(rows):
        rw = f"{w}: figure row {i + 1}"
        if not isinstance(r, dict):
            errs.append(f"{rw} must be an object")
            continue
        for k in sorted(r):
            if FIG_FORBIDDEN_RE.search(str(k)):
                errs.append(f"{rw}: field {k!r} is forbidden (no score, rank, probability, p-value or trend field exists)")
            elif k not in allowed:
                errs.append(f"{rw}: unknown field {k!r}")
        lab = str(r.get("label") or "").strip()
        if not lab:
            errs.append(f"{rw}: label is empty")
        elif len(lab) > FIG_LABEL_MAX:
            errs.append(f"{rw}: label longer than {FIG_LABEL_MAX} characters")
        if kind == "incidence":
            ev, tot = r.get("events"), r.get("total")
            if not (_is_int(ev) and _is_int(tot)):
                errs.append(f"{rw}: events and total must be integers")
            elif tot < 1 or ev < 0 or ev > tot:
                errs.append(f"{rw}: need 0 <= events <= total and total >= 1")
        elif kind == "values":
            if not (_is_int(r.get("n")) and r["n"] >= 1):
                errs.append(f"{rw}: n must be a positive integer")
            if not (_is_num(r.get("mean")) and _is_num(r.get("spread")) and r["spread"] >= 0):
                errs.append(f"{rw}: mean and spread must be finite numbers, spread >= 0")
    return errs


def validate_work_order(doc: dict, need_ids: list, groups_by_need: dict, card_ids, dr: Path | None = None, texts: dict | None = None) -> list[str]:
    """Problems of the hand-authored work order. Entries follow the order of the needs register (no ranking), the kind agrees with the F/C/P positions of that need, no score or rank field exists."""
    errs: list[str] = []
    if doc.get("schema") != WORK_ORDER_SCHEMA:
        errs.append(f"schema must be {WORK_ORDER_SCHEMA}")
    if doc.get("kinds") != WO_KINDS:
        errs.append(f"kinds must be exactly {WO_KINDS}")
    if not ISO_DATE_RE.match(str(doc.get("research_update") or "")):
        errs.append("research_update must be an ISO date")
    docs = doc.get("docs")
    errs += _doc_problems(docs, dr, "work order")
    docs = docs if isinstance(docs, dict) else {}
    texts = texts or {}
    if set(doc.get("window_states") or {}) != set(WINDOW_STATES):
        errs.append(f"window_states must be exactly {WINDOW_STATES}")

    def win_problems(items, key, w):
        out = []
        for it in items or []:
            st = it.get("state") if isinstance(it, dict) else None
            if st not in WINDOW_STATES:
                out.append(f"{w}: window state {st!r} is not one of {WINDOW_STATES}")
            elif st == "prevented_early_window" and key in texts and not WINDOW_WORDING_RE.search(texts[key]):
                out.append(f"{w}: state {st!r} is not backed by the wording of {key} (no 'early-window' statement)")
        return out
    for cid, cw in (doc.get("card_windows") or {}).items():
        if cid not in set(card_ids):
            errs.append(f"card_windows: dangling card id {cid!r}")
        errs += win_problems([{"state": x} for x in cw.get("states") or []], cid, f"card_windows {cid!r}")
        if not cw.get("states") or not str(cw.get("note") or "").strip():
            errs.append(f"card_windows {cid!r}: states and note are required")
    entries = doc.get("entries")
    if not isinstance(entries, list) or not entries:
        return errs + ["no entries"]
    pos = {n: i for i, n in enumerate(need_ids)}
    last, seen = -1, set()
    card_ids = set(card_ids)
    for e in entries:
        nid = e.get("need")
        w = f"work order {nid!r}"
        if nid not in pos:
            errs.append(f"{w}: dangling need id")
            continue
        if nid in seen:
            errs.append(f"{w}: duplicate entry")
        seen.add(nid)
        if pos[nid] <= last:
            errs.append(f"{w}: entries must follow the order of the needs register (no ranking)")
        last = max(last, pos[nid])
        for k in sorted(set(e) - WO_KEYS):
            errs.append(f"{w}: unknown field {k!r} (no score, rank or probability field exists)")
        for k in ("question", "data", "would_change", "feasibility", "summary_it", "feasibility_it"):
            if not str(e.get(k) or "").strip():
                errs.append(f"{w}: {k} is empty")
        if "not known" in str(e.get("feasibility")).casefold() and not re.search(
            r"\b(?:unknown|not known|not available)\b", str(e.get("feasibility_it")), flags=re.I
        ):
            errs.append(f"{w}: the short feasibility statement must preserve the unknown status")
        if any(re.search(r"\bnon nota\b", str(e.get(field)), flags=re.I) for field in ("feasibility", "feasibility_it")):
            errs.append(f"{w}: use English in both feasibility fields")
        if not ISO_DATE_RE.match(str(e.get("date") or "")):
            errs.append(f"{w}: date must be an ISO date")
        if e.get("kind") not in WO_KINDS:
            errs.append(f"{w}: kind {e.get('kind')!r} is not one of {WO_KINDS}")
        elif e["kind"] not in allowed_kinds(groups_by_need.get(nid) or ()):
            errs.append(f"{w}: kind {e['kind']!r} does not agree with the positions of the need {sorted(groups_by_need.get(nid) or [])}")
        if "figure" in e:
            figs = e["figure"] if isinstance(e["figure"], list) else [e["figure"]]
            if not figs:
                errs.append(f"{w}: figure list is empty")
            for fi, fg in enumerate(figs):
                errs += validate_figure(fg, w + (f" figure {fi + 1}" if len(figs) > 1 else ""))
        errs += win_problems(e.get("window_state"), nid, w)
        for it in e.get("window_state") or []:
            if not str(it.get("note") or "").strip():
                errs.append(f"{w}: every window state needs a note")
        for c in e.get("cards") or []:
            if c not in card_ids:
                errs.append(f"{w}: dangling card id {c!r}")
        for d in e.get("docs") or []:
            if d not in docs:
                errs.append(f"{w}: document {d!r} is not declared in docs")
    return errs


def resolve_graph(doc: dict, titles: dict) -> dict:
    """The graph as embedded in the page: document paths stay out (only labels), every edge source is resolved to a printable id and title."""
    docs = {k: v["label"] for k, v in doc["docs"].items()}
    chains = []
    for ch in doc["chains"]:
        edges = []
        for e in ch["edges"]:
            kind, _, sid = e["source"].partition(":")
            src = {"kind": kind, "id": sid, "label": f"PMID {sid}" if kind == "PMID" else docs[sid], "title": titles[sid]["title"] if kind == "PMID" else None}
            edges.append({"from": e["from"], "to": e["to"], "type": e["type"], "source": e["source"], "src": src, "note": e.get("note") or ""})
        nodes = [{"id": n["id"], "col": n["col"], "scope": n["scope"], "label": n["label"], "pmids": [str(p) for p in n.get("pmids") or []], "cards": list(n.get("cards") or []),
                  "needs": list(n.get("needs") or []), "unresolved": bool(n.get("unresolved"))} for n in ch["nodes"]]
        chains.append({"id": ch["id"], "title": ch["title"], "state": ch["state"], "question": ch["question"], "nodes": nodes, "edges": edges})
    return {"date": doc.get("date"), "columns": list(GRAPH_COLUMNS), "edge_types": list(EDGE_TYPES), "docs": [{"id": k, "label": v} for k, v in docs.items()], "chains": chains}


def resolve_work_order(doc: dict, groups_by_need: dict) -> dict:
    docs = {k: v["label"] for k, v in doc["docs"].items()}
    entries = [{"need": e["need"], "kind": e["kind"], "question": e["question"], "data": e["data"], "would_change": e["would_change"], "feasibility": e["feasibility"], "date": e["date"],
                "updated_by": list(e.get("updated_by") or []), "cards": list(e.get("cards") or []), "docs": [{"id": d, "label": docs[d]} for d in e.get("docs") or []],
                "window_state": [dict(x) for x in e.get("window_state") or []], "summary_it": e["summary_it"], "feasibility_it": e["feasibility_it"],
                "positions": sorted(groups_by_need.get(e["need"]) or []), **({"figure": json.loads(json.dumps(e["figure"] if isinstance(e["figure"], list) else [e["figure"]]))} if e.get("figure") else {})} for e in doc["entries"]]
    return {"research_update": doc["research_update"], "kinds": list(WO_KINDS), "entries": entries, "window_states": list(WINDOW_STATES),
            "card_windows": {k: {"states": list(v["states"]), "note": v["note"]} for k, v in sorted((doc.get("card_windows") or {}).items())}}


def load_curated_docs(dr: Path, cands: list, cneeds: list, titles: dict, texts: dict | None = None) -> tuple[dict, dict]:
    """Reads and validates view/evidence_graph.json and view/work_order.json against the cards, the needs and the title cache. An invalid file is a build error, never a silent omission."""
    card_ids = [c["id"] for c in cands]
    need_ids = [n["id"] for n in cneeds]
    groups: dict = {n: set() for n in need_ids}
    for c in cands:
        for nid, l in c["links"].items():
            groups[nid].add(l["group"])
    out = []
    for name, fn, args in ((GRAPH_NAME, validate_evidence_graph, (card_ids, need_ids, titles, dr)), (WORK_ORDER_NAME, validate_work_order, (need_ids, groups, card_ids, dr, texts))):
        p = dr / name
        if not p.exists():
            raise SystemExit(f"{name} is missing: the evidence graph and the work order are part of the view")
        doc = jload(p)
        errs = fn(doc, *args)
        if errs:
            raise SystemExit(f"{name} is invalid:\n  " + "\n  ".join(errs))
        out.append(doc)
    return resolve_graph(out[0], titles), resolve_work_order(out[1], groups)


SAFETY_RE = re.compile(r"\b(safety|adverse|toxic\w*|harm\w*|MRI|neuropath\w*|pro-?convuls\w*|hepat\w*|serious|withdrawn|contraindicat\w*|tumou?r\w*)\b", re.I)
WWOX_NULL_RE = re.compile(r"(?=.*\b(?:Wwox|WWOX|knockout|organoid|null mouse)\b)(?=.*\b(?:null|no (?:effect|benefit|difference|change)|did not|not (?:recovered|reproduc\w+)|unfavourable|worse|failed|negative|ineffective)\b)", re.I | re.S)
PLACEHOLDER_RE = re.compile(r"^\s*see\b[^.]*\babove\.?\s*$", re.I)
ID_PAREN_RE = re.compile(r"\s*\([^()]*(?:CLAIM \d+|DL-[A-Z]+-\d+|HYP-\d{8}-\d+|MECHANISM_TRANSFER_FIREWALL|\bN-\d+\b|needs audit|\bmanifest\b)[^()]*\)")
ID_BARE_RE = re.compile(r"\b(?:(?:[Mm]ap )?N-\d+\b:?\s*|CLAIM \d+|DL-[A-Z]+-\d+|HYP-\d{8}-\d+|MECHANISM_TRANSFER_FIREWALL|DR-[A-Z0-9]+-\d+|[A-Z]-[A-Z]{2,4}-\d+)\b")
COUNTER_CATEGORIES = ("sicurezza e danno", "risultati nulli o sfavorevoli in sistemi WWOX", "controprove fuori da WWOX e limiti")


def scrub_ids(t: str) -> str:
    """Repository identifiers (CLAIM 031, DL-..., HYP-..., assertion ids) mean nothing outside the repository: they are dropped from the one-page text (the dossier keeps the card text whole)."""
    t = ID_PAREN_RE.sub("", str(t or ""))
    t = ID_BARE_RE.sub("", t)
    return re.sub(r"\s+([,.;:])", r"\1", re.sub(r"\s{2,}", " ", t)).strip()


def clip_sentence(t, n: int, hard: float = 3.0) -> str:
    """Shorten at a sentence boundary, never inside a sentence: the last boundary within n; else the end of the first sentence if it is within hard*n; only a single sentence longer than that is cut, at a clause."""
    t = " ".join(str(t or "").split())
    if len(t) <= n * 1.2:
        return t
    ends = [m.start() for m in re.finditer(r"(?<=[.;])\s+(?=[A-Z(\[0-9])", t)]
    within = [e for e in ends if e <= n]
    if within:
        return t[:within[-1]].rstrip()
    first = [e for e in ends if e <= n * hard]
    if first:
        return t[:first[0]].rstrip()
    if len(t) <= n * hard:
        return t
    cut = t[:int(n * hard)]
    i = max(cut.rfind("; "), cut.rfind(", "))
    return (cut[:i] if i > n * 0.5 else cut[:cut.rfind(" ")]).rstrip(",;") + " …"


def counter_category(text: str) -> int:
    """Deterministic category of a counter-evidence statement: 0 safety or harm signal, 1 null or unfavourable result in a WWOX system, 2 counter-evidence from outside WWOX and design limits."""
    if SAFETY_RE.search(text):
        return 0
    return 1 if WWOX_NULL_RE.search(text) else 2


def order_counter(items: list, flip: bool = False) -> list:
    """(category, text) items in category order; inside a category the stored order of the card, then of the need, is kept (stable sort). `flip` exists for the regression test only."""
    return sorted(items, key=lambda it: -it[0] if flip else it[0])


def make_brief(c: dict, nmap: dict) -> dict:
    """The one-page synthesis of a card: fields assembled from the card and its needs only (no new claim). Fallback sentences are Italian orientation text; everything else is the stored scientific text, shortened only at sentence boundaries."""
    U = UI_IT
    wsc = ("WWOX_EXPERIMENT_IN_DEE_SYSTEM", "WWOX_CLINICAL_CASE")
    order = sorted(c["needs"], key=lambda n: (len(nmap[n]["cards"]), n))
    obs = [o for n in order for o in nmap[n]["obs"]]
    w_obs = [o for o in obs if o["scope"] in wsc]

    def is_wwox_obs(o):
        return o["scope"] == "WWOX_BIOLOGY_OTHER_CONTEXT" or (o["scope"] == "COMPUTATIONAL_RESULT" and re.search(r"knock|wwox", str(o.get("model") or ""), re.I))

    def is_wwox_assert(a):
        return a["scope"] == "UNCLASSIFIED" and re.search(r"WWOX|WOREE", a.get("system") or "", re.I) and not re.search(r"NOT WWOX", (a.get("system") or "") + " " + (a.get("genotype") or ""), re.I)
    o_obs = [o for o in obs if o["scope"] not in wsc and not is_wwox_obs(o)]
    own = [a for a in c["asserts"] if a["scope"] in wsc]
    other = [a for a in c["asserts"] if a["scope"] not in wsc and a["scope"] != "SAFETY_SIGNAL" and not is_wwox_assert(a)]
    safety = [a for a in c["asserts"] if a["scope"] == "SAFETY_SIGNAL"]

    def fa(a, tgt=True):
        # the tested target or tool compound is named first: a result of d-APV on the NMDAR must not read as a result of the card's own intervention
        head = (clip(a["target"], 110) + ": ") if (tgt and a.get("target") and a["target"] not in a["text"]) else ""
        return head + a["text"] + (" – " + clip_sentence(a.get("note_full") or a["note"], 220) if a.get("note") else "") + (f" [{a['species']}]" if a.get("species") else "")
    if own:
        wwox = " | ".join(fa(a) for a in own[:2])
    elif w_obs:
        wwox = U["bf_wwox_ctx"] + ": " + clip_sentence(w_obs[0]["full"] or w_obs[0]["short"], 300)
    else:
        wwox = U["bf_wwox_none"]
    ext_items = [fa(a, False) for a in other[:2]] + [clip_sentence(o["full"] or o["short"], 260) for o in o_obs[:1]]
    external = " | ".join(ext_items[:2]) if ext_items else U["bf_ext_none"]
    items = []
    for a in c["asserts"]:
        if a["scope"] == "SAFETY_SIGNAL" or a.get("sign") == "harm":
            items.append((0, fa(a)))
        elif a.get("sign") == "null":
            items.append((1 if a["scope"] in wsc else 2, fa(a)))
    for t in list(c["against"]) + [t for n in order for t in nmap[n]["counter"]]:
        if not PLACEHOLDER_RE.match(str(t)):
            items.append((counter_category(str(t)), str(t)))
    seen, uniq_items = set(), []
    for cat, t in order_counter(items):
        k = re.sub(r"\W+", " ", t.lower())[:80]
        if k not in seen:
            seen.add(k)
            uniq_items.append((cat, t))
    if not uniq_items and c.get("against_note") and not PLACEHOLDER_RE.match(str(c["against_note"])):
        uniq_items = [(counter_category(str(c["against_note"])), str(c["against_note"]))]
    counter = [{"cat": cat, "category": COUNTER_CATEGORIES[cat], "text": scrub_ids(clip_sentence(t, 240, 1.5))} for cat, t in uniq_items[:3]]
    if not counter:
        counter = [{"cat": None, "category": None, "text": U["bf_counter_none"]}]
    more = max(0, len(uniq_items) - 3)
    pm: list[str] = []

    def add(p):
        if p and str(p) not in pm:
            pm.append(str(p))
    for a in own:
        [add(p) for p in a["pmids"]]
    for o in w_obs:
        add(o.get("pmid"))
    for a in other:
        [add(p) for p in a["pmids"]]
    for o in o_obs:
        add(o.get("pmid"))
    for a in safety:
        [add(p) for p in a["pmids"]]
    titled = {p["id"]: p for p in c["pmids"]}
    pm = [p for p in pm if p in titled and titled[p].get("title")] + [p for p in pm if p not in titled or not titled[p].get("title")]
    sources = [{"kind": "PMID", "id": p, "title": (titled.get(p) or {}).get("title"), "journal": (titled.get(p) or {}).get("journal"), "year": (titled.get(p) or {}).get("year")} for p in pm[:BRIEF_SOURCES_MAX]]
    if not sources:
        sources = [{"kind": "ChEMBL", "id": x, "title": None, "journal": None, "year": None} for x in c["chembl"][:BRIEF_SOURCES_MAX]]
    return {"wwox": scrub_ids(clip_sentence(wwox, 520)), "external": scrub_ids(clip_sentence(external, 340)), "counter": counter, "counter_more": more,
            "missing": scrub_ids(clip_sentence(c["missing"], 280)) if c.get("missing") else U["bf_missing_none"],
            "next": scrub_ids(clip_sentence(c["next_full"], 600)) if c.get("next_full") else U["bf_next_none"], "sources": sources}


# ------------------------------------------------------------------ IT7 P7: selection funnel, hypothesis comparison, predictive test, context concordance
P2_DIR, P3_DIR, P4_DIR, P5_DIR = "usable_compounds_it7_p2_20261029", "network_comparison_it7_p3_20261029", "context_differences_it7_p4_20261029", "pharmacological_comparison_it7_p5_20261029"
PRED_NAME, CTX_NAME = "view/predictive_test.json", "view/context_verdicts.json"
PRED_SCHEMA, CTX_SCHEMA = "legend.wwox.predictive_test/1", "legend.wwox.context_verdicts/1"
VERDICT_CODES = ("no_added_value", "not_detected_not_excluded", "inconclusive")
CTX_VERDICT_CODES = ("concordant", "discordant", "single_system", "no_resolved_sign", "no_data")
RESOLVED = {"higher": 1, "lower": -1}                       # a direction distinguishable from noise by the source's own criterion
NO_SIGNAL = {"no_resolvable_sign", "lower_non_specific", "at_null_edge", "sparse"}
P5_COLUMNS = ("record_id", "hypothesis_cards", "intervention_and_type", "research_objective", "genotype_lesion_applicability_track", "depth_of_benefit_sought", "need_link", "PRIORITY_position_and_work_order_reason",
              "MODEL_position_P3_P2", "OBSERVED_wwox_specific_evidence", "premise_demonstrated", "premise_missing", "external_precedents_with_reading_depth", "potentially_opposed_effects",
              "next_decision_changing_experiment", "experiment_status")


def read_tsv(p: Path) -> list[dict]:
    with open(p, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def recompute_p2(dr: Path) -> dict:
    """Every funnel count of the usable-compound census, recomputed from the per-record flags (record_usability.tsv.gz), so that a number printed by the page can be traced to rows."""
    with gzip.open(dr / P2_DIR / "record_usability.tsv.gz", "rt", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    fam: dict[str, list[dict]] = {}
    for r in rows:
        fam.setdefault(r["family_id"], []).append(r)
    UNK = "UNKNOWN_NO_STRUCTURE_KEY"

    def rec(fn):
        return sum(1 for r in rows if fn(r))

    def fm(fn):
        return sum(1 for f in fam.values() if any(fn(r) for r in f))
    corr = lambda r: r["Mnet_usable"] == "1" and ("ChEMBL" in r["Mnet_source_groups"] or "GtoPdb" in r["Mnet_source_groups"])
    out = {"records": {}, "families": {}}
    for unit, n, f in (("records", len(rows), rec), ("families", len(fam), fm)):
        d = out[unit]
        d["L0_catalogued"] = n
        d["L1_with_any_target_row"] = f(lambda r: r["any_target_row"] == "1")
        d["L2_documented_action_row_passes_artefact_rules"] = f(lambda r: r["stated_action"] == "1")
        d["L3_Mnet_usable_signed_action_on_human_target_with_stable_id"] = f(lambda r: r["Mnet_usable"] == "1")
        d["L3b_Mnet_corroborated_by_ChEMBL_or_GtoPdb_support"] = f(corr)
        d["Msig_any_context_trt_cp_signature"] = f(lambda r: r["Msig_any_context"] == "1")
        d["Msig_neural_lineage_context_strict"] = f(lambda r: r["Msig_neural_strict"] == "1")
    out["records"]["Msig_UNKNOWN_NO_STRUCTURE_KEY"] = rec(lambda r: r["Msig_any_context"] == UNK)
    out["families"]["Msig_UNKNOWN_NO_STRUCTURE_KEY"] = sum(1 for f in fam.values() if all(r["Msig_any_context"] == UNK for r in f))
    for unit in ("records", "families"):
        out[unit]["Msig_testable_denominator_has_structure_key"] = out[unit]["L0_catalogued"] - out[unit]["Msig_UNKNOWN_NO_STRUCTURE_KEY"]
    # neural strict x M-net over the testable denominator
    r_both = rec(lambda r: r["Msig_any_context"] != UNK and r["Mnet_usable"] == "1" and r["Msig_neural_strict"] == "1")
    r_net = rec(lambda r: r["Msig_any_context"] != UNK and r["Mnet_usable"] == "1" and r["Msig_neural_strict"] != "1")
    r_sig = rec(lambda r: r["Msig_any_context"] != UNK and r["Mnet_usable"] != "1" and r["Msig_neural_strict"] == "1")
    out["records"]["overlap_neural_testable"] = {"both": r_both, "only_net_usable": r_net, "only_sig_neural": r_sig, "neither": out["records"]["Msig_testable_denominator_has_structure_key"] - r_both - r_net - r_sig}
    testable = [f for f in fam.values() if any(r["Msig_any_context"] != UNK for r in f)]
    f_net = lambda f: any(r["Mnet_usable"] == "1" for r in f)
    f_sig = lambda f: any(r["Msig_neural_strict"] == "1" for r in f)
    both = sum(1 for f in testable if f_net(f) and f_sig(f))
    only_net = sum(1 for f in testable if f_net(f) and not f_sig(f))
    only_sig = sum(1 for f in testable if not f_net(f) and f_sig(f))
    out["families"]["overlap_neural_testable"] = {"both": both, "only_net_usable": only_net, "only_sig_neural": only_sig, "neither": len(testable) - both - only_net - only_sig}
    return out


def validate_p2_counts(counts: dict, re_: dict, units: dict) -> list[str]:
    """Problems between counts.json, the recomputation from the per-record flags, and the catalogue's own units. Empty list = every printed count is traceable."""
    errs = []
    for unit in ("records", "families"):
        for k, v in re_[unit].items():
            if k == "overlap_neural_testable":
                ref = counts["funnel"][unit]["overlap_Mnet_vs_Msig_neural_strict_testable_only"]
                for kk, vv in v.items():
                    if ref.get(kk) != vv:
                        errs.append(f"{unit} overlap {kk}: counts.json {ref.get(kk)} but the rows give {vv}")
                if sum(ref[x] for x in ("both", "only_net_usable", "only_sig_neural", "neither")) != ref["denominator"]:
                    errs.append(f"{unit} overlap does not add up to its denominator")
            elif counts["funnel"][unit].get(k) != v:
                errs.append(f"{unit} {k}: counts.json {counts['funnel'][unit].get(k)} but the rows give {v}")
    if counts["catalogue"]["records"] != units["catalogue_records"] or counts["catalogue"]["families_all_record_definition"] != units["families"]:
        errs.append("catalogue size in counts.json differs from the coverage summary units")
    if counts["funnel"]["records"]["actually_evaluated"] != 0 or counts["funnel"]["families"]["actually_evaluated"] != 0:
        errs.append("the census must state actually_evaluated = 0")
    return errs


def dig(o, path: str):
    for part in path.split("."):
        o = o[int(part)] if isinstance(o, list) else o[part]
    return o


def validate_predictive(doc: dict, p3: dict, e1: dict, dr: Path | None = None) -> list[str]:
    errs = []
    if doc.get("schema") != PRED_SCHEMA:
        errs.append(f"schema must be {PRED_SCHEMA}")
    if doc.get("exploratory") is not True:
        errs.append("the predictive test must carry the exploratory label")
    for k in ("question", "question_it", "limits_it", "methods", "verdicts"):
        if not doc.get(k):
            errs.append(f"{k} is empty")
    srcs = {"p3": p3, "e1": e1}
    for v in doc.get("verdicts") or []:
        w = f"verdict {v.get('id')!r}"
        if v.get("verdict") not in VERDICT_CODES:
            errs.append(f"{w}: verdict must be one of {VERDICT_CODES}")
        if not v.get("reopen_it") or not v.get("comparison_it"):
            errs.append(f"{w}: comparison_it and reopen_it are required")
        for n in v.get("numbers") or []:
            try:
                val = dig(srcs[v.get("source", "p3")], n["path"])
                if n.get("minus"):
                    val = val - dig(srcs[v.get("source", "p3")], n["minus"])
            except (KeyError, IndexError, TypeError):
                errs.append(f"{w}: path {n.get('path')!r} is not in the data")
                continue
            if round(val, n["digits"]) != n["expect"]:
                errs.append(f"{w}: {n['id']} is {round(val, n['digits'])} in the data but the text expects {n['expect']}")
        for x in v.get("external_values") or []:   # a value that sits in a verifier's report and not in a data file: the report must still contain it
            if dr is not None and (dr.parent / x["check_file"]).exists() and x["check_text"] not in (dr.parent / x["check_file"]).read_text(encoding="utf-8"):   # a partial copy of the module (a test fixture) has no report to read
                errs.append(f"{w}: {x['id']}: {x['check_text']!r} is not in {x['check_file']}")
    if p3.get("nU") != 256 or doc.get("universe", {}).get("pilot_families") is None:
        errs.append("the evaluated universe must be the 256 families of the P3 comparison, stated as a pilot subset")
    return errs


def context_stats(rows: list[dict], cv: dict) -> dict:
    """Per quantity: counts of higher / lower / no resolvable sign / unknown cells, the models with a resolved sign, and the verdict check."""
    models = cv["models"]
    q_ids = list(dict.fromkeys(r["quantity_id"] for r in rows))
    out = {}
    for q in q_ids:
        cells = [r for r in rows if r["quantity_id"] == q]
        n = Counter()
        res: dict[str, set] = {}
        measured_models = set()
        for r in cells:
            d = r["direction"]
            if d == "UNKNOWN":
                n["unknown"] += 1
                continue
            measured_models.add(models[r["context_id"]])
            if d in RESOLVED:
                n["higher" if RESOLVED[d] > 0 else "lower"] += 1
                res.setdefault(models[r["context_id"]], set()).add(RESOLVED[d])
            else:
                n["other"] += 1
        signs = {s for v in res.values() for s in v}
        out[q] = {"quantity": cells[0]["quantity"], "cells": len(cells), "higher": n["higher"], "lower": n["lower"], "other": n["other"], "unknown": n["unknown"],
                  "models_measured": len(measured_models), "models_resolved": len(res), "signs": sorted(signs),
                  "models_same_sign": max((sum(1 for v in res.values() if s in v) for s in signs), default=0), "directions": {r["context_id"]: r["direction"] for r in cells}}
    return out


def derive_context_verdict(s: dict) -> str:
    """The reading of one quantity, by the rule printed on the page: discordant (resolved signs of both directions), concordant (one resolved sign in at least two models), single system (a resolved sign in one model only),
    no resolved sign (measured cells, all inside noise), no data (nothing measured). A sign is resolved only where the source's own criterion says so (higher or lower; a sign-only or non-specific direction is not)."""
    if s["models_measured"] == 0:
        return "no_data"
    if len(s["signs"]) >= 2:
        return "discordant"
    if len(s["signs"]) == 1:
        return "concordant" if s["models_same_sign"] >= 2 else "single_system"
    return "no_resolved_sign"


def validate_contexts(cv: dict, rows: list[dict], stats: dict) -> list[str]:
    errs = []
    if cv.get("schema") != CTX_SCHEMA:
        errs.append(f"schema must be {CTX_SCHEMA}")
    ctxs = list(dict.fromkeys(r["context_id"] for r in rows))
    qs = list(stats)
    pairs = Counter((r["quantity_id"], r["context_id"]) for r in rows)
    if any(v != 1 for v in pairs.values()) or len(pairs) != len(ctxs) * len(qs):
        errs.append("the matrix must hold every (quantity, context) pair exactly once")
    unk = sum(1 for r in rows if r["direction"] == "UNKNOWN")
    got = {"contexts": len(ctxs), "quantities": len(qs), "cells": len(rows), "unknown": unk, "measured": len(rows) - unk, "models": len(set(cv.get("models", {}).values()))}
    for k, v in (cv.get("expect") or {}).items():
        if got.get(k) != v:
            errs.append(f"{k}: the matrix gives {got.get(k)} but the text expects {v}")
    for c in ctxs:
        if c not in cv.get("models", {}):
            errs.append(f"context {c} has no model")
    for m in set(cv.get("models", {}).values()):
        if m not in cv.get("model_labels_it", {}):
            errs.append(f"model {m} has no display label")
    if set(cv.get("verdicts", {})) != set(qs):
        errs.append("a name and a note are required for every quantity and for no other")
    for q, v in (cv.get("verdicts") or {}).items():
        s = stats.get(q)
        if s is None:
            continue
        if v.get("expect") not in CTX_VERDICT_CODES:
            errs.append(f"{q}: expect must be one of {CTX_VERDICT_CODES}")
        elif derive_context_verdict(s) != v["expect"]:
            errs.append(f"{q}: the rule gives {derive_context_verdict(s)!r} but the note was written for {v['expect']!r}")
        if not v.get("quantity_it") or not v.get("note_it"):
            errs.append(f"{q}: quantity_it and note_it are required")
    return errs


def eng_clean(t: str) -> str:
    """English text printed on the Italian page carries no repository file name (the Italian placeholder the shareable policy would insert would sit inside an English sentence)."""
    return FILE_TOKEN_RE.sub("a repository record", str(t))


def classify_model(text: str) -> dict:
    """What the P5 model cell says, as codes: whether an axis result of the P3 comparison is quoted (it is about the methods on the pilot subset, never a position of the compound), why the compound has no model position,
    and whether the compound is in the usable census."""
    t = text.strip()
    reasons = []
    if "firewalled" in t:
        reasons.append("firewalled")
    if re.search(r"not a compound question|no compound target row|no signed target row", t):
        reasons.append("not_compound")
    if re.search(r"transcript module|receptor-physiology|not the glycolysis module|not a transcript question", t):
        reasons.append("outside_question")
    return {"axis": t.startswith("P3") and "NO ADDED VALUE" in t, "reasons": reasons, "usable": "usable by the network method" in t}


def validate_hypotheses(rows: list[dict], card_ids, need_ids, wo_needs) -> list[str]:
    errs = []
    if not rows or any(set(P5_COLUMNS) - set(r) for r in rows):
        return ["the pharmacological comparison lacks required columns"]
    for r in rows:
        w = r["record_id"]
        for c in [x.strip() for x in r["hypothesis_cards"].split(";") if x.strip()]:
            if c not in card_ids:
                errs.append(f"{w}: card {c!r} does not exist")
        for n in re.findall(r"NEED-[A-Z0-9][A-Z0-9-]*", r["need_link"]):
            if n not in need_ids:
                errs.append(f"{w}: need {n!r} does not exist")
        m = r["MODEL_position_P3_P2"].strip()
        if not (m.startswith("None") or (m.startswith("P3") and "NO ADDED VALUE" in m)):
            errs.append(f"{w}: the model position is neither 'None' nor a P3 'NO ADDED VALUE': the Italian label would be wrong")
        elif m.startswith("P3") and "No model position for this compound" not in m:
            errs.append(f"{w}: a P3 axis result without 'No model position for this compound' would read as a position of the compound")
        elif not classify_model(m)["reasons"]:
            errs.append(f"{w}: no reason (firewalled, not a compound question, outside the question) can be read from the model cell")
        for k in P5_COLUMNS:
            if not r[k].strip():
                errs.append(f"{w}: column {k} is empty (write UNKNOWN, never leave it blank)")
    return errs


def build_it7(dr: Path, funnel: dict, mx: dict, units: dict, cur: dict) -> dict:
    """The four IT7 sections, every number read from the measured sources and checked against them at build time. An inconsistency is a build error."""
    cands = {c["id"]: c for c in cur["cands"]}
    need_ids = [n["id"] for n in cur["needs"]]
    # ---- selection funnel (P2 census)
    counts = jload(dr / P2_DIR / "counts.json")
    errs = validate_p2_counts(counts, recompute_p2(dr), units)
    if errs:
        raise SystemExit("usable-compound census does not reproduce:\n  " + "\n  ".join(errs))
    f = counts["funnel"]
    R, F = f["records"], f["families"]
    p3 = jload(dr / P3_DIR / "results/results_summary.json")
    e1 = jload(dr / P3_DIR / "results/e1_p47t_summary.json")
    pilot = counts["pilot"]
    n_ready = sum(1 for c in cur["cands"] if c.get("next") and not c["abstention"])
    wo_entries = cur["work_order"]["entries"]

    def ind(i, rec=None, fam=None, den_rec=None, den_fam=None, unit="rf", **extra):
        d = {"id": i, "records": rec, "families": fam, "den_records": den_rec, "den_families": den_fam, "unit": unit}
        d.update(extra)
        return d
    n_rec, n_fam = R["L0_catalogued"], F["L0_catalogued"]
    t_rec, t_fam = R["Msig_testable_denominator_has_structure_key"], F["Msig_testable_denominator_has_structure_key"]
    unk_by_origin = counts["match_rule_sensitivity"]["records_without_structure_key_by_origin"]
    steps = [
        {"id": "catalogued", "indicators": [
            ind("catalogued", n_rec, n_fam),
            ind("source_only", None, units["source_only_families_unresolved_identity"], None, n_fam, unit="f")]},
        {"id": "usable", "indicators": [
            ind("l1", R["L1_with_any_target_row"], F["L1_with_any_target_row"], n_rec, n_fam),
            ind("l2", R["L2_documented_action_row_passes_artefact_rules"], F["L2_documented_action_row_passes_artefact_rules"], n_rec, n_fam),
            ind("mnet", R["L3_Mnet_usable_signed_action_on_human_target_with_stable_id"], F["L3_Mnet_usable_signed_action_on_human_target_with_stable_id"], n_rec, n_fam),
            ind("mnet_corr", R["L3b_Mnet_corroborated_by_ChEMBL_or_GtoPdb_support"], F["L3b_Mnet_corroborated_by_ChEMBL_or_GtoPdb_support"], R["L3_Mnet_usable_signed_action_on_human_target_with_stable_id"], F["L3_Mnet_usable_signed_action_on_human_target_with_stable_id"]),
            ind("mnet_dgidb_only", counts["Mnet_origin_records"]["dgidb_only"], None, R["L3_Mnet_usable_signed_action_on_human_target_with_stable_id"], None, unit="r"),
            ind("rows_excluded", counts["row_counts"]["rows_excluded_by_catalogue_artefact_rules"], None, counts["row_counts"]["rows_total"], None, unit="rows"),
            ind("msig_testable", t_rec, t_fam, n_rec, n_fam),
            ind("msig_unknown", R["Msig_UNKNOWN_NO_STRUCTURE_KEY"], F["Msig_UNKNOWN_NO_STRUCTURE_KEY"], n_rec, n_fam,
                breakdown=[{"id": k, "records": unk_by_origin[k]} for k in ("dgidb_only", "chembl_selected", "openfda_unii_only", "matrix_only")]),
            ind("msig_any", R["Msig_any_context_trt_cp_signature"], F["Msig_any_context_trt_cp_signature"], n_rec, n_fam, testable_rec=t_rec, testable_fam=t_fam),
            ind("msig_neural", R["Msig_neural_lineage_context_strict"], F["Msig_neural_lineage_context_strict"], n_rec, n_fam, testable_rec=t_rec, testable_fam=t_fam)]},
        {"id": "evaluated", "indicators": [
            ind("eval_methods", 0, 0, n_rec, n_fam),
            ind("eval_p3", None, p3["nU"], None, pilot["union_families"], unit="f", den2_fam=n_fam),
            ind("eval_wwox_readout", funnel["evaluated_records"], None, n_rec, None, unit="r")]},
        {"id": "pertinent", "indicators": [
            ind("need_link", funnel["records_with_link"], funnel["families_with_link"], n_rec, n_fam),
            ind("need_action", funnel["records_with_action"], funnel["families_with_action"], n_rec, n_fam),
            ind("card_linked", None, pilot["card_linked_families"], None, n_fam, unit="f"),
            ind("cards", len(cur["cands"]), None, None, None, unit="cards")]},
        {"id": "ready", "indicators": [
            ind("cards_next", n_ready, None, len(cur["cands"]), None, unit="cards"),
            ind("needs_plan", len(wo_entries), None, len(need_ids), None, unit="needs")]}]
    selection = {
        "census_generated": counts["catalogue"]["generated_utc"], "steps": steps,
        "overlap": {"records": {k: R["overlap_Mnet_vs_Msig_neural_strict_testable_only"][k] for k in ("both", "only_net_usable", "only_sig_neural", "neither", "denominator")},
                    "families": {k: F["overlap_Mnet_vs_Msig_neural_strict_testable_only"][k] for k in ("both", "only_net_usable", "only_sig_neural", "neither", "denominator")}},
        "kinds": {"L1_documented": mx["L1_documented"], "L2": {k: mx["L2_states"].get(k, 0) for k in ("coherent", "opposed", "direction_unresolved")}, "L3": mx["L3_observed"], "L3_wwox_system": mx["L3_states"].get("observed_wwox_system", 0),
                  "L4": mx["L4_observed"], "L4_experimental": mx["L4_states"].get("observed_experimental", 0), "cells": mx["cells_nonempty"]},
        "pilot": {"union_families": pilot["union_families"], "both_methods_families": pilot["both_methods_families"], "card_linked_families": pilot["card_linked_families"], "p3_universe": p3["nU"], "p3_signatures": p3["n_signatures"]},
    }
    # ---- hypotheses (P5 comparison)
    rows5 = read_tsv(dr / P5_DIR / "comparison.tsv")
    errs = validate_hypotheses(rows5, set(cands), set(need_ids), {e["need"] for e in wo_entries})
    if errs:
        raise SystemExit("pharmacological comparison is inconsistent with the cards and needs:\n  " + "\n  ".join(errs))
    wo_by = {e["need"]: e for e in wo_entries}
    hyp = []
    for r in rows5:
        cids = [x.strip() for x in r["hypothesis_cards"].split(";") if x.strip()]
        nids = list(dict.fromkeys(re.findall(r"NEED-[A-Z0-9][A-Z0-9-]*", r["need_link"])))
        m = r["MODEL_position_P3_P2"].strip()
        hyp.append({"id": r["record_id"], "cards": cids, "needs": nids, "title": " · ".join(cands[c]["short"] for c in cids),
                    "positions": {c: [{"need": n_, "group": cands[c]["links"][n_]["group"]} for n_ in nids if n_ in cands[c]["links"]] for c in cids},
                    "work_order": [{"need": n, "kind": wo_by[n]["kind"]} for n in nids if n in wo_by],
                    "model": "none", **{("model_" + k): v for k, v in classify_model(m).items()},
                    "objective": clip_sentence(r["research_objective"], 160), "track": clip_sentence(r["genotype_lesion_applicability_track"], 260), "depth": clip_sentence(r["depth_of_benefit_sought"], 260),
                    "observed": clip_sentence(eng_clean(r["OBSERVED_wwox_specific_evidence"]), 520), "demonstrated": clip_sentence(eng_clean(r["premise_demonstrated"]), 360), "missing": clip_sentence(eng_clean(r["premise_missing"]), 360),
                    "external": clip_sentence(eng_clean(r["external_precedents_with_reading_depth"]), 520), "opposed": clip_sentence(eng_clean(r["potentially_opposed_effects"]), 420),
                    "next": clip_sentence(eng_clean(r["next_decision_changing_experiment"]), 420), "status": clip_sentence(r["experiment_status"], 160)})
    # ---- predictive test (P3)
    pred = jload(dr / PRED_NAME)
    errs = validate_predictive(pred, p3, e1, dr)
    if errs:
        raise SystemExit(f"{PRED_NAME} is invalid:\n  " + "\n  ".join(errs))
    verdicts = []
    for v in pred["verdicts"]:
        src = e1 if v.get("source") == "e1" else p3
        nums = []
        for n in v["numbers"]:
            val = dig(src, n["path"]) - (dig(src, n["minus"]) if n.get("minus") else 0)
            nums.append({"id": n["id"], "value": round(val, n["digits"]), "digits": n["digits"]})
        for x in v.get("external_values") or []:
            nums.append({"id": x["id"], "value": x["value"], "digits": x["digits"]})
        verdicts.append({"id": v["id"], "comparison_it": v["comparison_it"], "verdict": v["verdict"], "numbers": nums, "reopen_it": v["reopen_it"]})
    predictive = {"exploratory": True, "question": pred["question"], "question_it": pred["question_it"], "methods": pred["methods"], "preregistration": pred["preregistration"], "threshold": pred["threshold"],
                  "minimum_detectable_effect": pred["minimum_detectable_effect"], "universe": {"families": p3["nU"], "signatures": p3["n_signatures"], "pilot_families": pred["universe"]["pilot_families"], "catalogue_families": n_fam},
                  "verdicts": verdicts, "limits_it": pred["limits_it"]}
    # ---- context concordance (P4)
    cv = jload(dr / CTX_NAME)
    mrows = read_tsv(dr / P4_DIR / "context_matrix.tsv")
    st = context_stats(mrows, cv)
    errs = validate_contexts(cv, mrows, st)
    if errs:
        raise SystemExit(f"{CTX_NAME} or the context matrix is invalid:\n  " + "\n  ".join(errs))
    unk = sum(1 for r in mrows if r["direction"] == "UNKNOWN")
    ctx_ids = list(dict.fromkeys(r["context_id"] for r in mrows))
    contexts = {"cells": len(mrows), "unknown": unk, "measured": len(mrows) - unk, "contexts": len(ctx_ids), "quantities": len(st), "models": len(set(cv["models"].values())),
                "model_labels_it": cv["model_labels_it"], "models_of": cv["models"], "context_ids": ctx_ids,
                "rows": [{"id": q, "quantity": s["quantity"], "quantity_it": cv["verdicts"][q]["quantity_it"], "verdict": derive_context_verdict(s), "higher": s["higher"], "lower": s["lower"], "other": s["other"],
                          "unknown": s["unknown"], "models_resolved": s["models_resolved"], "models_measured": s["models_measured"], "directions": [s["directions"][c] for c in ctx_ids], "note_it": cv["verdicts"][q]["note_it"]} for q, s in st.items()],
                "verdict_counts": dict(Counter(derive_context_verdict(s) for s in st.values()))}
    selection["it18_funnel"] = load_funnel18(dr)   # IT20 P6: the reproducible five-stage funnel (counts only, own census file)
    return {"selection": selection, "hypotheses": hyp, "predictive": predictive, "contexts": contexts}


def research_update_date(dr: Path, *dates) -> str | None:
    """Date of the newest research content, kept apart from the needs-register date and from the catalogue build date: the latest of the dates given (needs register, work order, graph)
    and of the newest `analysis_at` in the receipt ledger, that is, of the newest evidence actually read. IT39: it no longer takes the newest date found in a folder NAME beside the module,
    so creating or renaming a folder (a stage table, a brief) cannot move the published date; the same rule as the ranking's `as_of`."""
    found = [d for d in dates if d]
    ledger = Path(dr).resolve().parents[1] / "registries" / "fulltext_read_receipts.jsonl"
    if ledger.exists():
        rx = re.compile(r'"analysis_at":\s*"(20\d\d-\d\d-\d\d)')
        with open(ledger, encoding="utf-8") as fh:
            for line in fh:
                m = rx.search(line)
                if m:
                    found.append(m.group(1))
    return max(found) if found else None


def build_curated(dr: Path, ctx: dict) -> dict:
    """Curated, physician-readable layer: threads, goals, candidates, groups. Everything is read from needs, cards, coverage and catalogue files."""
    needs_doc, summary, matrix, prios, stats, allow = ctx["needs_doc"], ctx["summary"], ctx["matrix"], ctx["prios"], ctx["stats"], ctx["allow"]
    assoc_by_family = ctx["assoc_by_family"]
    shareable = ctx["source"] == "shareable"
    needs = needs_doc["needs"]
    per_need = summary["needs"]["per_need"]

    # ---- cards
    cards = ctx["cards"]
    links = jload(dr / "catalog/card_links.json").get("cards", {}) if (dr / "catalog/card_links.json").exists() else {}
    titles = load_titles(dr)   # PMID -> {"title","journal","year"}; offline, from the tracked cache plus the join cache
    pert = []
    pp = dr / "coverage/assertion_pertinence.tsv"
    if pp.exists():
        with open(pp, encoding="utf-8") as fh:
            pert = list(csv.DictReader(fh, delimiter="\t"))
    pert_by_id = {(r["card_id"], r["assertion_id"]): r for r in pert}

    # ---- needs
    def cid_of(x):   # needs list some cards as "EB-KD-01 (cards_early)"
        return str(x).split(" ")[0]
    need_cards: dict[str, list[str]] = {n["id"]: list(dict.fromkeys(cid_of(x) for x in (n.get("sources") or {}).get("cards") or [] if cid_of(x) in cards)) for n in needs}
    rows_by_id = {r["row_id"]: r for r in matrix["rows"]}
    for c in matrix["cells"]:
        for cd in rows_by_id[c["row_id"]].get("cards") or []:
            cid = cd["card_id"] if isinstance(cd, dict) else cd
            if cid in cards and cid not in need_cards[c["need"]]:
                need_cards[c["need"]].append(cid)
    card_needs: dict[str, list[str]] = {}
    for nid, cl in need_cards.items():
        for cid in cl:
            card_needs.setdefault(cid, []).append(nid)

    cneeds = []
    for n in needs:
        pn = per_need[n["id"]]
        obs = []
        for o in n.get("observed") or []:
            osc = o.get("evidence_scope")
            if osc == "WWOX_EXPERIMENT_IN_DEE_SYSTEM" and "clinical" in str(o.get("model_type")):
                osc = "WWOX_CLINICAL_CASE"   # the needs vocabulary files an uncontrolled case under the experiment scope; the view keeps it apart
            obs.append({"id": o.get("id"), "scope": osc, "short": clip(o.get("statement"), 260), "full": o.get("statement"), "model": o.get("model_type"), "species": o.get("species"),
                        "readout": o.get("readout"), "level": o.get("readout_level"), "limits": clip(o.get("limits"), 220), "pmid": o.get("pmid"), "cite": cite_of(titles, o.get("pmid"))})
        idr = n.get("intervention_direction") or {}
        tg = [t.get("symbol") for t in n.get("targets") or [] if t.get("target_kind") == "intervention_target"]
        cneeds.append({
            "id": n["id"], "label": n.get("label"), "short": short_need(n.get("label")), "thread": n.get("family"),
            "track": (n.get("track") or {}).get("value"), "goal": (n.get("goal") or {}).get("value"), "scopes": n.get("evidence_scope") or [],
            "obs": obs, "n_wwox_obs": sum(1 for o in obs if o["scope"] in ("WWOX_EXPERIMENT_IN_DEE_SYSTEM", "WWOX_CLINICAL_CASE")), "n_case_obs": sum(1 for o in obs if o["scope"] == "WWOX_CLINICAL_CASE"),
            "counter": n.get("counter_evidence") or [], "inferred": n.get("inferred") or [],
            "dir": idr.get("direction"), "dir_on": idr.get("on"), "dir_why": idr.get("rationale"), "dir_cert": idr.get("certainty"), "dir_dna": idr.get("do_not_assume"),
            "targets": tg[:8], "cards": need_cards[n["id"]], "fam_link": pn.get("families_with_documented_link"),
            "uncertain": idr.get("direction") == "uncertain", "no_l4": not pn.get("cells_L4_observed"),
        })
    nmap = {n["id"]: n for n in cneeds}

    # ---- candidates
    prio_by_row: dict[str, list[dict]] = {}
    for p in prios["priorities"]:
        prio_by_row.setdefault(p["row_id"], []).append(p)
    card_rows: dict[str, list[dict]] = {}
    for r in matrix["rows"]:
        for cd in r.get("cards") or []:
            cid = cd["card_id"] if isinstance(cd, dict) else cd
            card_rows.setdefault(cid, []).append(r)
    scope_codes = [s[0] for s in SCOPES]
    pre_count = Counter(v[0]["input"]["candidate"]["name"].split(" (")[0].strip().split(": ")[0] for v in cards.values())
    cands = []
    for cid in sorted(cards):
        card, folder = cards[cid]
        inp = card["input"]
        f = pf(card)
        md = inp.get("mission_dimensions") or {}
        route = md.get("route") or inp.get("route")
        goal = ROUTE_TO_GOAL.get(route)
        lneeds = card_needs.get(cid, [])
        tracks = sorted({nmap[x]["track"] for x in lneeds if nmap[x]["track"]})
        track = md.get("track") or (tracks[0] if len(tracks) == 1 else None)
        absn = card.get("abstention") or inp.get("abstention_card")
        absd = inp.get("abstention_card") if isinstance(inp.get("abstention_card"), dict) else (absn if isinstance(absn, dict) else {})
        efa_raw = f.get("evidence_for_and_against") or f.get("evidence_pro_contra") or {}
        efa = efa_raw if isinstance(efa_raw, dict) else {}
        against_note = efa_raw if isinstance(efa_raw, str) else None
        against = list(dict.fromkeys(list(inp.get("evidence_against") or []) + list(efa.get("against") or [])))
        for_ = list(efa.get("for") or [])
        nxt = f.get("next_measurement") or f.get("next_measure") or ""
        nk = list(inp.get("not_known") or [])
        # assertions: intervention side with scope; counts also from the pertinence table
        asserts = []
        for a in inp.get("drug_assertions") or []:
            pr = pert_by_id.get((cid, a.get("id")))
            sc = a.get("evidence_scope")
            sc = "UNVERIFIED_HYPOTHESIS" if sc == "UNQUALIFIED" else sc
            if sc not in scope_codes:
                sc = KIND_TO_SCOPE.get(pr["evidence_kind"]) if pr else None
            ctxd = a.get("context") or {}
            txt = f'{a.get("endpoint") or a.get("target_id")}: {str(a.get("direction") or "").lower()}'
            ids = sorted(set(PMID_RE.findall(f'{a.get("locator", "")} {a.get("source", "")}')))
            asserts.append({"id": a.get("id"), "scope": sc or "UNCLASSIFIED", "text": clip(txt, 200), "note": clip(a.get("measured_result_note") or a.get("note") or (pr or {}).get("basis"), 280),
                            "note_full": a.get("measured_result_note") or a.get("note") or (pr or {}).get("basis"), "species": ctxd.get("species"), "system": clip(ctxd.get("disease_id") or "", 120), "genotype": clip(ctxd.get("genotype") or "", 140),
                            "depth": a.get("reading_depth"), "target": clip(a.get("target_id") or "", 140), "sign": (pr or {}).get("sign"), "kind": (pr or {}).get("evidence_kind"), "pmids": ids})
        # per-link statistics from the module's pertinence table
        lk = {}
        depth_of = {x["id"]: x["depth"] for x in asserts}
        def _ok_acc(a):   # shareable: only categories stated from a class-A scope (IT5 P13)
            return (not shareable) or access_category_allowed(a, allow)[0]
        acc_c = sorted({a for r in card_rows.get(cid, []) for a in (r.get("access_categories") or []) if a != "unknown/unverified" and _ok_acc(a)})
        for nid in lneeds:
            rs = [r for r in pert if r["card_id"] == cid and r["need_id"] == nid]
            n_w = sum(1 for r in rs if r["evidence_kind"] == "readout_in_wwox_system" and r["counts_L3"] == "yes")
            n_c = sum(1 for r in rs if r["evidence_kind"] == "case_report_wwox_clinical")
            n_o = sum(1 for r in rs if r["evidence_kind"] == "readout_other_disease")
            n_null = sum(1 for r in rs if r["sign"] == "null")
            n_harm = sum(1 for r in rs if r["sign"] == "harm")
            has_next = bool(nxt)
            fx = classify_rows(rs, depth_of)
            pos, crit = assign_need_position(fx, bool(absn), has_next, bool(nmap[nid]["n_wwox_obs"]))
            by_id = {r["assertion_id"]: r for r in rs}
            carrier = [f'{i}: {clip(by_id[i].get("basis"), 110)} [{clip(by_id[i].get("flags"), 110)}]' for i in fx["firm"]]
            tags = []
            if fx["tool"]:
                tags.append("tool compound, not a candidate drug")
            if (pos.startswith("F") or pos == "P3") and fx["o_counter"]:
                tags.append(f'counter-evidence outside WWOX in rows ({fx["o_counter"]})')
            dfx = display_facts(rs, depth_of)
            fam_set = {"F1": "F_w", "F2": "F_w", "C1": "C_w", "C2": "C_w", "F3": "F_o", "C3": "C_o"}.get(pos)
            if fam_set:   # a criterion, not a tag: how the rows behind the position were read (decides nothing)
                crit = crit + [("the signed rows behind this position were read beyond abstract, query or unknown depth (found: " + str(dfx["n_set"][fam_set]) + " row(s))", not dfx["shallow"][fam_set])]
            if dfx["downstream"]:
                tags.append("the signed WWOX row(s) " + ", ".join(dfx["downstream"]) + " measure an endpoint downstream of the need, not the need's own readout")
            for sib, n in sorted(sibling_counters(cid, nid, pert, links).items()):
                tags.append(f"same compound, other card {sib}: {n} null or harm row(s) on this need")
            if pos == "F1" and fx["qualifiers"]:
                tags.append("beside a 'not normalised vs wild type' arm (" + ", ".join(fx["qualifiers"]) + ")")
            if fx["n_not_recovery"]:
                tags.append(f'{fx["n_not_recovery"]} wild-type-only comparison row(s) counted neither way')
            wdepths = sorted({depth_of.get(r["assertion_id"]) or "not recorded" for r in rs if r["evidence_kind"] in WWOX_KINDS})
            wcomp = sorted({(r.get("comparator") or "none stated") for r in rs if r["evidence_kind"] in WWOX_KINDS})
            reasons = [
                ("Result in WWOX systems", f'{fx["result"]}: {fx["n_fav"]} favourable, {fx["n_null"]} null, {fx["n_unf"]} unfavourable, {fx["n_mix"]} mixed, {fx["n_incomplete"]} not normalised, {fx["n_unresolved"]} unresolved or unquantified signed WWOX-system row(s); {nmap[nid]["n_wwox_obs"]} WWOX-system observation(s) on the need'),
                ("Depth and quality", ("WWOX-side reading depths: " + ", ".join(wdepths) + "; comparators: " + ", ".join(wcomp) + f'; {len(fx["firm"])} favourable row(s) are controlled, deep enough and unflagged' if fx["n_wwox_rows"] else "no WWOX-side row to grade") + ("; carried by " + " | ".join(carrier) if carrier else "") + ("; row flags: " + clip("; ".join(sorted({f for r in rs if r["evidence_kind"] in WWOX_KINDS for f in str(r.get("flags") or "").split(";") if f})), 240) if fx["n_wwox_rows"] else "") + "; sources are not pooled and shared sources are not independent"),
                ("Outside WWOX", f'{fx["n_other_rows"]} other-disease, safety or label row(s): {fx["o_fav"]} favourable, {fx["o_counter"]} harm or null; {fx["n_target_engagement"]} target-engagement assay row(s); need direction: {nmap[nid]["dir"]} on {nmap[nid]["dir_on"]} ({clip(nmap[nid]["dir_cert"], 90)})'),
                ("Counter-evidence", ("pro and contra written as prose in the card (not itemised); " if against_note and not against else "") + f'{len(against)} itemised card item(s); {len(nmap[nid]["counter"])} need item(s); {n_null} null and {n_harm} harm signal(s) in the pertinent assertions'),
                ("Decisive premise", clip(absd.get("missing_datum") if absn and absd.get("missing_datum") else (nk[0] if nk else "none recorded"), 200)),
                ("Next step", ("named in the card; the rule does not judge what the step would reveal, read it in the profile" if has_next else "none named")),
                ("Feasibility actually known", ("US access evidence: " + ", ".join(acc_c) if acc_c else "not known (no access evidence obtained); shown, not assumed, and not used to place the card")),
                ("Criteria", "met: " + ("; ".join(t for t, m in crit if m) or "none") + ". Not met: " + ("; ".join(t for t, m in crit if not m) or "none")),
            ]
            lk[nid] = {"group": pos, "kind": POS_BY_ID[pos]["kind"], "result": fx["result"], "depth_class": ("controlled" if fx["firm"] else ("limited" if fx["n_wwox_rows"] else "none")),
                       "tags": tags, "carrier": carrier, "counter_in_rows": bool(fx["o_counter"] or fx["n_null"] or fx["n_unf"] or fx["n_mix"]),
                       "criteria": [{"text": t, "met": m} for t, m in crit], "n_w": n_w, "n_c": n_c, "n_o": n_o, "n_null": n_null, "n_harm": n_harm, "reasons": reasons}
        # catalogue side
        rws = card_rows.get(cid, [])
        chembl = sorted({x["chembl_id"] for x in (links.get(cid) or {}).get("links", []) if x.get("chembl_id")})
        acc = sorted({a for r in rws for a in (r.get("access_categories") or []) if (not shareable) or access_category_allowed(a, allow)[0]})
        # actions on targets from associations (compare view)
        actions = {}
        for r in rws:
            for a in assoc_by_family.get(r["row_id"], []):
                if a.get("target_kind") != "intervention_target":
                    continue
                if shareable and not tag_allowed(assoc_tag(a), allow):
                    continue
                # IT19 P6: the full edition also carries the level of the target the source row is about and the class of an abstention;
                # the shareable edition keeps its class-A row fields only (audit path rule for cands[].actions[])
                lvl = (a.get("target_level") or "") + (f' {a.get("components_in_module_targets")}/{a["record_components"]}' if a.get("record_components") else "")
                key = (a["need"], a.get("target") or a.get("gene"), a.get("action_on_target"), a.get("consistency")) + (() if shareable else (lvl, a.get("abstention_class") or ""))
                actions[key] = actions.get(key, 0) + 1
        act = [{"need": k[0], "target": k[1], "action": k[2], "cons": k[3], "n": v} | ({} if shareable else {"lvl": k[4], "abst": k[5]})
               for k, v in sorted(actions.items(), key=lambda kv: tuple(str(x) for x in kv[0]))][:40]
        blob = json.dumps(card, ensure_ascii=False)
        pm = {}
        for m in PMID_RE.findall(blob):
            pm.setdefault(m, "mentioned in the card")
        for nid in lneeds:
            for o in nmap[nid]["obs"]:
                if o["pmid"]:
                    pm[str(o["pmid"])] = "observation source in the need record"
        for a in asserts:
            for m in a["pmids"]:
                pm[m] = "source of an intervention assertion"
        dois = sorted(set(x.rstrip(".") for x in DOI_RE.findall(blob)))
        scope_counts = {"int": dict(Counter(a["scope"] for a in asserts)), "need": dict(Counter(o["scope"] for nid in lneeds for o in nmap[nid]["obs"]))}
        name = inp["candidate"]["name"].split(" (")[0].strip()
        pre = name.split(": ")[0]
        name = pre if pre_count[pre] == 1 else name
        cands.append({
            "id": cid, "name": inp["candidate"]["name"], "short": clip(name, 80), "folder": folder, "goal": goal, "track": track, "tracks": tracks, "status": card_status(card)[0], "status_raw": clip(card_status(card)[1], 200),
            "abstention": bool(absn), "needs": lneeds, "links": lk, "positions": overview_positions(lk), "assessment": card.get("assessment"), "summary": card.get("directional_summary"),
            "why": clip(f.get("indication_and_transfer") or f.get("identity"), 420), "why_full": f.get("indication_and_transfer") or f.get("identity"),
            "identity": clip(f.get("identity"), 360), "mechanism": clip(f.get("mechanism"), 360), "novelty": clip(f.get("novelty_for_woree"), 360),
            "expected": clip(f.get("expected_contribution"), 200), "access_text": clip(f.get("time_to_access"), 240), **pharm_view(f.get("pharmacology"), shareable),
            "against": against, "against_note": against_note, "for": for_, "transfer_limits": efa.get("transfer_limits"), "not_known": nk,
            "missing": absd.get("missing_datum") if absd.get("missing_datum") else (nk[0] if nk else None), "reopen": clip(absd.get("search_record"), 260) if absd.get("search_record") else None,
            "next": clip(nxt, 360), "next_full": nxt, "limits": limits_for_page(card), "asserts": asserts, "n_disease_assertions": len(inp.get("disease_assertions") or ([inp["disease_assertion"]] if inp.get("disease_assertion") else [])),
            "access": acc, "country": ("US evidence found" if acc and acc != ["unknown/unverified"] else "no country evidence obtained"), "chembl": chembl, "actions": act,
            "pmids": [{"id": k, "role": v, "title": (titles.get(k) or {}).get("title"), "journal": (titles.get(k) or {}).get("journal"), "year": (titles.get(k) or {}).get("year")} for k, v in sorted(pm.items())], "dois": dois, "scope_counts": scope_counts,
            "card_path": (f"../{folder}/{cid}.card.json" if not shareable else UI_IT["card_file_note"].format(id=cid)), "n_prio": sum(len(prio_by_row.get(r["row_id"], [])) for r in rws),
            "disp": dict(sorted(Counter(p["disposition"] for r in rws for p in prio_by_row.get(r["row_id"], [])).items())),
        })
    dup = Counter(c["short"] for c in cands)
    for c in cands:   # two cards can share a display name (for example two PDK-inhibition cards): the id tells them apart
        if dup[c["short"]] > 1:
            c["short"] = f'{c["short"]} [{c["id"].split("_")[0]}]'
    for c in cands:   # IT6 P13: the one-page synthesis (8 fields) is assembled here, from the card and its needs only
        c["brief"] = make_brief(c, nmap)
    wtexts = {cid: json.dumps(v[0], ensure_ascii=False) for cid, v in cards.items()}
    wtexts.update({n["id"]: json.dumps(n, ensure_ascii=False) for n in needs})
    eg, wo = load_curated_docs(dr, cands, cneeds, titles, wtexts)
    for c in cands:   # window state (prevented / recovered after onset / reversible suppression / not measured), shown as chips next to the brief
        c["brief"]["window"] = wo["card_windows"].get(c["id"])
    # ---- threads
    threads = []
    for fam in dict.fromkeys(n["thread"] for n in cneeds):
        ids = [n["id"] for n in cneeds if n["thread"] == fam]
        cs = sorted({c["id"] for c in cands if set(c["needs"]) & set(ids)})
        threads.append({"id": fam, "name": fam, "text": THREAD_TEXT.get(fam, ""), "needs": ids, "cards": cs,
                        "goals": dict(Counter(nmap[i]["goal"] for i in ids)), "wwox_obs": sum(nmap[i]["n_wwox_obs"] for i in ids)})
    # ---- gaps (all computed)
    n_total = len(cneeds)
    gaps = [
        {"kind": "need", "n": sum(1 for n in cneeds if n["no_l4"]), "of": n_total, "text": "needs for which no intervention has an observed recovery in a WWOX system (L4)"},
        {"kind": "need", "n": sum(1 for n in cneeds if n["n_wwox_obs"] == 0), "of": n_total, "text": "needs with no WWOX-system observation recorded in the needs file"},
        {"kind": "need", "n": sum(1 for n in cneeds if n["uncertain"]), "of": n_total, "text": "needs whose direction is uncertain, so the sign of a favourable intervention is not known"},
    ]
    research_update = research_update_date(dr, needs_doc.get("built_on"), wo["research_update"], eg.get("date"))
    meta = {"data_date": research_update, "research_update": research_update, "needs_built_on": needs_doc.get("built_on"), "catalogue_generated": stats.get("generated_utc"), "dgidb_export": "2024-06-10", "source": ctx["source"],
            "n_cards": len(cands), "n_needs": n_total, "n_cards_by_goal": dict(Counter(c["goal"] for c in cands)), "n_abstentions": sum(1 for c in cands if c["abstention"])}
    return {"meta": meta, "scopes": [{"code": c, "label": l, "glyph": g} for c, l, g in SCOPES], "goals": GOALS, "tracks": TRACKS, "threads": threads, "needs": cneeds, "cands": cands,
            "groups": GROUPS, "group_note": GROUP_NOTE, "gaps": gaps, "evidence_graph": eg, "work_order": wo}


def build_footer(source: str, allow: dict, emitted: Counter, srcs: list[dict]) -> dict:
    """Attribution and licence footer: what is embedded as content, and what contributed identifiers or counts only."""
    embedded, counts_only = [], []
    own = allow.get("own_text") or {}
    embedded.append({"label": "Cards, needs, priorities and dispositions (this repository)", "licence": own.get("licence"), "attribution": own.get("attribution"), "url": None, "rows": None})
    by_id = {x["id"]: x for x in srcs}
    if source == "full":
        for x in srcs:
            embedded.append({"label": x["name"], "licence": x.get("licence") or "licence not recorded", "attribution": f'{x["name"]}, version {x.get("version") or "not recorded"}, retrieved {x.get("retrieved_utc") or "not recorded"}',
                             "url": x.get("terms"), "rows": None})
        return {"source": source, "embedded": embedded, "counts_only": [], "note": "Full view for local use. It embeds third-party rows (ChEMBL, DGIdb, openFDA, MATRIX) under their own terms; DGIdb-derived rows are not cleared for public release and ChEMBL content is CC BY-SA 3.0. Use the shareable build to circulate."}
    for tag, n in sorted(emitted.items()):
        if tag.startswith("DGIdb:"):
            a = (allow.get("dgidb_claim_sources") or {}).get(tag[6:], {})
            embedded.append({"label": a.get("label", tag), "licence": a.get("licence"), "attribution": a.get("attribution"), "url": a.get("url"), "rows": n})
        elif tag.startswith("name:"):
            a = (allow.get("name_sources") or {}).get(tag[5:], {})
            embedded.append({"label": a.get("label", tag), "licence": a.get("licence"), "attribution": a.get("attribution"), "url": a.get("url"), "rows": n})
        elif tag.startswith("access:"):
            lab = tag[7:]
            for a in (allow.get("name_sources") or {}).values():
                if a.get("label") == lab:
                    embedded.append({"label": f"{a['label']} (access categories)", "licence": a.get("licence"), "attribution": a.get("attribution"), "url": a.get("url"), "rows": n})
                    break
    seen = set()
    for e in list(embedded):
        seen.add(e["label"].replace(" (access categories)", ""))
    for k, v in (allow.get("counts_and_identifiers_only") or {}).items():
        x = by_id.get(k.lower().replace(" ", "_").replace("nih_", ""))
        ver = (x or {}).get("version")
        if isinstance(ver, str):   # IT8: "Last-Modified src1src14.txt.gz=Sat, ..." names download files; drop the extension so the file-name scrub does not print a redaction phrase inside the English notice
            ver = re.sub(r"([\w-]+)\.(?:txt\.gz|tsv\.gz|json|tsv|gz)=", r"\1=", ver)
        counts_only.append({"label": k, "terms": v, "version": ver, "retrieved": (x or {}).get("retrieved_utc")})
    identifiers = [{"label": k, "licence": v.get("licence"), "attribution": v.get("attribution"), "url": v.get("url")} for k, v in (allow.get("identifier_sources") or {}).items()]
    class_b = [{"label": k, "licence": v.get("licence"), "credit": v.get("credit"), "path": v.get("path"), "records_of": v.get("records_of")} for k, v in (allow.get("class_b_files") or {}).items()]
    return {"source": source, "embedded": embedded, "counts_only": counts_only, "identifiers": identifiers, "class_b": class_b,
            "note": "Shareable build: a third-party row is embedded only when its provenance is on the allowlist (the repository's allowlist of sources). Everything else appears as an identifier or a count. No attribution has been removed."}


def build_payload(dr: Path = DEFAULT_DR, source: str = "full", with_ranking: bool = True) -> dict:
    cov = dr / "coverage"
    summary = jload(cov / "coverage_summary.json")
    matrix = jload(cov / "coverage_matrix.json")
    prios = jload(cov / "priorities.json")
    stats = jload(dr / "catalog/catalog_stats.json")
    manifest = jload(dr / "catalog/cache_manifest.json")
    needs_doc = jload(dr / "needs/needs.json")
    shareable = source == "shareable"
    if source not in SOURCES:
        raise SystemExit(f"unknown source {source!r}: use one of {SOURCES}")
    allow = load_allowlist(dr)
    assocs = read_associations(dr)
    assoc_by_family: dict[str, list[dict]] = {}
    assoc_by_pair: dict[tuple, list[dict]] = {}
    for a in assocs:
        assoc_by_family.setdefault(a.get("family"), []).append(a)
        assoc_by_pair.setdefault((a.get("family"), a["need"]), []).append(a)
    cards_all = load_cards(dr)
    card_name = {cid: v[0]["input"]["candidate"]["name"].split(" (")[0].strip() for cid, v in cards_all.items()}
    emitted: Counter = Counter()   # provenance tag -> rows embedded (drives the attribution footer)
    reps = {r["row_id"]: r.get("representative") for r in matrix["rows"]}
    cat_info = catalog_names(dr, {v for v in reps.values() if v}) if shareable else {}

    def row_label(r):
        """(name, allowed): in shareable mode a name is embedded only if our card names it or its name source is on the allowlist."""
        if not shareable:
            return r.get("name"), True
        if r.get("cards"):
            cid = r["cards"][0]["card_id"] if isinstance(r["cards"][0], dict) else r["cards"][0]
            if cid in card_name:
                return card_name[cid], True
        ns = (cat_info.get(reps.get(r["row_id"])) or {}).get("name_source")
        if ns in (allow.get("name_sources") or {}):
            emitted["name:" + ns] += 1
            return r.get("name"), True
        return str(r["row_id"]).split(":", 1)[-1].replace("CAT:", ""), False

    def cpath(cid):
        """Link to a card file. The shareable build has no repository-relative path: a card is reached through its profile in the same page."""
        p = card_path(dr, cid)
        return (f"#cand-{cid}" if p else None) if shareable else p

    needs = needs_doc["needs"]
    need_ids = [n["id"] for n in needs]
    nidx = {n: i for i, n in enumerate(need_ids)}
    per_need = summary["needs"]["per_need"]
    no_link = set(summary["needs"].get("needs_without_any_intervention_target_link") or summary["needs"].get("needs_without_any_link_target") or [])

    # ---- rows referenced by cells, compact
    rows_by_id = {r["row_id"]: r for r in matrix["rows"]}
    cells = matrix["cells"]
    prio_by_key = {(p["row_id"], p["need"]): p for p in prios["priorities"]}
    cell_keys = {(c["row_id"], c["need"]) for c in cells}
    orphan = sorted(k for k in prio_by_key if k not in cell_keys)
    row_order = sorted({c["row_id"] for c in cells} | {k[0] for k in orphan})
    ridx = {r: i for i, r in enumerate(row_order)}
    rows = []
    for rid in row_order:
        r = rows_by_id[rid]
        cards = []
        for c in r.get("cards") or []:
            cid = c["card_id"] if isinstance(c, dict) else c
            cards.append({"id": cid, "att": c.get("attachment") if isinstance(c, dict) else None, "path": cpath(cid)})
        nm, ok = row_label(r)
        acc = r.get("access_categories") or []
        st = r.get("status_class") or []
        mod = r.get("modality") if isinstance(r.get("modality"), list) else [r.get("modality")]
        if shareable:   # IT5 P13: a row's status class and modality derive from ChEMBL/MATRIX/DGIdb statements; access categories only from class-A scopes. The page never reads st/mod of a row.
            if ok:
                kept = [c for c in acc if access_category_allowed(c, allow)[0]]
                for c in kept:
                    lab = access_category_allowed(c, allow)[1]
                    if lab:
                        emitted["access:" + lab] += 1
                acc = kept
            else:   # identifier and counts only; per-row attributes of a withheld record are not embedded
                acc = []
            st, mod = [], []
        rows.append({"id": rid, "name": nm, "kind": r.get("kind"), "acc": acc, "st": st, "mod": mod,
                     "rec": r.get("records"), "dup": r.get("n_possible_duplicates") or 0, "cards": cards,
                     "tr": r.get("target_rows_total"), **({"w": 1} if not ok else {})})

    # ---- string table for repeated long strings
    strings: list[str] = []
    sidx: dict[str, int] = {}

    def S(s):
        if s not in sidx:
            sidx[s] = len(strings)
            strings.append(s)
        return sidx[s]

    def trim_criteria(cr: dict) -> dict:
        eq = cr.get("evidence_quality_independence") or {}
        tr = cr.get("transferability") or {}
        wr = cr.get("wwox_relevance") or {}
        dm = cr.get("direction_mechanism") or {}
        ce = cr.get("counter_evidence") or {}
        de = cr.get("discriminating_experiment") or {}
        return {
            "wwox": [wr.get("n_wwox_system_observations_in_need"), wr.get("need_evidence_scopes") or [], wr.get("intervention_assertion_scopes") or {}],
            "dir": [dm.get("L2"), dm.get("link_sources") or [], dm.get("targets") or []],
            "evq": [eq.get("listed_pertinent_assertions"), eq.get("distinct_papers"), eq.get("reading_depths_in_cards") or {}, eq.get("assertions_naming_no_paper")],
            "ctr": [ce.get("intervention_measured_null"), ce.get("need_counter_evidence_items")],
            "tra": [tr.get("scopes") or [], tr.get("species_of_assertions") or []],
            "pha": [(cr.get("pharmacology_safety_info") or {}).get("safety_assessment"), [] if shareable else ((cr.get("pharmacology_safety_info") or {}).get("status_class") or [])],
            "pot": cr.get("potency_and_assay_context"),
            "exp": [bool(de.get("exists")), de.get("card_endpoint_pursued") or []],
        }

    disp_list = sorted(prios.get("dispositions") or summary["priorities"]["all_dispositions_listed"])
    didx = {d: i for i, d in enumerate(disp_list)}

    def share_l1(l1, k):
        """Shareable: keep targets and source names only from allowlisted associations; the withheld rows are counted."""
        if not shareable:
            return l1
        al = assoc_by_pair.get(k, [])
        ok = [a for a in al if tag_allowed(assoc_tag(a), allow)]
        for a in ok:
            emitted[assoc_tag(a)] += 1
        genes = {x for a in ok for x in (a.get("target"), a.get("gene"))}
        l1 = list(l1)
        l1[2] = [t for t in l1[2] if t in genes]
        l1[3] = sorted({assoc_tag(a) for a in ok})
        l1[6] = [t for t in l1[6] if t in genes]
        if len(ok) < len(al):
            l1[5] = "withheld: at least one source row of this pair is outside the shareable allowlist; counts are kept"
        return l1 + [len(al) - len(ok)]

    pairs = []
    keys = sorted(cell_keys | set(orphan), key=lambda k: (k[1], k[0]))
    cell_by_key = {(c["row_id"], c["need"]): c for c in cells}
    for k in keys:
        c = cell_by_key.get(k)
        p = prio_by_key.get(k)
        o = {"r": ridx[k[0]], "n": nidx[k[1]]}
        if c:
            l1, l2, l3, l4 = (c[x] for x in LEVELS)
            o["l1"] = share_l1([l1.get("state"), l1.get("associations"), l1.get("targets") or [], l1.get("link_sources") or [], l1.get("readout_marker_only_links") or 0, l1.get("why"),
                                l1.get("pathway_member_targets_listed_apart") or [], bool(l1.get("source_caveat_stale"))], k)
            o["l2"] = [l2.get("state"), l2.get("consistent_associations"), l2.get("opposed_associations"), l2.get("unresolved_associations"),
                       [S(json.dumps(q, sort_keys=True) if not isinstance(q, str) else q) for q in (l2.get("certainty_qualifiers") or [])]]
            sg = {k: l3[k] for k in ("signs_wwox_system_readouts", "signs_case_reports", "signs_direct_genotype_comparison_vs_wild_type_only", "signs_effect_in_wild_type_or_carrier_arms",
                                  "signs_other_disease_precedent_not_observed_here", "safety_signals_kept_apart")
                  if l3.get(k)}
            o["l3"] = [l3.get("state"), l3.get("assertion_ids") or [], l3.get("by_scope") or {}, l3.get("cards") or [], l3.get("measured_null_assertions") or 0, l3.get("inference_assertions") or 0, sg,
                       l3.get("target_engagement_assays_not_readouts") or 0]
            o["l4"] = [l4.get("state"), l4.get("assertion_ids") or [], l4.get("by_scope") or {}, bool(l4.get("via_class_card"))]
            o["x"] = bool(c.get("exploration_only"))
        if p:
            cr = trim_criteria(p["criteria"])
            if shareable:
                al = [a for a in assoc_by_pair.get(k, []) if tag_allowed(assoc_tag(a), allow)]
                gs = {x for a in al for x in (a.get("target"), a.get("gene"))}
                cr["dir"] = [cr["dir"][0], sorted({assoc_tag(a) for a in al}), [t for t in cr["dir"][2] if t in gs]]
            o["p"] = {"d": didx[p["disposition"]], "w": S(p["disposition_reason"]), "nd": [S(x) for x in p.get("next_deepening") or []],
                      "cr": cr, "dup": p.get("possible_duplicates_not_merged") or 0}
            if "l1" not in o:
                lv = p["levels"]
                o["l1"] = [lv.get("L1_documented_link"), None, [], [], 0, None, [], False]
                o["l2"] = [lv.get("L2_mechanistic_coherence"), None, None, None, []]
                o["l3"] = [lv.get("L3_observed_effect"), [], {}, [], 0, 0, {}, 0]
                o["l4"] = [lv.get("L4_observed_recovery_in_wwox_system"), [], {}, False]
                o["x"] = bool(p.get("exploration_only"))
        pairs.append(o)

    # ---- needs panel
    lvl_counts: dict[str, dict[str, Counter]] = {nid: {lv: Counter() for lv in LEVELS} for nid in need_ids}
    for c in cells:
        for lv in LEVELS:
            lvl_counts[c["need"]][lv][c[lv]["state"]] += 1
    n_pairs = Counter(c["need"] for c in cells)
    n_prio = Counter(k[1] for k in prio_by_key)
    need_out = []
    for n in needs:
        pn = per_need[n["id"]]
        src = n.get("sources") or {}
        gaps = []
        if n["id"] in no_link:
            gaps.append("no headline (intervention-target) link in the catalogue for this need: no compound family can be linked")
        if pn.get("exploration_only"):
            gaps.append("direction uncertain: L2 mechanistic coherence is not evaluable; the family list is an exploration list")
        if pn.get("families_with_documented_link") and not pn.get("cells_L3_observed"):
            gaps.append("no observed effect (L3) for a linked family in the listed card assertions")
        if not pn.get("cells_L4_observed"):
            gaps.append("no observed recovery in a WWOX system (L4) for any intervention on this need")
        if not pn.get("wwox_system_observations"):
            gaps.append("no WWOX-system observation recorded for this need")
        if (n.get("coverage") or {}).get("status") == "NOT_ASSESSED":
            gaps.append("need's own coverage field says NOT_ASSESSED; the matrix sets it")
        need_out.append({
            "id": n["id"], "label": n.get("label"), "family": n.get("family"),
            "dir": (n.get("intervention_direction") or {}).get("direction"), "dir_on": (n.get("intervention_direction") or {}).get("on"),
            "dir_cert": (n.get("intervention_direction") or {}).get("certainty"), "dir_dna": (n.get("intervention_direction") or {}).get("do_not_assume"),
            "track": (n.get("track") or {}).get("value"), "track_basis": (n.get("track") or {}).get("basis"),
            "goal": (n.get("goal") or {}).get("value"), "goal_basis": (n.get("goal") or {}).get("basis"),
            "scopes": n.get("evidence_scope") or [], "explore": bool(pn.get("exploration_only")),
            "fam_link": pn.get("families_with_documented_link"), "rec_link": pn.get("records_with_documented_link"),
            "fam_cons": pn.get("families_consistent"), "fam_opp": pn.get("families_opposed"),
            "link_targets": pn.get("link_targets"), "wwox_obs": pn.get("wwox_system_observations"),
            "by_kind": pn.get("by_target_kind_records_families") or {}, "excluded_by_reason": pn.get("excluded_records_by_reason") or {},
            "fam_incl_pm": pn.get("families_incl_pathway_members"), "rec_incl_pm": pn.get("records_incl_pathway_members"),
            "fam_headline": pn.get("headline_families_intervention_targets", pn.get("families_with_documented_link")),
            "rec_headline": pn.get("headline_records_intervention_targets", pn.get("records_with_documented_link")),
            "levels": {lv: dict(sorted(lvl_counts[n["id"]][lv].items())) for lv in LEVELS},
            "n_pairs": n_pairs.get(n["id"], 0), "n_prio": n_prio.get(n["id"], 0),
            "gaps": gaps, "counter": n.get("counter_evidence") or [], "inferred": n.get("inferred") or [],
            "cards": [{"id": c, "path": cpath(c)} for c in (src.get("cards") or [])],
            "hyps": src.get("hypotheses") or [], "map": src.get("map_records") or [], "reg": src.get("registry_ids") or [],
            "papers": [x.get("paper_registry_ids") or [] for x in (src.get("papers") or [])],
            "targets": [(t.get("symbol"), t.get("target_kind")) for t in n.get("targets") or []],
            "notes": n.get("notes"),
        })

    # ---- headline / funnel numbers (all from data)
    u, cc, ev, mx, pr, ob = summary["units"], summary["catalogue_coverage"], summary["evaluated_vs_records"], summary["matrix"], summary["priorities"], summary["observations"]
    prio_rows = {k[0] for k in prio_by_key}
    card_rows = [r for r in matrix["rows"] if r.get("cards")]
    card_prio = [k for k in prio_by_key if rows_by_id[k[0]].get("cards")]
    funnel = {
        "records": u["catalogue_records"], "families": u["families"], "chembl_families": u["chembl_families"],
        "source_only_families": u["source_only_families_unresolved_identity"],
        "records_with_target_data": cc["records_with_any_target_row"],
        "records_with_action": cc["records_with_stated_action_on_a_need_target"], "families_with_action": cc["families_with_stated_action_on_a_need_target"],
        "records_with_link": cc["records_with_documented_link_to_a_need"], "families_with_link": cc["families_with_documented_link_to_a_need"],
        "pct_records_with_link": cc["pct_records_with_link"], "pct_link_of_target_rows": cc["pct_records_with_target_row_that_link"],
        "priority_pairs": pr["records"], "priority_rows": len(prio_rows), "pairs_not_prioritised": sum(pr["pairs_not_prioritised"].values()),
        "card_rows": len(card_rows), "card_rows_by_kind": dict(sorted(Counter(r["kind"] for r in card_rows).items())),
        "card_priority_pairs": len(card_prio), "card_priority_rows": len({k[0] for k in card_prio}),
        "evaluated_records": ev["records_evaluated_against_wwox_needs_with_any_observation"],
        "evaluated_meaning": ev["meaning"], "examined": ev["records_examined_by_target_match"],
        "needs": summary["needs"]["count"], "needs_direction_evaluable": summary["needs"]["direction_evaluable"],
        "needs_exploration": summary["needs"]["exploration_only"], "cells": mx["cells_nonempty"], "rows_in_matrix": mx["rows"],
        "name_twin_families": cc["touched_families_with_a_name_twin_in_another_family_not_merged"],
        "families_if_twins_collapsed": cc["families_touching_a_need_if_name_twins_were_collapsed_SENSITIVITY_ONLY"],
        "readout_only_records": cc["records_touching_only_readout_markers"],
        "by_number_of_needs": cc["families_by_number_of_needs_touched"],
        "headline_definition": cc.get("headline_definition"),
        "union_headline_records": cc.get("union_headline_records", cc["records_with_documented_link_to_a_need"]),
        "union_headline_families": cc.get("union_headline_families", cc["families_with_documented_link_to_a_need"]),
        "union_pm_records": cc.get("union_with_pathway_members_records"), "union_pm_families": cc.get("union_with_pathway_members_families"),
        "pct_incl_pm": cc.get("pct_records_incl_pathway_members"),
        "effector_readout_only_records": cc.get("records_touching_only_effector_constraints_or_readout_markers", cc["records_touching_only_readout_markers"]),
        "excluded_rows": share_excluded_rows(cc.get("excluded_rows") or {}) if shareable else (cc.get("excluded_rows") or {}),
        "unit_records": u["records_are"], "unit_coverage": u["coverage_unit"], "unit_family_rule": u["family_rule"],
        "overlap_warning": cc["overlap_warning"],
    }
    access = {
        "total": stats["entries_total"], "overlapping": stats["access_category_overlapping_counts"],
        "signatures": stats["access_signature_sums_to_total"], "unknown": stats["access_unknown_unverified_entries"],
        "universe": stats["universe"], "not_obtained": stats.get("not_obtained") or [],
        "dsld_note": (stats.get("dsld") or {}).get("bulk_list_coverage_note"),
        "by_status": stats["by_status_class"], "by_modality": stats["by_modality"], "by_origin": stats["by_origin"],
        "rows_access_in_matrix": dict(sorted(Counter(a for r in matrix["rows"] for a in (r.get("access_categories") or ["(none)"])).items())),
    }
    excl = {}
    for a in assocs:
        if a.get("excluded_from_counts") and a.get("target_kind") in COUNTED_KINDS:   # same perimeter as the coverage summary
            e = excl.setdefault(a["catalogue_id"], {"id": a["catalogue_id"], "name": a.get("compound"), "reason": a["excluded_from_counts"], "genes": set(), "needs": set(), "src": a.get("link_source")})
            e["genes"].add(a.get("gene") or a.get("hgnc_id") or "?")
            e["needs"].add(a["need"])
    excluded_detail = sorted(({"id": e["id"], "name": (e["name"] if not shareable else e["id"].replace("CAT:", "")), "reason": (e["reason"] if not shareable else e["reason"].split(":")[0] + " (detail withheld)"), "genes": (sorted(map(str, e["genes"])) if not shareable else []),
                               "n_needs": len(e["needs"]), "src": e["src"]} for e in excl.values()), key=lambda e: (e["reason"].split(":")[0], e["id"]))
    leads_path = cov / "lead_dispositions.json"
    leads = jload(leads_path) if leads_path.exists() else {"_note": None, "dispositions": []}
    card_leads = []
    for k, p in sorted(prio_by_key.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        r = rows_by_id[k[0]]
        if r.get("cards") and p["disposition"] in ("consistent_mechanism_candidate", "exploration_candidate", "opposite_mechanism", "mixed_consistent_and_opposed_actions", "source_queried_without_result", "incomplete_or_failed_query"):
            card_leads.append({"row": row_label(r)[0], "need": k[1], "disp": p["disposition"], "levels": [p["levels"].get(x) for x in LEVELS],
                               "cards": [{"id": c["card_id"], "path": cpath(c["card_id"])} for c in r["cards"]]})
    srcs = source_rows(manifest, stats, summary)
    tech = {
        "schema": summary["schema"], "view_schema": SCHEMA, "matrix_schema": matrix.get("schema"),
        "generated_from": matrix.get("generated_from"), "catalog_generated_utc": stats.get("generated_utc"),
        "catalog_file": stats.get("catalog_file"), "sources": srcs,
        "inputs_status": summary["inputs_status"], "source_states_summary": summary["source_states"],
        "dgidb_age": stats.get("dgidb_age"), "units": u, "limits_summary": summary["limits"],
        "regeneration": REGEN_CMD, "never_summed": bool(matrix.get("never_summed")),
        "needs_schema": needs_doc.get("schema"), "needs_status": needs_doc.get("status"),
    }
    ctx = {"needs_doc": needs_doc, "summary": summary, "matrix": matrix, "prios": prios, "stats": stats, "allow": allow, "assoc_by_family": assoc_by_family, "cards": cards_all, "source": source}
    cur = build_curated(dr, ctx)
    cur.update(build_it7(dr, funnel, summary["matrix"], summary["units"], cur))
    if with_ranking:
        rk = build_ranking(dr, cur, source)
        if rk:
            cur["ranking"] = rk
    if cur.get("wd_name_rows"):
        emitted["name:" + WD_SOURCE_KEY] += cur["wd_name_rows"]
    cur.pop("wd_name_rows", None)
    cur["footer"] = build_footer(source, allow, emitted, srcs)
    P_out = {
        "source": source, "cur": cur,
        "schema": SCHEMA, "funnel": funnel, "access": access, "matrix_summary": mx, "observations": ob,
        "dispositions": [{"id": d, "n": pr["by_disposition"].get(d, 0), "cells": (pr.get("by_disposition_cells") or {}).get(d, pr["by_disposition"].get(d, 0)),
                          "fam": (pr.get("by_disposition_distinct_families_or_rows") or {}).get(d), "def": (prios.get("dispositions") or {}).get(d)} for d in disp_list],
        "has_distinct": bool(pr.get("by_disposition_distinct_families_or_rows")),
        "exploration_flagged": pr["exploration_flagged"], "needs": need_out, "rows": rows, "pairs": pairs, "strings": strings,
        "tech": tech, "excluded_detail": excluded_detail, "leads": leads.get("dispositions") or [], "leads_note": leads.get("_note"), "card_leads": card_leads, "orphan_priorities": len(orphan), "ranking_note": prios.get("ranking"), "no_probability": prios.get("no_probability"),
        "level_defs": dict(matrix.get("levels") or {}), "pair_unit": matrix.get("unit"),
    }
    if shareable:
        separate_gene_therapy(cur)
        return apply_prose_policy(P_out, allow)
    return P_out


def separate_gene_therapy(cur: dict) -> None:
    """Project the existing ordering onto repurposing units for the public edition."""
    ranking = cur.get("ranking")
    if not ranking:
        return
    gene_units = {u["id"] for u in ranking["units"] if u["unit_type"] == "gene_therapy"}
    gene_cards = {card for u in ranking["units"] if u["id"] in gene_units for card in u["cards"]}
    cur["cands"] = [c for c in cur["cands"] if c["id"] not in gene_cards]
    for collection in ("threads", "needs"):
        for row in cur[collection]:
            row["cards"] = [c for c in row["cards"] if c not in gene_cards]
    meta = cur["meta"]
    meta["n_cards"] = len(cur["cands"])
    meta["n_cards_by_goal"] = dict(Counter(c["goal"] for c in cur["cands"]))
    meta["n_abstentions"] = sum(c["abstention"] for c in cur["cands"])

    units = ranking["units"] = [u for u in ranking["units"] if u["id"] not in gene_units]
    classes = Counter(u["class"] for u in units)
    ranking["meta"].update(units_total=len(units), units_ranked=len(units) - classes["EXCL"],
                           by_class={key: classes[key] for key in RK_CLASSES})
    for selection in ranking["selections"].values():
        selection["top"] = [uid for uid in selection["top"] if uid not in gene_units]
        selection["apart"] = [row for row in selection["apart"] if row["id"] not in gene_units]
        for key in ("groups", "objective"):
            selection[key] = {uid: value for uid, value in selection[key].items() if uid not in gene_units}
        selection["n_listed"] = len(selection["top"])
    ranking["uncarded"] = [row for row in ranking["uncarded"] if row["related_unit"] not in gene_units]
    for key in ("investigations", "further_investigations", "conditional_hypotheses", "compound_view"):
        if ranking.get(key) is not None:
            ranking[key] = [row for row in ranking[key] if row.get("inv_id") != "INV-01"]
    for key in ("investigation_comparators", "investigation_physiological"):
        (ranking.get(key) or {}).pop("INV-01", None)
    cur["work_order"]["entries"] = [row for row in cur["work_order"]["entries"] if not gene_cards.intersection(row["cards"])]
    cur["hypotheses"] = [row for row in cur["hypotheses"] if not gene_cards.intersection(row["cards"])]
    for card in gene_cards:
        cur["work_order"]["card_windows"].pop(card, None)
    cur["evidence_graph"]["chains"] = [chain for chain in cur["evidence_graph"]["chains"] if chain["id"] != "rescue-window"]



# ------------------------------------------------------------------ static (server-rendered) parts
E = html.escape


def fmt(n) -> str:
    return f"{n:,}" if isinstance(n, int) else str(n)


def num(key: str, value) -> str:
    """A headline number: the value is also written in data-k so a test can compare it with the source JSON."""
    return f'<b class="num" data-k="{E(key)}" data-v="{E(str(value))}">{E(fmt(value))}</b>'


def render_sources(srcs: list[dict]) -> str:
    if not srcs:
        return '<p class="state-none">No source states recorded in the cache manifest (this is a missing record, not a successful query).</p>'
    out = ['<table class="tbl"><thead><tr><th>Source</th><th>State</th><th>Detail</th><th>Retrieved (UTC)</th><th>Version</th><th>Licence</th></tr></thead><tbody>']
    for s in srcs:
        c = s["state_class"]
        label = {"ok": "OK", "failed": "FAILED", "incomplete": "INCOMPLETE", "stale": "STALE", "truncated": "TRUNCATED/PARTIAL", "not_fetched": "NOT FETCHED", "other": "UNRECOGNISED"}[c]
        if c == "other":
            label += f" ({s['status']})"
        elif c != "ok":
            label += f" ({s['status']})"
        prob = f'<div class="prob">problems: {E("; ".join(map(str, s["problems"])))}</div>' if s["problems"] else ""
        lic = E(s.get("licence") or "licence not recorded")
        cls = "lic-warn" if "NOT CLEARED" in (s.get("licence") or "").upper() else ""
        out.append(f'<tr data-source="{E(s["id"])}" data-state="{c}"><td>{E(s["name"])}<div class="mut">{E(s["id"])}</div></td>'
                   f'<td><span class="st st-{c}">{E(label)}</span></td><td>{E(str(s["detail"] or "no detail recorded"))}{prob}</td>'
                   f'<td>{E(str(s["retrieved_utc"] or "not recorded"))}</td><td>{E(str(s["version"] or "not recorded"))}</td>'
                   f'<td class="{cls}">{lic}</td></tr>')
    out.append("</tbody></table>")
    return "".join(out)


def bar(p) -> str:
    return f'<span class="bar"><i style="width:{max(0.4, min(100, p or 0))}%"></i></span>'


def render_static(P: dict) -> dict[str, str]:
    f, a, t = P["funnel"], P["access"], P["tech"]
    rec, fam = f["records"], f["families"]
    steps = [
        ("records", "1", "Catalogue records enumerated", num("funnel.records", rec), "records",
         f'{E(f["unit_records"])}. Bar: share of the {fmt(rec)} records.', 100),
        ("families", "2", "Families (grouping of those records)", num("funnel.families", fam), "families",
         f'{E(f["unit_family_rule"])}. {fmt(f["chembl_families"])} ChEMBL families and {fmt(f["source_only_families"])} source-only families whose identity is unresolved. A family is not a distinct drug.', 100),
        ("records_with_target_data", "3", "Records with target data", num("funnel.records_with_target_data", f["records_with_target_data"]), "records",
         f'{pct(f["records_with_target_data"], rec)}% of {fmt(rec)} records carry any target row (ChEMBL mechanism or DGIdb).', pct(f["records_with_target_data"], rec)),
        ("records_with_action", "4", "Records with a STATED ACTION on an intervention target of a need", num("funnel.records_with_action", f["records_with_action"]), "records",
         f'Headline, first: the source states what the compound does to the target (inhibitor, agonist, ...). In families: {num("funnel.families_with_action", f["families_with_action"])} of {fmt(fam)}. '
         f'Still a source statement about a target: not evidence of effect in WWOX and not rescue.', pct(f["records_with_action"], rec)),
        ("records_with_link", "5", "Records with a TARGET LISTED (intervention target of a need; action stated or not)", num("funnel.records_with_link", f["records_with_link"]), "records",
         f'{f["pct_records_with_link"]["percent"]}% of {fmt(f["pct_records_with_link"]["denominator"])} records; {f["pct_link_of_target_rows"]["percent"]}% of the {fmt(f["pct_link_of_target_rows"]["denominator"])} records with target data. '
         f'In families: {num("funnel.families_with_link", f["families_with_link"])} of {fmt(fam)}. {fmt(f["records_with_link"] - f["records_with_action"])} of these records state no action (a listing, a bioactivity compilation or an association): they are listed, not documented interactions. '
         f'Intervention targets only (pathway members, effector constraints and readout markers are not counted; see the split below).', pct(f["records_with_link"], rec)),
        ("priority_pairs", "6", "Priorities", num("funnel.priority_pairs", f["priority_pairs"]), "(family, need) pairs",
         f'On {num("funnel.priority_rows", f["priority_rows"])} distinct families or interventions; a disposition, not a ranking. A further {num("funnel.pairs_not_prioritised", f["pairs_not_prioritised"])} pairs stay in the matrix only. Out of {fmt(f["cells"])} non-empty pairs.', pct(f["priority_pairs"], f["cells"])),
        ("card_rows", "7", "Card-attached", num("funnel.card_rows", f["card_rows"]), "families or interventions with a card",
         f'{", ".join(f"{fmt(v)} {E(k.replace("_", " "))}" for k, v in f["card_rows_by_kind"].items())}. {num("funnel.card_priority_pairs", f["card_priority_pairs"])} priority pairs on {num("funnel.card_priority_rows", f["card_priority_rows"])} of them.', pct(f["card_rows"], f["rows_in_matrix"])),
        ("evaluated_records", "8", "Evaluated against WWOX (own definition)", num("funnel.evaluated_records", f["evaluated_records"]), "records",
         f'Definition: {E(f["evaluated_meaning"])}. This is NOT the number examined by target match ({num("funnel.examined", f["examined"])} records, which is step 1) and NOT a count of tested drugs.', pct(f["evaluated_records"], rec)),
    ]
    fun = ['<ol class="funnel">']
    for key, n, title, val, unit, note, p in steps:
        fun.append(f'<li data-step="{key}"><div class="fh"><span class="fn">{n}</span><span class="ft">{E(title)}</span>{val}<span class="unit">{E(unit)}</span></div>{bar(p)}<p class="mut">{note}</p></li>')
    fun.append("</ol>")
    fun.append(f'<p class="mut">Units differ between steps (records, families, pairs, interventions): compare a bar only with its own unit. Needs share targets, so per-need family counts must not be added: {E(f["overlap_warning"])}. '
               f'{num("funnel.name_twin_families", f["name_twin_families"])} touched families have a name twin in another family (not merged; {num("funnel.families_if_twins_collapsed", f["families_if_twins_collapsed"])} families would touch a need if twins were collapsed: sensitivity only). '
               f'{num("funnel.readout_only_records", f["readout_only_records"])} records touch only readout markers or effector constraints and are not links.</p>')
    fun.append('<h3>Link counts by target kind (unions, each counted once)</h3><table class="tbl" data-table="link-split"><thead><tr><th>Counted</th><th>Records</th><th>Families</th><th>Share of records</th></tr></thead><tbody>'
               f'<tr><td><b>Headline, first</b>: stated action on an intervention target or disease gene product</td><td>{num("funnel.records_with_action", f["records_with_action"])}</td><td>{num("funnel.families_with_action", f["families_with_action"])}</td><td>{pct(f["records_with_action"], rec)}%</td></tr>'
               f'<tr><td><b>Target listed</b> (headline definition: intervention targets and disease gene products, action stated or not)</td><td>{num("funnel.union_headline_records", f["union_headline_records"])}</td><td>{num("funnel.union_headline_families", f["union_headline_families"])}</td><td>{pct(f["union_headline_records"], rec)}%</td></tr>'
               + (f'<tr><td>Headline plus pathway members (not headline; shown apart)</td><td>{num("funnel.union_pm_records", f["union_pm_records"])}</td><td>{num("funnel.union_pm_families", f["union_pm_families"])}</td><td>{pct(f["union_pm_records"], rec)}%</td></tr>' if f.get("union_pm_records") is not None else "")
               + f'<tr><td>Kept out of links: touch only effector constraints (e.g. MAPT) or readout markers</td><td>{num("funnel.effector_readout_only_records", f["effector_readout_only_records"])}</td><td></td><td>{pct(f["effector_readout_only_records"], rec)}%</td></tr>'
               '</tbody></table>' + (f'<p class="mut">{E(f["headline_definition"])}</p>' if f.get("headline_definition") else ""))
    ex = f.get("excluded_rows") or {}
    if ex:
        det = P["excluded_detail"]
        fun.append(f'<h3>Excluded from counts, with reasons</h3><p>{num("funnel.excluded_records", ex.get("records", 0))} catalogue records carry a row kept out of every count: '
                   + ", ".join(f'{E(k.replace("_", " "))} {num("funnel.excluded." + k, v)}' for k, v in sorted((ex.get("by_reason") or {}).items()))
                   + '. Rules: a <b>source artefact</b> is a lone Guide-to-Pharmacology row from a gene list that also holds unrelated targets (rule: a second source is required); '
                   'a <b>placeholder</b> is a drug literally named NULL; an <b>alias risk</b> is a PDK1 row on a record that also carries PDPK1 with no ChEMBL PDK1 mechanism (unresolved, listed, not counted).</p>'
                   '<details><summary>list the excluded records (' + str(len(det)) + ')</summary><table class="tbl" data-table="excluded"><thead><tr><th>Record</th><th>Reason</th><th>Genes</th><th>Needs</th></tr></thead><tbody>'
                   + "".join(f'<tr><td>{E(str(e["name"]))}<div class="mut">{E(e["id"])}</div></td><td>{E(e["reason"])}</td><td>{E(", ".join(e["genes"]))}</td><td>{e["n_needs"]}</td></tr>' for e in det)
                   + '</tbody></table></details>')

    tk = f.get("target_kind_split") or {}
    if tk:
        fun.append('<h3>Target-kind split reported by the module</h3><table class="tbl"><tbody>' + "".join(
            f'<tr data-tk="{E(k)}"><td><code>{E(k)}</code></td><td>' + (
                ", ".join(f"{E(str(a))}: {num('tk.' + k + '.' + str(a), b)}" for a, b in v.items()) if isinstance(v, dict) else E(json.dumps(v))) + "</td></tr>"
            for k, v in sorted(tk.items())) + "</tbody></table>")
    # access
    tot = a["total"]
    order = ["supplement", "OTC", "prescription", "experimental", "unknown/unverified"]
    ac = ['<table class="tbl"><thead><tr><th>Access category</th><th>Records</th><th>Share of ' + fmt(tot) + '</th><th></th></tr></thead><tbody>']
    for k in order + sorted(set(a["overlapping"]) - set(order)):
        if k in a["overlapping"]:
            v = a["overlapping"][k]
            ac.append(f'<tr data-access="{E(k)}"><td>{E(k)}</td><td>{num("access." + k, v)}</td><td>{pct(v, tot)}%</td><td>{bar(pct(v, tot))}</td></tr>')
    ac.append("</tbody></table>")
    ac.append(f'<p><b>Unknown share:</b> {num("access.unknown", a["unknown"])} of {fmt(tot)} records ({pct(a["unknown"], tot)}%) have no access evidence in any source queried. '
              'Unknown means not obtained, not "not available".</p>')
    ac.append('<p class="mut">Categories overlap (a record can have OTC and prescription evidence), so the rows above do not sum to the total. '
              'Mutually exclusive signatures, which do sum to the total:</p><p class="chips">' +
              " ".join(f'<span class="chip">{E(k)}: {fmt(v)}</span>' for k, v in sorted(a["signatures"].items(), key=lambda kv: -kv[1])) + "</p>")
    ac.append('<div class="note"><b>Scope.</b> An access category is US evidence found in the sources on the retrieval dates shown under technical details '
              '(openFDA NDC listings, NIH DSLD labels matched by normalised name, ChEMBL and MATRIX status flags). '
              'It is not an approval, not appropriateness for any person, and not a safety statement. Non-US access was not obtained. ' +
              'Catalogue note: ' + E(a["universe"].get("meaning_of_the_previous", "")) + '. DSLD: ' + E(a.get("dsld_note") or "no note") + '.</div>')
    ac.append('<p class="mut">Not obtained: ' + E("; ".join(a["not_obtained"])) + "</p>")

    # dispositions
    hd = P.get("has_distinct")
    dp = ['<table class="tbl"><thead><tr><th>Disposition</th><th>Pairs (cells)</th>' + ('<th>Distinct families or rows</th>' if hd else "") + '<th>Meaning</th></tr></thead><tbody>']
    for d in P["dispositions"]:
        dp.append(f'<tr data-disp="{E(d["id"])}"><td><span class="dp dp-{E(d["id"])}">{E(d["id"].replace("_", " "))}</span></td><td>{num("disp." + d["id"], d["n"])}</td>'
                  + (f'<td>{num("dispfam." + d["id"], d["fam"])}</td>' if hd and d["fam"] is not None else ("<td>0</td>" if hd else "")) + f'<td>{E(d["def"] or "")}</td></tr>')
    dp.append("</tbody></table>")
    if hd:
        dp.append('<p class="mut">Cells and distinct families are different units: one family can hold several cells (one per need). A count of cells is not a count of compounds.</p>')
    dp.append(f'<p class="mut">{E(str(P["ranking_note"]))}. {num("disp.exploration_flagged", P["exploration_flagged"])} priority pairs are flagged exploration (need direction uncertain).</p>')

    # levels summary
    ms = P["matrix_summary"]
    lv = ['<table class="tbl"><thead><tr><th>Level</th><th>State</th><th>Cells</th></tr></thead><tbody>']
    for lvl in ("L1", "L2", "L3", "L4"):
        if isinstance(ms.get(lvl + "_states"), dict):
            items = [(k, v) for k, v in sorted(ms[lvl + "_states"].items())]
        else:
            items = [(k[3:], ms[k]) for k in sorted(ms) if k.startswith(lvl + "_") and isinstance(ms[k], int)]
        for k, v in items:
            lv.append(f'<tr><td>{lvl}</td><td>{E(k.replace("_", " "))}</td><td>{num("matrix." + lvl + "." + k, v)}</td></tr>')
    lv.append("</tbody></table><p class='mut'>Each level is a separate partition of the same cells; the rows are never added across levels.</p>")

    # leads
    ld = [f'<p class="mut">{E(str(P.get("leads_note") or ""))}</p>' if P.get("leads_note") else ""]
    share = P["source"] == "shareable"   # no repository-relative link in the shareable build: file names are printed as text
    if share:
        ld.append('<p>A catalogue target listing (a stated action, or none) is a source statement, not a recommendation. Reasoned endings of searches, including abstentions and opposite mechanisms, each with what would reopen it. File names below are repository records, printed as text (they are not part of this package).</p>')
    else:
        ld.append('<p>A catalogue target listing (a stated action, or none) is a source statement, not a recommendation. Reasoned endings of searches, including abstentions and opposite mechanisms, each with what would reopen it. Same content as the section "Catalogue-derived leads" of <a href="../../repurposing_batch_selection_20261028_module.md">the handoff</a> (<code>../../repurposing_batch_selection_20261028_module.md</code>). Sources: <code>coverage/lead_dispositions.json</code>.</p>')
    ld.append(f'<h3>Lead dispositions ({num("leads.n", len(P["leads"]))})</h3>')
    for d in P["leads"]:
        card = (f'<code>{E(d["card"])}</code>' if share else f'<a href="../{E(d["card"])}">{E(d["card"])}</a>') if d.get("card") else "no card"
        rec = d.get("record")
        reca = (f'<code>{E(rec)}</code>' if share else f'<a href="../{E(rec)}">{E(rec)}</a>') if rec else "none"
        ld.append(f'<div class="item" data-lead="{E(d["id"])}"><div class="top"><span class="nm">{E(d["id"])}</span><span class="chip">decision: {E(d["decision"])}</span><span class="mut">{E(d["need"])}</span></div>'
                  f'<div>{E(d["subject"])}</div><dl class="crit"><dt>Why</dt><dd>{E(d["why"])}</dd><dt>Reopening condition</dt><dd>{E(d["reopening_condition"])}</dd>'
                  f'<dt>Next experiment</dt><dd>{E(d["next_experiment"])}</dd><dt>Owner</dt><dd>{E(d["owner"])}</dd><dt>Card</dt><dd>{card}</dd><dt>Record</dt><dd>{reca}</dd>'
                  f'<dt>Catalogue ids</dt><dd>{E(", ".join(d.get("catalogue_ids") or []) or "none")}</dd></dl></div>')
    ld.append(f'<h3>Card-attached catalogue pairs ({num("leads.card_pairs", len(P["card_leads"]))})</h3><table class="tbl" data-table="card-leads"><thead><tr><th>Compound or intervention</th><th>Need</th><th>Disposition</th><th>L1</th><th>L2</th><th>L3</th><th>L4</th><th>Card</th></tr></thead><tbody>')
    for c in P["card_leads"]:
        cl = ", ".join(f'<a href="{E(x["path"])}">{E(x["id"])}</a>' if x["path"] else E(x["id"]) for x in c["cards"])
        ld.append(f'<tr><td>{E(c["row"])}</td><td>{E(c["need"])}</td><td><span class="dp dp-{E(c["disp"])}">{E(c["disp"].replace("_", " "))}</span></td>' + "".join(f"<td>{E(str(x).replace('_', ' '))}</td>" for x in c["levels"]) + f"<td>{cl}</td></tr>")
    ld.append("</tbody></table>")

    # technical
    bad = [x for x in t["sources"] if x["state_class"] != "ok"]
    banner = ""
    if bad:
        banner = ('<div class="warnbar" id="source-banner" role="alert"><b>Source states are not all OK:</b> ' + "; ".join(
            f'<span class="st st-{x["state_class"]}" data-banner="{E(x["id"])}">{E(x["name"])}: {E(str(x["status"]))}</span> {E(str(x["detail"] or ""))}' for x in bad)
            + ' Every absence-type result below ("no catalogue link found", "source queried without result") carries this caveat, and none is a negative finding about biology.</div>')
    tc = [f'<p>Data generated (catalogue): {E(str(t["catalog_generated_utc"]))}. This view reads no clock; the build is deterministic from the inputs below.</p>',
          f'<p>Regenerate: <code>{E(t["regeneration"])}</code></p>']
    tc.append("<h3>Sources, versions, licences, states</h3>" + render_sources(t["sources"]))
    tc.append(f'<p data-k="sources.not_ok" data-v="{len(bad)}">Sources not in state OK: {len(bad)}. ' +
              ("A source not in state OK turns every disposition into <i>incomplete or failed query</i>; that is not a negative." if bad else "None: no disposition is currently demoted to incomplete or failed query.") + "</p>")
    ins = t["inputs_status"]
    tc.append("<h3>Input checks</h3><ul>" + "".join(
        f'<li>{E(k.replace("_", " "))}: ' + (f'<span class="st st-{"stale" if k.startswith("stale") else "failed"}">{len(v)} listed</span> {E(", ".join(map(str, v)))}' if v else '<span class="st st-ok">none</span>') + "</li>"
        for k, v in sorted(ins.items())) + "</ul>")
    d = t.get("dgidb_age") or {}
    if d:
        tc.append(f'<p class="note"><b>DGIdb.</b> {E(d.get("reading", ""))} Licence not cleared for public release: DGIdb-derived rows stay in the development repository. '
                  f'Live service checked {E(str(d.get("live_service_checked_utc")))}; {num("dgidb.differs", d.get("sources_where_live_service_differs_from_export"))} sources differ from the export. {E(d.get("current_service_coverage", ""))}</p>')
    tc.append("<h3>Input digests</h3><ul>" + "".join(f"<li><code>{E(str(k))}</code> {E(str(v))}</li>" for k, v in (t.get("generated_from") or {}).items()) + "</ul>")
    tc.append(f'<p class="mut">Schemas: {E(str(t["schema"]))}, matrix {E(str(t["matrix_schema"]))}, needs {E(str(t["needs_schema"]))}, view {E(t["view_schema"])}. Catalogue file: {E(json.dumps(t.get("catalog_file")))}</p>')

    limits = ("<ul>"
              "<li><b>Association is not modulation, and modulation is not rescue.</b> A headline link (L1) is a source statement about a target; it says nothing about a change in a WWOX-deficient system.</li>"
              "<li><b>No efficacy is shown or implied.</b> L3 is an assertion listed as pertinent to the need, with its sign and scope (other-disease precedent, enzyme or cell-free engagement and safety signals are separate states); L4 is a technical comparison against the disease change in a WWOX system, not efficacy and not safety.</li>"
              "<li><b>Scores are not probabilities.</b> There is no score or probability in this view. Dispositions are reasoned categories; the order is need id then row id, not evidence volume. Any model score elsewhere in the module is not a probability.</li>"
              "<li><b>Combinations are not inferred.</b> No synergy, complementarity or joint effect is computed; sets of compounds are not scored.</li>"
              "<li><b>Exploration lists.</b> For the " + num("funnel.needs_exploration", f["needs_exploration"]) + " needs whose direction is uncertain, L2 is not evaluable and the compound list is for exploration, not a list of favourable treatments.</li>"
              "<li><b>Access is US evidence, dated;</b> not approval, appropriateness or safety. Unknown is not negative. Safety is NOT_ASSESSED for every family; potency is not carried.</li>"
              "<li><b>A family is not a drug.</b> Records are source-level substance records (salts, stereoisomers and source-only rows count once each); name twins are not merged.</li>"
              "<li><b>Pertinence is listed by hand per assertion;</b> an assertion not in the pertinence table is not counted. Absence in cards (none in cards) is not a negative finding. Seizure-need cells are symptom-level inferences. Role rows carry certainty qualifiers.</li>"
              "<li>Public disease and reference-genotype level only. Nothing here is medical advice.</li>"
              "</ul>" + "<p class='mut'>Source limits recorded by the module: " + E("; ".join(t["limits_summary"])) + "</p>")
    return {"LEADS": "".join(ld), "BANNER": banner, "FUNNEL": "".join(fun), "ACCESS": "".join(ac), "DISPOSITIONS": "".join(dp), "LEVELS": "".join(lv), "TECH": "".join(tc), "LIMITS": limits,
            "NNEEDS": fmt(f["needs"]), "NPAIRS": fmt(f["cells"]), "NPRIO": fmt(f["priority_pairs"])}


# ------------------------------------------------------------------ page template
CSS = r"""
:root{--bg:#fbfaf7;--fg:#1d2127;--mut:#5d6672;--card:#fff;--line:#d9dde3;--acc:#1f5f8b;--accbg:#e6f0f7;--warn:#8a4b00;--warnbg:#fff1dc;--bad:#9b1c1c;--badbg:#fde8e8;--ok:#1d6b3a;--okbg:#e4f4ea;--bar:#2f7cab}
.lvl{display:inline-block;padding:1px 7px;border:1px solid var(--line);border-radius:10px;font-size:.85em;font-weight:600;white-space:nowrap}.lvl-catalogued{border-style:dotted}.lvl-linked{border-style:dashed}.lvl-deepened{border-style:solid}.lvl-functional_measure{border-width:2px;border-style:solid;border-color:var(--acc)}.lvl-hypothetical{border-style:double;border-width:3px}.lvl-legend{list-style:none;padding-left:0;display:grid;gap:4px}.tblwrap{overflow-x:auto;max-width:100%}.wo-fig{margin:10px 0;padding:8px 10px;border:1px solid var(--line);border-radius:6px;background:var(--card)}.wo-fig svg{display:block;max-width:420px;height:auto}.wo-fig figcaption{margin-bottom:4px}.fg-l{fill:var(--fg);font:13px system-ui,sans-serif}.fg-v{fill:var(--fg);font:600 13px system-ui,sans-serif}.fg-n{fill:var(--mut);font:11px system-ui,sans-serif}.fg-track{fill:var(--bg);stroke:var(--line)}.fg-bar{fill:var(--bar)}.fg-wh{stroke:var(--fg);stroke-width:1.5}.fg-dot{fill:var(--acc)}.wo-fig-tab{width:100%;table-layout:fixed;border-collapse:collapse;font-size:.82em;margin-top:6px}.wo-fig-tab caption{text-align:left;color:var(--mut);padding-bottom:2px}.wo-fig-tab th,.wo-fig-tab td{border-top:1px solid var(--line);padding:2px 4px;text-align:left;overflow-wrap:anywhere;font-weight:400}.wo-fig-tab thead th{font-weight:600}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#14171b;--fg:#e6e8eb;--mut:#a0a8b3;--card:#1c2026;--line:#333a43;--acc:#7fb8e0;--accbg:#1f3342;--warn:#f0b36a;--warnbg:#3b2a12;--bad:#f09a9a;--badbg:#3d1a1a;--ok:#7fd29b;--okbg:#17321f;--bar:#5a9fcc}}
:root[data-theme=dark]{--bg:#14171b;--fg:#e6e8eb;--mut:#a0a8b3;--card:#1c2026;--line:#333a43;--acc:#7fb8e0;--accbg:#1f3342;--warn:#f0b36a;--warnbg:#3b2a12;--bad:#f09a9a;--badbg:#3d1a1a;--ok:#7fd29b;--okbg:#17321f;--bar:#5a9fcc}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
main,header .in,nav .in{max-width:1180px;margin:0 auto;padding:0 16px}
header{padding:18px 0 6px}h1{font-size:1.45rem;margin:0 0 4px}h2{font-size:1.2rem;margin:0 0 8px}h3{font-size:1rem;margin:16px 0 6px}
section{margin:22px 0;padding:14px 16px;background:var(--card);border:1px solid var(--line);border-radius:10px}
nav{position:sticky;top:0;background:var(--bg);border-bottom:1px solid var(--line);z-index:5}
nav .in{display:flex;gap:4px 12px;flex-wrap:wrap;padding-top:6px;padding-bottom:6px;font-size:.88rem}
a{color:var(--acc)}code{font-size:.85em;background:var(--accbg);padding:1px 4px;border-radius:4px;word-break:break-all}
.mut{color:var(--mut);font-size:.88em}.note{background:var(--warnbg);color:var(--fg);border-left:4px solid var(--warn);padding:8px 12px;border-radius:6px;margin:10px 0}
.tbl{width:100%;border-collapse:collapse;font-size:.9rem;display:block;overflow-x:auto}.tbl th,.tbl td{border-bottom:1px solid var(--line);padding:5px 8px;text-align:left;vertical-align:top}
.num{font-variant-numeric:tabular-nums}.funnel{list-style:none;margin:0;padding:0}.funnel li{padding:8px 0;border-bottom:1px solid var(--line)}
.fh{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 10px}.fn{background:var(--accbg);color:var(--acc);border-radius:50%;width:1.6em;height:1.6em;display:inline-flex;align-items:center;justify-content:center;font-weight:600}
.ft{font-weight:600}.funnel .num{font-size:1.2rem}.unit{font-size:.8rem;background:var(--accbg);color:var(--acc);padding:1px 8px;border-radius:99px}
.bar{display:block;height:7px;background:var(--line);border-radius:4px;margin:4px 0;overflow:hidden}.bar i{display:block;height:100%;background:var(--bar)}
.chip,.st,.dp,.lv{display:inline-block;padding:1px 8px;border-radius:99px;font-size:.78rem;border:1px solid var(--line);margin:1px 2px;white-space:nowrap}
.chips{line-height:2}#lvl-now .chip,#disp-now .chip{white-space:normal}
.st-ok{background:var(--okbg);color:var(--ok)}.st-failed{background:var(--badbg);color:var(--bad);font-weight:700}.st-stale{background:var(--warnbg);color:var(--warn);font-weight:700}
.st-truncated{background:var(--warnbg);color:var(--warn);border-style:dashed;font-weight:700}.st-not_fetched{background:transparent;color:var(--mut);border-style:dotted;font-weight:700}.st-other{background:var(--badbg);color:var(--bad);border-style:dashed}
.warnbar{background:var(--warnbg);border-bottom:3px solid var(--warn);padding:8px 16px;font-size:.9rem}.st-incomplete{background:var(--badbg);color:var(--bad);border-style:dashed;font-weight:700}.lic-warn{color:var(--bad);font-weight:600}.state-none{background:var(--warnbg);padding:6px 10px;border-radius:6px}
.dp-consistent_mechanism_candidate{background:var(--okbg);color:var(--ok)}.dp-exploration_candidate{background:var(--accbg);color:var(--acc);border-style:dashed}
.dp-opposite_mechanism,.dp-mixed_consistent_and_opposed_actions{background:var(--badbg);color:var(--bad)}.dp-mixed_consistent_and_opposed_actions{border-style:dashed}.dp-not_relevant,.dp-no_catalogue_link_found{color:var(--mut)}.dp-insufficient_data{color:var(--mut);border-style:dashed}
.dp-source_queried_without_result{background:var(--warnbg);color:var(--warn);border-style:dotted}.dp-incomplete_or_failed_query{background:var(--badbg);color:var(--bad);border-style:double;border-width:3px;font-weight:700}
.filters{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:8px}.filters label{font-size:.78rem;color:var(--mut);display:flex;flex-direction:column;gap:2px}
select,input[type=search],button{font:inherit;padding:5px 7px;border:1px solid var(--line);border-radius:6px;background:var(--card);color:var(--fg);min-width:0;width:100%}
button{width:auto;cursor:pointer}.bar-actions{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-top:8px}
#filters{position:sticky;top:34px;z-index:4}
.item{border:1px solid var(--line);border-radius:8px;padding:8px 10px;margin:8px 0;background:var(--card)}
.item .top{display:flex;flex-wrap:wrap;gap:4px 10px;align-items:baseline}.item .nm{font-weight:600}.lvls{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:4px 10px;margin-top:6px;font-size:.84rem}
.lvls div{border-left:3px solid var(--line);padding-left:6px}.lvls .k{color:var(--mut);font-size:.74rem;display:block}
.v-documented,.v-coherent,.v-observed,.v-observed_wwox_system,.v-observed_experimental{color:var(--ok);font-weight:600}.v-observed_case_level,.v-observed_case_level_only,.v-pathway_member_only,.v-measured_null_only,.v-precedent_other_disease_only,.v-target_engagement_only,.v-safety_signal_only,.v-source_incomplete{color:var(--warn);font-weight:600}.v-opposed,.v-mixed_consistent_and_opposed{color:var(--bad);font-weight:600}.v-observed_vs_wild_type_only,.v-effect_in_wild_type_only,.v-observed_depth_unknown{color:var(--warn);font-weight:600}.v-none_found,.v-none,.v-none_in_cards,.v-none_in_record{color:var(--mut)}.v-not_evaluable,.v-direction_unresolved{color:var(--warn)}
details{margin-top:6px}summary{cursor:pointer;color:var(--acc)}.crit{display:grid;grid-template-columns:minmax(120px,max-content) 1fr;gap:3px 12px;font-size:.84rem;margin-top:6px}.crit dt{color:var(--mut)}.crit dd{margin:0;word-break:break-word}
.pager{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:8px 0}.needs{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,420px),1fr));gap:10px}
.ncard{border:1px solid var(--line);border-radius:8px;padding:10px;background:var(--card)}.ncard.explore{border-style:dashed}.ncard h3{margin-top:0;font-size:.95rem}
.kv{font-size:.84rem;margin:2px 0}.kv b{font-weight:600}ul{padding-left:20px;margin:4px 0}.sr{position:absolute;left:-9999px}
.cnt{font-weight:600}
.orig::after{content:" EN";font-size:.68em;border:1px solid var(--line);border-radius:3px;padding:0 3px;margin-left:3px;color:var(--mut);font-weight:600}.orig[lang="it"]::after{content:" IT"}.langnote{margin:6px auto;max-width:1100px;padding:0 14px}
@media (max-width:560px){body{font-size:14px}section{padding:10px 10px;margin:14px 0}#filters{position:static}.tbl{font-size:.82rem}}
"""

JS = r"""
(function(){
'use strict';
var D=JSON.parse(document.getElementById('data').textContent);
var NEEDS=D.needs,ROWS=D.rows,PAIRS=D.pairs,STR=D.strings,DISP=D.dispositions;
var LBL={documented:'headline link (intervention target)',pathway_member_only:'pathway member only (not headline)',source_incomplete:'source incomplete (not a negative)',observed_wwox_system:'result in the WWOX model',observed_vs_wild_type_only:'compared with wild type only (not a disease-model effect, not a rescue)',effect_in_wild_type_only:'effect in a wild-type or carrier arm only (not a disease-model effect)',observed_depth_unknown:'observed, reading depth unknown (not counted)',mixed_consistent_and_opposed:'consistent AND opposed actions (both listed, never summed)',observed_case_level_only:'observed in a clinical case report only',measured_null_only:'measured null only',precedent_other_disease_only:'precedent in another disease only',target_engagement_only:'enzyme or cell-free engagement only',safety_signal_only:'safety signal only',observed_experimental:'recovery, experimental WWOX system',observed_case_level:'recovery, case-level (uncontrolled report)',none_found:'queried, none found',not_evaluable:'not evaluable',coherent:'coherent',opposed:'opposed',direction_unresolved:'direction unresolved',none:'none',none_in_cards:'none in cards (not a negative)',observed:'observed',none_in_record:'none in record (not a negative)'};
function lbl(s){return LBL[s]||String(s).replace(/_/g,' ');}
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function $(id){return document.getElementById(id);}
var F={access:'',need:'',scope:'',oscope:'',track:'',goal:'',disp:'',q:''};
var page={m:0,p:0};var PS=30;
// ---- derived indexes
var needScopes=[],tracks=[],goals=[],oscopes=[],accs=[];
function uniq(a){var o={},r=[];a.forEach(function(x){if(x!=null&&!o[x]){o[x]=1;r.push(x);}});return r.sort();}
needScopes=uniq([].concat.apply([],NEEDS.map(function(n){return n.scopes;})));
tracks=uniq(NEEDS.map(function(n){return n.track;}));goals=uniq(NEEDS.map(function(n){return n.goal;}));
accs=uniq([].concat.apply([],ROWS.map(function(r){return r.acc;})));
PAIRS.forEach(function(p){var s={};if(p.l3)Object.keys(p.l3[2]).forEach(function(k){s[k]=1;});if(p.l4)Object.keys(p.l4[2]).forEach(function(k){s[k]=1;});p._os=Object.keys(s);
 var r=ROWS[p.r],n=NEEDS[p.n];
 p._q=(r.name+' '+r.id+' '+n.id+' '+n.label+' '+r.cards.map(function(c){return c.id;}).join(' ')+' '+(p.l1?p.l1[2].join(' '):'')+' '+n.hyps.join(' ')+' '+r.acc.join(' ')).toLowerCase();});
oscopes=uniq([].concat.apply([],PAIRS.map(function(p){return p._os;})));
function opt(sel,vals,all){sel.innerHTML='<option value="">'+all+'</option>'+vals.map(function(v){return '<option value="'+esc(v)+'">'+esc(v)+'</option>';}).join('');}
opt($('f-access'),accs,'any access category');
opt($('f-need'),NEEDS.map(function(n){return n.id;}),'any need');
opt($('f-scope'),needScopes,'any need evidence scope');
opt($('f-oscope'),oscopes,'any observation scope (L3/L4)');
opt($('f-track'),tracks,'any Track');opt($('f-goal'),goals,'any recovery goal');
opt($('f-disp'),DISP.map(function(d){return d.id;}),'any disposition');
// ---- predicates
function needOk(n){return (!F.need||n.id===F.need)&&(!F.scope||n.scopes.indexOf(F.scope)>=0)&&(!F.track||n.track===F.track)&&(!F.goal||n.goal===F.goal);}
function pairOk(p){var n=NEEDS[p.n],r=ROWS[p.r];if(!needOk(n))return false;
 if(F.access&&r.acc.indexOf(F.access)<0)return false;
 if(F.oscope&&p._os.indexOf(F.oscope)<0)return false;
 if(F.disp&&!(p.p&&DISP[p.p.d].id===F.disp))return false;
 if(F.q){var t=F.q.toLowerCase().split(/\s+/);for(var i=0;i<t.length;i++)if(t[i]&&p._q.indexOf(t[i])<0)return false;}
 return true;}
// ---- rendering helpers
function lv(k,v,extra){return '<div><span class="k">'+k+'</span><span class="v-'+esc(v)+'">'+esc(lbl(v))+'</span>'+(extra?' <span class="mut">'+extra+'</span>':'')+'</div>';}
function signs(o){var k=Object.keys(o||{});return k.length?' signs: '+k.map(function(a){return esc(a.replace(/^signs_/,'').replace(/_/g,' '))+' '+esc(JSON.stringify(o[a]));}).join('; '):'';}
function scopes(o){var k=Object.keys(o||{});return k.length?k.map(function(s){return esc(s)+' x'+o[s];}).join(', '):'';}
function cardLinks(cs){return cs.map(function(c){return c.path?'<a href="'+esc(c.path)+'">'+esc(c.id)+'</a>':esc(c.id)+' (file not found)';}).join(', ');}
function pairHtml(p,withCrit){
 var r=ROWS[p.r],n=NEEDS[p.n],h='';
 h+='<div class="item" data-row="'+esc(r.id)+'" data-need="'+esc(n.id)+'"><div class="top"><span class="nm">'+esc(r.name)+'</span>';
 h+='<span class="mut">'+esc(r.kind.replace(/_/g,' '))+(r.rec?' - '+r.rec+' record'+(r.rec>1?'s':''):'')+'</span>';
 if(r.acc.length)h+=r.acc.map(function(a){return '<span class="chip">'+esc(a)+'</span>';}).join('');
 h+='<span class="mut">-> '+esc(n.id)+' ('+esc(n.dir)+(n.explore?', exploration':'')+')</span>';
 if(p.p){var d=DISP[p.p.d].id;h+='<span class="dp dp-'+esc(d)+'">'+esc(d.replace(/_/g,' '))+'</span>';}else h+='<span class="chip">matrix only (not prioritised)</span>';
 h+='</div>';
 var l1=p.l1,l2=p.l2,l3=p.l3,l4=p.l4;
 h+='<div class="lvls">'+lv('L1 headline link',l1[0],(l1[1]!=null?l1[1]+' assoc.; '+esc((l1[2]||[]).join(', ')):'')+((l1[6]&&l1[6].length)?' pathway members listed apart: '+esc(l1[6].join(', ')):'')+(l1[7]?' [DGIdb export is stale: absence is not a negative]':''))+lv('L2 mechanistic coherence',l2[0],l2[1]!=null?(l2[1]+' consistent, '+l2[2]+' opposed, '+l2[3]+' unresolved'):'')+lv('L3 observed effect',l3[0],scopes(l3[2])+signs(l3[6]))+lv('L4 recovery in a WWOX system',l4[0],scopes(l4[2]))+'</div>';
 if(p.x)h+='<div class="mut">exploration: this need\'s direction is uncertain; L2 not evaluable.</div>';
 if(withCrit&&p.p)h+='<details data-crit="1"><summary>reasons, criteria, links</summary><div class="dd"></div></details>';
 h+='</div>';return h;}
function critHtml(p){
 var r=ROWS[p.r],n=NEEDS[p.n],c=p.p.cr,h='<p>'+esc(STR[p.p.w])+'</p><dl class="crit">';
 function row(k,v){h+='<dt>'+k+'</dt><dd>'+v+'</dd>';}
 row('WWOX relevance',esc(c.wwox[0])+' WWOX-system observation(s) in the need; need scopes: '+esc(c.wwox[1].join(', ')||'none')+'; intervention assertion scopes: '+(scopes(c.wwox[2])||'none'));
 row('Direction / mechanism','L2 '+esc(lbl(c.dir[0]))+'; sources: '+esc(c.dir[1].join(', ')||'none')+'; targets: '+esc(c.dir[2].join(', ')||'none'));
 row('Evidence quality and independence',esc(c.evq[0])+' pertinent assertion(s) on '+esc(c.evq[1])+' distinct paper(s)'+(c.evq[3]?' ('+esc(c.evq[3])+' naming no paper)':'')+'; reading depth of every assertion in the card(s), one count per assertion and not per paper or per read: '+(scopes(c.evq[2])||'none')+'. Shared sources are not independent confirmations; author overlap is not counted, so these papers may still come from one laboratory.');
 row('Counter-evidence',esc(c.ctr[0])+' measured-null assertion(s) for this intervention; '+esc(c.ctr[1])+' counter-evidence item(s) on the need (text in the need panel)');
 if(p.l2&&p.l2[4]&&p.l2[4].length)row('Certainty qualifiers of the role rows',esc(p.l2[4].map(function(i){return STR[i];}).join(' | ')));
 if(p.l3&&p.l3[7])row('Enzyme or cell-free assays (not readouts)',esc(p.l3[7]));
 row('Potency and assay context',esc(c.pot));
 row('Transferability (a stated distance, not a score)','scopes: '+esc(c.tra[0].join(', ')||'none')+'; species: '+esc(c.tra[1].join(', ')||'none')+'; target system: WWOX-DEE reference genotype class');
 row('Pharmacology / safety info',esc(c.pha[0])+'; status: '+esc(c.pha[1].join(', ')||'none'));
 row('Discriminating experiment named',c.exp[0]?'yes: '+esc(c.exp[1].join(' | ')):'no');
 row('Next deepening',p.p.nd.length?'<ul>'+p.p.nd.map(function(i){return '<li>'+esc(STR[i])+'</li>';}).join('')+'</ul>':'none listed');
 row('Cards',r.cards.length?cardLinks(r.cards)+' ('+esc(r.cards.map(function(c){return c.att;}).join(', '))+')':'no card attached');
 row('Hypothesis ids (of the need)',esc(n.hyps.join(', ')||'none'));
 row('Need record',esc(n.id)+' in <code>needs/needs.json</code>; map: '+esc(n.map.join(', ')||'none')+'; registry: '+esc(n.reg.join(', ')||'none'));
 if(p.l3&&p.l3[1].length)row('L3 assertion ids',esc(p.l3[1].join(', '))+(p.l3[4]?' ('+p.l3[4]+' measured null)':''));
 if(p.l4&&p.l4[1].length)row('L4 assertion ids',esc(p.l4[1].join(', ')));
 if(p.p.dup)row('Possible duplicates',esc(p.p.dup)+' name twin family/families, not merged');
 return h+'</dl>';}
function pager(id,total,key,cb){var pages=Math.max(1,Math.ceil(total/PS));if(page[key]>=pages)page[key]=pages-1;
 var el=$(id);el.innerHTML='<button data-d="-1"'+(page[key]<=0?' disabled':'')+'>previous</button><span>page '+(page[key]+1)+' of '+pages+'</span><button data-d="1"'+(page[key]>=pages-1?' disabled':'')+'>next</button>';
 Array.prototype.forEach.call(el.querySelectorAll('button'),function(b){b.onclick=function(){page[key]+=+b.dataset.d;cb();};});}
// ---- views
var cur=[];var OPENALL=false;
function renderPairs(){
 cur=PAIRS.filter(pairOk);var pr=cur.filter(function(p){return p.p;});
 $('cnt-pairs').textContent=cur.length;$('cnt-prio').textContent=pr.length;$('cnt-pairs-of').textContent=PAIRS.length;$('cnt-prio-of').textContent=PAIRS.filter(function(p){return p.p;}).length;
 var lc={};['l1','l2','l3','l4'].forEach(function(k){lc[k]={};});cur.forEach(function(p){['l1','l2','l3','l4'].forEach(function(k){var s=p[k][0];lc[k][s]=(lc[k][s]||0)+1;});});
 $('lvl-now').innerHTML=['l1','l2','l3','l4'].map(function(k){return '<span class="chip"><b>'+k.toUpperCase()+'</b> '+Object.keys(lc[k]).sort().map(function(s){return esc(lbl(s))+': '+lc[k][s];}).join('; ')+'</span>';}).join(' ');
 var dc={};cur.forEach(function(p){var d=p.p?DISP[p.p.d].id:'(matrix only)';dc[d]=(dc[d]||0)+1;});
 $('disp-now').innerHTML=DISP.map(function(d){return '<span class="dp dp-'+esc(d.id)+'" data-dn="'+esc(d.id)+'">'+esc(d.id.replace(/_/g,' '))+': '+(dc[d.id]||0)+'</span>';}).join(' ')+' <span class="chip">matrix only: '+(dc['(matrix only)']||0)+'</span>';
 drawMatrix();drawPrio(pr);drawNeeds();}
function drawMatrix(){var tot=cur.length;pager('pg-m',tot,'m',drawMatrix);var s=page.m*PS,sl=cur.slice(s,s+PS);
 $('matrix-list').innerHTML=sl.length?sl.map(function(p){return pairHtml(p,false);}).join(''):'<p class="state-none">No pair matches these filters (a filter result, not a finding about the compounds).</p>';}
var prCur=[];
function drawPrio(pr){prCur=pr;pager('pg-p',pr.length,'p',function(){drawPrio(prCur);});var s=page.p*PS,sl=pr.slice(s,s+PS);var box=$('prio-list');
 box.innerHTML=sl.length?sl.map(function(p){return pairHtml(p,true);}).join(''):'<p class="state-none">No prioritised pair matches these filters.</p>';
 var ds=box.querySelectorAll('details[data-crit]');Array.prototype.forEach.call(ds,function(d,i){d.addEventListener('toggle',function(){var t=d.querySelector('.dd');if(d.open&&!t.innerHTML)t.innerHTML=critHtml(sl[i]);});});}
function lvlChips(n){var h='';['L1_documented_link','L2_mechanistic_coherence','L3_observed_effect','L4_observed_recovery_in_wwox_system'].forEach(function(L){var o=n.levels[L];h+='<div class="kv"><b>'+L.slice(0,2)+'</b> '+(Object.keys(o).length?Object.keys(o).map(function(s){return '<span class="chip v-'+esc(s)+'">'+esc(lbl(s))+': '+o[s]+'</span>';}).join(''):'<span class="chip">no cells</span>')+'</div>';});return h;}
function drawNeeds(){var ns=NEEDS.filter(needOk);$('cnt-needs').textContent=ns.length;
 $('needs-list').innerHTML=ns.map(function(n){var ni=NEEDS.indexOf(n),np=cur.filter(function(p){return p.n===ni;}).length;
  return '<div class="ncard'+(n.explore?' explore':'')+'" data-need="'+esc(n.id)+'"><h3>'+esc(n.id)+'</h3><div>'+esc(n.label)+'</div>'
  +'<div class="kv"><b>Desired direction:</b> '+esc(n.dir)+(n.explore?' <span class="dp dp-exploration_candidate">uncertain: exploration</span>':'')+' on '+esc(n.dir_on)+' <span class="mut">('+esc(n.dir_cert)+')</span></div>'
  +'<div class="kv"><b>Track</b> '+esc(n.track)+' - <b>goal</b> '+esc(n.goal)+'</div>'
  +'<div class="kv"><b>Evidence scopes:</b> '+n.scopes.map(function(s){return '<span class="chip">'+esc(s)+'</span>';}).join('')+'</div>'
  +'<div class="kv"><b>Headline link (intervention targets):</b> '+n.fam_headline+' families ('+n.rec_headline+' records), '+n.link_targets+' link target(s); not additive across needs</div>'
  +(n.fam_incl_pm!=null?'<div class="kv"><b>Incl. pathway members:</b> '+n.fam_incl_pm+' families ('+n.rec_incl_pm+' records)</div>':'')
  +'<div class="kv"><b>By target kind (records / families):</b> '+(Object.keys(n.by_kind).map(function(k){return '<span class="chip">'+esc(k.replace(/_/g,' '))+': '+n.by_kind[k].records+' / '+n.by_kind[k].families+'</span>';}).join('')||'none')+'</div>'
  +(Object.keys(n.excluded_by_reason).length?'<div class="kv"><b>Excluded from counts:</b> '+esc(JSON.stringify(n.excluded_by_reason))+'</div>':'')
  +'<div class="kv"><b>Levels (cells, never summed):</b></div>'+lvlChips(n)
  +'<div class="kv"><b>Pairs here:</b> '+n.n_pairs+' in the matrix, '+n.n_prio+' prioritised; '+np+' match the current filters</div>'
  +'<div class="kv"><b>Gaps:</b></div><ul>'+n.gaps.map(function(g){return '<li>'+esc(g)+'</li>';}).join('')+'</ul>'
  +'<details><summary>sources, counter-evidence ('+n.counter.length+'), not measured ('+n.inferred.length+')</summary>'
  +'<div class="kv"><b>Cards:</b> '+(n.cards.length?cardLinks(n.cards):'none')+'</div><div class="kv"><b>Hypothesis ids:</b> '+esc(n.hyps.join(', ')||'none')+'</div>'
  +'<div class="kv"><b>Map records:</b> '+esc(n.map.join(', ')||'none')+' <b>Registry:</b> '+esc(n.reg.join(', ')||'none')+' <b>Papers (registry ids):</b> '+esc([].concat.apply([],n.papers).join(', ')||'none')+'</div>'
  +'<div class="kv"><b>Targets:</b> '+esc(n.targets.map(function(t){return t[0]+' ('+t[1]+')';}).join(', ')||'none')+'</div>'
  +'<div class="kv"><b>Counter-evidence:</b></div>'+(n.counter.length?'<ul>'+n.counter.map(function(c){return '<li>'+esc(c)+'</li>';}).join('')+'</ul>':'<p class="mut">none recorded</p>')
  +'<div class="kv"><b>Not measured (inferred, do not assume):</b></div>'+(n.inferred.length?'<ul>'+n.inferred.map(function(c){return '<li>'+esc(c)+'</li>';}).join('')+'</ul>':'<p class="mut">none recorded</p>')
  +'<div class="kv"><b>Do not assume:</b> '+esc(n.dir_dna)+'</div></details>'
  +'<div class="bar-actions"><button data-pick="'+esc(n.id)+'">show this need\'s pairs</button></div></div>';}).join('')||'<p class="state-none">No need matches these filters.</p>';
 Array.prototype.forEach.call(document.querySelectorAll('[data-pick]'),function(b){b.onclick=function(){F.need=b.dataset.pick;sync();apply();location.hash='#matrix';};});}
// ---- filter state <-> controls <-> URL hash
var IDS={access:'f-access',need:'f-need',scope:'f-scope',oscope:'f-oscope',track:'f-track',goal:'f-goal',disp:'f-disp',q:'f-q'};
function sync(){Object.keys(IDS).forEach(function(k){$(IDS[k]).value=F[k];});}
function apply(){page.m=0;page.p=0;renderPairs();}
function fromHash(){var h=decodeURIComponent(location.hash||'');var m=h.match(/^#f=(.*)$/);if(!m)return;m[1].split('&').forEach(function(kv){var i=kv.indexOf(':');if(i>0){var k=kv.slice(0,i);if(k in F)F[k]=kv.slice(i+1);else if(k==='openall')OPENALL=true;}});}
Object.keys(IDS).forEach(function(k){$(IDS[k]).addEventListener(k==='q'?'input':'change',function(){F[k]=this.value;apply();});});
$('f-reset').onclick=function(){Object.keys(F).forEach(function(k){F[k]='';});sync();apply();};
window.addEventListener('hashchange',function(){fromHash();sync();apply();});
fromHash();sync();renderPairs();
if(OPENALL)Array.prototype.forEach.call(document.querySelectorAll('#prio-list details'),function(d){d.open=true;});
document.body.setAttribute('data-ready','1');
})();
"""

TEMPLATE = """<!doctype html>
<html lang="__LANG__"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>__ROBOTS__
<style>__CSS__</style></head><body __EDITION__>
<a class="skip" href="#main">__SKIP__</a>
<header><div class="in"><div class="hdr-top"><p class="brand"><span class="brand-name">__BRAND__</span><span class="brand-ctx">__BRAND_CTX__</span><span class="brand-state" title="__BRAND_STATE_T__">__BRAND_STATE__</span></p></div><h1>__H1__</h1>
<p class="lead hero-lead">__LEAD__</p><p class="hero-go">__ENTRY__</p><p class="gen-note">__GENNOTE__</p></div></header>__LANGNOTE__
__BANNER__<nav aria-label="__NAVLABEL__"><div class="in navmain"><a href="#investigations">__NP_PRI__</a><a href="#threads">__NP_BIO__</a><a href="#navigate">__NP_CMP__</a><a href="#compare">__NP_EVI__</a><details class="navall"><summary>__NP_ALL__</summary><div class="navall-in"><a href="#overview">__N_OV__</a><a href="#start">__N_QK__</a><a href="#explore">__N_XP__</a><a href="#funnel-it20">__N_FU__</a><a href="#ranking">__N_RK__</a><a href="#threads">__N_TH__</a><a href="#chains">__N_EG__</a><a href="#charts">__N_CH__</a><a href="#selection">__N_SE__</a><a href="#hypotheses">__N_HY__</a><a href="#predictive">__N_PR2__</a><a href="#navigate">__N_NAV__</a><a href="#candidates">__N_CA__</a><a href="#priorities-cur">__N_PR__</a><a href="#compare">__N_CP__</a><a href="#technical">__N_TD__</a></div></details></div></nav>
<main id="main">
__CURATED__
<details id="technical" class="techwrap"><summary class="techsum">__TD_SUM__</summary>
<p class="mut technote">__TD_NOTE__</p>__TDLANG__
<section id="funnel"><h2>__SEC_FUNNEL__</h2>__FUNNEL__</section>
<section id="access"><h2>__SEC_ACCESS__</h2>__ACCESS__</section>
<section id="filters"><h2>__SEC_FILTERS__ <span class="mut">(__SEC_FILTERS_NOTE__; shareable through the URL hash, for example <code>#f=disp:exploration_candidate&amp;need:NEED-ISR-ATTENUATION</code>)</span></h2>
<div class="filters">
<label>Access category<select id="f-access"></select></label><label>Need<select id="f-need"></select></label>
<label>Need evidence scope<select id="f-scope"></select></label><label>Observation scope (L3/L4)<select id="f-oscope"></select></label>
<label>Track<select id="f-track"></select></label><label>Recovery goal<select id="f-goal"></select></label>
<label>Disposition<select id="f-disp"></select></label><label>Text search<input type="search" id="f-q" placeholder="name, id, target, card, hypothesis"></label></div>
<div class="bar-actions"><button id="f-reset">reset filters</button><span><span class="cnt" id="cnt-pairs">0</span> of <span id="cnt-pairs-of">0</span> pairs match; <span class="cnt" id="cnt-prio">0</span> of <span id="cnt-prio-of">0</span> prioritised; <span class="cnt" id="cnt-needs">0</span> needs shown</span></div>
<div class="chips" id="lvl-now" aria-live="polite"></div><div class="chips" id="disp-now"></div></section>
<section id="needs"><h2>__SEC_NEEDS__</h2>
<p class="mut">A need is a place where the record observed something and an intervention could be aimed. Needs whose direction is <i>uncertain</i> are exploration only: L2 is not evaluable there. Level counts are cells (family, need) and are never summed across levels or needs.</p>
<div class="needs" id="needs-list"></div></section>
<section id="matrix"><h2>__SEC_MATRIX__</h2>
<p class="mut">Pair unit: __PAIRUNIT__. Four levels are shown side by side and never summed or scored. Scope is shown on L3 and L4.</p>
__LEVELS__
<div class="pager" id="pg-m"></div><div id="matrix-list"></div></section>
<section id="priorities"><h2>__SEC_PRIO__</h2>
__DISPOSITIONS__
<div class="note">Dispositions are distinct: <b>source queried without result</b> (the sources were asked and returned no row for the record), <b>incomplete or failed query</b> (a source was not in state OK; this is never a negative) and <b>not relevant / no catalogue link found</b> and <b>insufficient data</b> (a decision from the data that exist) are different statements and are not merged.</div>
<div class="pager" id="pg-p"></div><div id="prio-list"></div></section>
<section id="leads"><h2>__SEC_LEADS__</h2>__LEADS__</section>
<section id="limits"><h2>__SEC_LIMITS__</h2>__LIMITS__</section>
<section id="tech-versions"><h2>__SEC_TECH__</h2>__TECH__</section>
</details>
</main>
<footer id="attribution" aria-label="__SEC_FOOTER__">__FOOTER__</footer>
<div id="export-area" aria-live="polite"></div>
<script id="data" type="application/json">__DATA__</script>
<script>__JS__</script>
<script>__CJS__</script>
</body></html>
"""


def read_asset(dr: Path, name: str) -> str:
    p = dr / "view/assets" / name
    if not p.exists():
        raise SystemExit(f"missing view asset {p}")
    return p.read_text(encoding="utf-8")


def fmt_it(n) -> str:
    return f"{n:,}".replace(",", ".") if isinstance(n, int) else str(n)


def pct_it(p) -> str:
    return f"{p}".replace(".", ",") + "%"


def numit(key: str, value) -> str:
    """Headline number in Italian digit grouping; data-v keeps the raw value so a test can compare it with the source JSON."""
    return f'<b class="num" data-k="{E(key)}" data-v="{E(str(value))}">{E(fmt_it(value))}</b>'


def pos_chip(pid: str, n: int | None = None, long: bool = False) -> str:
    """Letter chip: the letter, its meaning in words and a border style carry the sense; the colour never does alone."""
    p = POS_IT[pid]
    lab = pid + (" " + p["short"] if long else "")
    return f'<span class="grp {pid.lower()}" title="{E(p["label"])}">{E(lab)}' + (f' ×{n}' if n else "") + '</span>'


def scope_chip(code: str, n: int | None = None) -> str:
    g = next((x[2] for x in SCOPES if x[0] == code), "?")
    return f'<span class="sc s-{E(code)}"><span class="gl" aria-hidden="true">{E(g)}</span>{E(SCOPE_IT.get(code, code))}' + (f' ×{n}' if n else "") + '</span>'


STATE_IT = {"stale_export": "export not up to date", "ok": "ok", "failed": "query failed", "incomplete": "incomplete", "stale": "data not up to date", "truncated": "partial", "not_fetched": "not retrieved", "other": "unrecognised state"}


def state_label_it(x: dict) -> str:
    """Plain Italian for a source state; the raw code stays in the technical table."""
    return STATE_IT["stale_export"] if "EXPORT" in str(x["status"]).upper() and x["state_class"] == "stale" else STATE_IT.get(x["state_class"], STATE_IT["other"])


def render_banner(P: dict) -> str:
    """One compact line: the source states stay visible; versions, details and the state table live in the technical drill-down."""
    bad = [x for x in P["tech"]["sources"] if x["state_class"] != "ok"]
    if not bad:
        return ""
    U = UI_IT
    chips = " ".join(f'<span class="st st-{x["state_class"]}" data-banner="{E(x["id"])}">{E(x["name"].split(" (")[0])}: {E(state_label_it(x))}</span>' for x in bad)
    return (f'<div class="warnbar" id="source-banner" role="note"><b>{E(U["source_limited"])}:</b> {chips} <a href="#technical">{E(U["see_tech"])}</a>. <span class="btail">{E(U["source_limited_tail"])}</span></div>')


def thread_view(cur: dict, t: dict) -> dict:
    """Everything one thread card shows, computed from the payload (no rule is applied here: positions are read, never assigned)."""
    needs = [n for n in cur["needs"] if n["id"] in t["needs"]]
    links = [(c, nid, c["links"][nid]) for c in cur["cands"] for nid in t["needs"] if nid in c["links"]]
    by_card: dict[str, list[str]] = {}
    for c, nid, l in links:
        by_card.setdefault(c["id"], []).append(l["group"])
    cmap = {c["id"]: c for c in cur["cands"]}
    ev = Counter(o["scope"] for n in needs for o in n["obs"])
    return {"needs": needs, "links": links, "by_card": by_card, "cmap": cmap, "ev": ev,
            "pos": Counter(l["group"] for _, _, l in links),
            "n_no_wwox": sum(1 for n in needs if n["n_wwox_obs"] == 0), "n_no_l4": sum(1 for n in needs if n["no_l4"]),
            "n_links_wwox": sum(1 for _, _, l in links if l["result"] != "none"),
            "deep": sum(1 for n in needs if n["goal"] == "deep_recovery"), "partial": sum(1 for n in needs if n["goal"] == "partial_benefit"),
            "tracks": Counter(n["track"] or "none" for n in needs)}


PATHWAY_SHORT = {
    "WWOX restoration": "WWOX protein",
    "Stress signalling and metabolism": "Stress & metabolism",
    "Network excitability": "Network excitability",
    "Symptom-level": "Symptoms",
    "Development and glia": "Development & glia",
    "Signalling": "Cell signalling",
}


def pathway_anchor(thread: dict) -> str:
    return "pathway-" + re.sub(r"[^a-z0-9]+", "-", thread["id"].lower()).strip("-")


def render_pathway_graph(thread: dict, needs: list[dict]) -> str:
    from urllib.parse import quote

    nodes = "".join(
        f'<li><a href="#x=need:{quote(n["id"])}">{E(NEED_IT.get(n["id"], n["id"]))}</a></li>'
        for n in needs
    )
    return (f'<figure class="pathway-graph" aria-label="{E(thread["name"])} research map">'
            f'<div class="pathway-hub">{E(PATHWAY_SHORT.get(thread["id"], thread["name"]))}</div>'
            f'<ul class="pathway-nodes" aria-label="Research questions">{nodes}</ul>'
            '<figcaption>Connected research questions. Links open the evidence for each question.</figcaption></figure>')


def render_pathway_nav(threads: list[dict]) -> str:
    links = "".join(f'<a href="#{pathway_anchor(t)}">{E(PATHWAY_SHORT.get(t["id"], t["name"]))}</a>' for t in threads)
    return f'<nav class="pathway-jump" aria-label="Research pathways">{links}<a href="#gene-therapy">Gene therapy</a></nav>'


def render_gene_therapy() -> str:
    return (
        '<aside class="gene-program" id="gene-therapy" aria-labelledby="h-gene-therapy">'
        '<h2 id="h-gene-therapy">Gene therapy research</h2>'
        '<p>WWOX gene therapy is a separate research programme. The WWOX Foundation shares updates on its progress toward clinical evaluation. '
        'LEGEND studies existing medicines and other interventions as possible bridges while the gene therapy programme advances toward a trial.</p>'
        f'<a href="{WWOX_FOUNDATION_RESEARCH_URL}">Gene therapy updates from the WWOX Foundation</a></aside>'
    )


def report_links(P: dict, inv_id: str | None) -> str:
    reports = P.get("pdf_reports", {}).get(inv_id, [])
    return "".join(f'<a class="study-pdf" href="reports/{E(slug)}.pdf" download>{E(title)} · PDF</a>' for slug, title in reports)


def render_overview(P: dict) -> str:
    """First screen, server-rendered from the payload so that it reads without JavaScript. All orientation text comes from UI_IT."""
    cur = P["cur"]
    meta, cands, needs = cur["meta"], cur["cands"], cur["needs"]
    U = UI_IT
    from urllib.parse import quote
    n_pos = Counter(l["group"] for c in cands for l in c["links"].values())   # need-level links per position; a card is never given one position

    def tile(key, val, unit, desc):
        return f'<div class="tile"><span class="big">{numit(key, val)}</span><span class="u">{E(unit)}</span><span class="d">{E(desc)}</span></div>'
    tiles = "".join([tile("cur.needs", len(needs), U["unit_needs"], U["d_needs"]), tile("cur.threads", len(cur["threads"]), U["unit_threads"], U["d_threads"]),
                     tile("cur.cards", len(cands), U["unit_cards"], U["d_cards"]), tile("cur.abstentions", meta["n_abstentions"], U["unit_abst"], U["d_abst"])])
    fam = {"F": ("fam_F", "fam_F_txt"), "C": ("fam_C", "fam_C_txt"), "P": ("fam_P", "fam_P_txt")}
    legend = "".join(f'<span class="lg lg-{k.lower()}"><span class="grp {k.lower()}1" title="{E(U[b])}">{k}</span> <b>{E(U[a])}</b></span>' for k, (a, b) in fam.items())
    legend_all = "".join(f'<li>{pos_chip(g["id"])} <b>{E(POS_IT[g["id"]]["short"])}.</b> <span class="mini">{E(POS_IT[g["id"]]["plain"])}</span></li>' for g in GROUPS)
    gtxt = {"deep_recovery": ("deep", U["goal_deep"], U["goal_deep_long"]), "partial_benefit": ("partial", U["goal_partial"], U["goal_partial_long"])}
    panels = []
    for g, (cls, title, long_) in gtxt.items():
        cs = [c for c in cands if c["goal"] == g]
        ns = [n for n in needs if n["goal"] == g]
        tr = Counter(c["track"] or "none" for c in cs)
        lk = Counter(l["group"][0] for c in cands for nid, l in c["links"].items() if NM_GOAL(needs, nid) == g)   # by the goal of the NEED: every link is counted once, none is dropped
        panels.append(
            f'<div class="goal {cls}" data-goal="{g}"><h3>{E(title)}</h3><p class="mini">{E(long_)}</p>'
            f'<div class="kv"><b>{E(U["needs_with_aim"])}:</b> {numit("cur.goal." + g + ".needs", len(ns))}</div>'
            f'<div class="kv"><b>{E(U["cards_with_aim"])}:</b> {numit("cur.goal." + g + ".cards", len(cs))} ({E(U["of_which_abst"].format(n=sum(1 for c in cs if c["abstention"])))})</div>'
            f'<div class="kv"><b>{E(U["track_field"])}:</b> ' + "; ".join(f'Track {E(k)}: {v}' if k != "none" else f'{E(U["track_none"])}: {v}' for k, v in sorted(tr.items())) + '</div>'
            f'<div class="kv"><b>{E(U["goal_links"])}:</b> ' + " ".join(f'<span class="grp {k.lower()}1">{k}</span> ×{lk[k]}' for k in "FCP" if lk[k]) + f' <span class="mini mut">({sum(lk.values())})</span></div></div>')
    n_cross = sum(1 for c in cands if c["goal"] for nid in c["links"] if NM_GOAL(needs, nid) and NM_GOAL(needs, nid) != c["goal"])
    n_links = sum(len(c["links"]) for c in cands)
    cards = []
    public = P["source"] == "shareable"
    for t in cur["threads"]:
        v = thread_view(cur, t)
        nm, tx = THREAD_IT.get(t["id"], (t["name"], t["text"]))
        graph_needs = v["needs"]
        if public and t["id"] == "WWOX restoration":
            nm = PATHWAY_SHORT[t["id"]]
            tx = "Research on existing compounds that might increase the amount or function of WWOX protein."
            graph_needs = [n for n in graph_needs if n["id"] != "NEED-WWOX-GENE-ADDITION"]
        cn = sorted(v["by_card"], key=lambda i: v["cmap"][i]["short"].lower())
        chips = "".join(f'<a class="cc" href="#cand-{E(i)}" data-open="{E(i)}">{E(v["cmap"][i]["short"])} ' + "".join(pos_chip(g) for g in sorted(set(v["by_card"][i]))) + '</a>' for i in cn[:6])
        more = f'<span class="mini mut"> +{len(cn) - 6} {E(U["th_more"])}</span>' if len(cn) > 6 else ""
        miss = []
        for i in cn:
            c = v["cmap"][i]
            if c.get("missing") and len(miss) < 3:
                miss.append(f'<li><b>{E(c["short"])}:</b> {E(clip(c["missing"], 170))}</li>')
        cards.append(
            f'<article class="thread" id="{pathway_anchor(t)}" data-thread="{E(t["id"])}"><h3>{E(nm)}</h3>'
            + (render_pathway_graph(t, graph_needs) if public else "") + f'<p class="tx">{E(tx)}</p>'
            f'<p class="dim"><b>{E(U["th_aim"])}:</b> {v["deep"]} {E(U["th_needs_n"])} {E(U["th_deep"])} · {v["partial"]} {E(U["th_needs_n"])} {E(U["th_partial"])} · '
            + " · ".join(f'Track {E(k)} {n}' for k, n in sorted(v["tracks"].items()) if k != "none") + '</p>'
            f'<div class="row"><span class="lab">{E(U["th_cands"])}</span>' + (chips + more if chips else f'<span class="mut">{E(U["th_cands_none"])}</span>') + '</div>'
            f'<div class="row"><span class="lab">{E(U["th_why"])}</span>' + (" ".join(pos_chip(k, n) for k, n in sorted(v["pos"].items())) or f'<span class="mut">{E(U["th_cands_none"])}</span>') + '</div>'
            f'<div class="row"><span class="lab">{E(U["th_evid"])}</span>' + ("".join(scope_chip(k, n) for k, n in sorted(v["ev"].items(), key=lambda kv: (-kv[1], kv[0]))) or f'<span class="mut">{E(U["th_evid_none"])}</span>') + f'<span class="mini mut"> {E(U["th_obs_note"])}</span></div>'
            f'<div class="row gap"><span class="lab">{E(U["th_gap"])}</span><ul class="mini"><li>{v["n_no_wwox"]} / {len(v["needs"])} {E(U["th_gap_wwox"])}</li><li>{v["n_no_l4"]} / {len(v["needs"])} {E(U["th_gap_l4"])}</li></ul>'
            + (f'<details class="inl"><summary>{E(U["th_gap_card"])}</summary><ul class="mini">{"".join(miss)}</ul></details>' if miss else '') + '</div>'
            f'<a class="go" href="#c=thread:{quote(t["id"])}">{E(U["th_explore"])}</a></article>')
    dd = meta["data_date"]
    srcnote = U["src_share" if P["source"] == "shareable" else "src_full"]
    META_LINE = (f'<p class="meta-line"><b>{E(U["data_date"])}:</b> <span data-k="meta.data_date" data-v="{E(str(dd))}">{E(str(dd))}</span> · <b>{E(U["bf_needs_rec"])}</b> <span data-k="meta.needs_built_on" data-v="{E(str(meta["needs_built_on"]))}">{E(str(meta["needs_built_on"]))}</span> · <b>{E(U["bf_cat_build"])}</b> <span data-k="meta.catalogue_generated" data-v="{E(str(meta["catalogue_generated"]))}">{E(str(meta["catalogue_generated"]))}</span> · <b>{E(U["perimeter"])}:</b> {E(U["perimeter_txt"])} · {E(srcnote)}</p>')
    return (
        f'<section id="overview" aria-label="{E(U["ov_h"])}">'
        + (f'<p class="mini mut langnote" id="langnote">{E(U["lang_note"])}</p>' if (P["source"] == "shareable" and CUR["lang"] != "en") else "")
        + render_investigations(P)
        + render_quick(P) +
        f'<details class="inl howto"><summary>{E(U["qk_more"])}</summary><p class="mini">{E(U["need_gloss"])}</p><div class="legendrow" role="group" aria-label="{E(U["legend_h"])}"><b>{E(U["legend_h"])}:</b> {legend}</div>' + META_LINE + f'<div class="twocol"><div class="how"><h3>{E(U["how_h"])}</h3><ol><li>{E(U["how_1"])}</li><li>{E(U["how_2"])}</li><li>{E(U["how_3"])}</li><li>{E(U["how_4"])}</li></ol><p class="mini">{E(U["warn_3"])}</p></div>'
        f'<div class="legendbox"><p class="mini mut">{E(U["legend_note"])}</p><ul class="poslist">{legend_all}</ul></div></div></details>'
        f'<h3 id="threads">{E(U["th_h"])}</h3><p class="mini mut">{E(U["th_note"])}</p><div class="threads">' + "".join(cards) + '</div>'
        f'<h3>{E(U["goals_h"])}</h3><p class="mini mut">{E(U["goals_note"])} {E(U["goal_cross"].format(total=n_links, cross=n_cross))}</p><div class="goals">' + "".join(panels) + '</div>'
        f'<h3>{E(U["facts_h"])}</h3><div class="tiles">' + tiles + f'</div><p class="mini mut">{E(U["unit_note"])}</p></section>')


# ------------------------------------------------------------------ IT6 P13: server-rendered evidence graph (inline SVG) and work order
EG_COLW, EG_PITCH, EG_PADX, EG_HEADH, EG_LINEH, EG_PADY, EG_GAP, EG_CHARS = 172, 196, 8, 30, 15, 6, 14, 24


def _wrap(text: str, width: int) -> list[str]:
    return textwrap.wrap(str(text), width=width, break_long_words=True, break_on_hyphens=False) or [""]


def layout_chain(ch: dict) -> dict:
    """Pure geometry of one chain: boxes per node (x, y, w, h, text lines), the width and the height. Deterministic; columns are vertically centred on the tallest one."""
    U = UI_IT
    cols: dict[str, list[dict]] = {c: [] for c in GRAPH_COLUMNS}
    for n in ch["nodes"]:
        lines = _wrap(n["label"], EG_CHARS)
        tag = U.get("eg_scope_" + n["scope"], "")
        if n["unresolved"]:
            tag = (U["eg_unres"] + (" · " + tag if tag else ""))
        tag_lines = _wrap(tag, 28) if tag else []
        h = EG_PADY * 2 + len(lines) * EG_LINEH + len(tag_lines) * (EG_LINEH - 1)
        cols[n["col"]].append({"n": n, "lines": lines, "tag": tag_lines, "h": h})
    heights = {c: sum(b["h"] for b in bs) + EG_GAP * max(0, len(bs) - 1) for c, bs in cols.items()}
    top = max(heights.values())
    boxes: dict[str, dict] = {}
    for ci, c in enumerate(GRAPH_COLUMNS):
        y = EG_HEADH + 8 + (top - heights[c]) / 2
        for b in cols[c]:
            boxes[b["n"]["id"]] = {"x": EG_PADX + ci * EG_PITCH, "y": round(y, 1), "w": EG_COLW, "h": b["h"], "lines": b["lines"], "tag": b["tag"], "n": b["n"]}
            y += b["h"] + EG_GAP
    return {"boxes": boxes, "width": EG_PADX * 2 + (len(GRAPH_COLUMNS) - 1) * EG_PITCH + EG_COLW, "height": int(EG_HEADH + 8 + top + 12)}


def render_chain_svg(ch: dict) -> str:
    U = UI_IT
    lay = layout_chain(ch)
    W, H, boxes = lay["width"], lay["height"], lay["boxes"]
    cid = E(ch["id"])
    parts = [f'<svg class="eg" xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="eg-t-{cid} eg-d-{cid}">'
             f'<title id="eg-t-{cid}">{E(ch["title"])}</title><title id="eg-d-{cid}">{E(U["eg_svg_desc"].format(n=len(ch["nodes"]), m=len(ch["edges"])))}</title>'
             f'<defs><marker id="eg-ar-{cid}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path class="eg-ar" d="M0,0 L8,4 L0,8 z"/></marker></defs>']
    for ci, c in enumerate(GRAPH_COLUMNS):
        parts.append(f'<text class="eg-ch" x="{EG_PADX + ci * EG_PITCH}" y="{EG_HEADH - 10}">{E(col_label(c))}</text>')
    for e in ch["edges"]:
        a, b = boxes[e["from"]], boxes[e["to"]]
        x1, y1, x2, y2 = a["x"] + a["w"], a["y"] + a["h"] / 2, b["x"] - 2, b["y"] + b["h"] / 2
        d = (x2 - x1) / 2
        code = EDGE_CODE[e["type"]]
        parts.append(f'<g class="eg-e" data-edge-type="{E(e["type"])}"><path class="eg-line e-{code}" d="M{x1:.1f},{y1:.1f} C{x1 + d:.1f},{y1:.1f} {x2 - d:.1f},{y2:.1f} {x2:.1f},{y2:.1f}" marker-end="url(#eg-ar-{cid})"/>'
                     f'<g class="eg-b"><circle cx="{(x1 + x2) / 2:.1f}" cy="{(y1 + y2) / 2:.1f}" r="8"/><text x="{(x1 + x2) / 2:.1f}" y="{(y1 + y2) / 2 + 3.2:.1f}">{code}</text></g></g>')
    for nid, bx in boxes.items():
        n = bx["n"]
        txt = "".join(f'<tspan x="{bx["x"] + 6}" y="{bx["y"] + EG_PADY + EG_LINEH * (i + 1) - 3}">{E(t)}</tspan>' for i, t in enumerate(bx["lines"]))
        ty = bx["y"] + EG_PADY + EG_LINEH * len(bx["lines"])
        txt += "".join(f'<tspan class="tag" x="{bx["x"] + 6}" y="{ty + (EG_LINEH - 1) * (i + 1) - 2}">{E(t)}</tspan>' for i, t in enumerate(bx["tag"]))
        cls = f'eg-n sc-{E(n["scope"])}' + (" unres" if n["unresolved"] else "")
        nlabel = f'{n["label"]}. {col_label(n["col"])}. {U.get("eg_scope_" + n["scope"], "")}' + (f'. {U["eg_unres"]}' if n["unresolved"] else "")
        focus = "" if n["cards"] else ' tabindex="0"'
        body = f'<g class="{cls}" data-node="{E(nid)}" data-col="{E(n["col"])}" role="group" aria-label="{E(nlabel)}"{focus}><rect x="{bx["x"]}" y="{bx["y"]}" width="{bx["w"]}" height="{bx["h"]}" rx="5"/><text>{txt}</text></g>'
        if n["cards"]:
            body = f'<a href="#cand-{E(n["cards"][0])}" data-open="{E(n["cards"][0])}"><title>{E(U["eg_open_card"])}: {E(n["cards"][0])}</title>{body}</a>'
        parts.append(body)
    parts.append("</svg>")
    return "".join(parts)


def render_evidence_graph(P: dict) -> str:
    """Section 'Catene': five chains as inline SVG (no JavaScript needed), a legend, and a table of the edges as the text alternative. The figure scrolls inside its own container."""
    U = UI_IT
    eg = P["cur"]["evidence_graph"]
    sw = "".join(f'<li><svg class="eg-sw" width="46" height="12" viewBox="0 0 46 12" aria-hidden="true" focusable="false"><path class="eg-line e-{EDGE_CODE[t]}" d="M2,6 L44,6"/></svg> <b>{EDGE_CODE[t]}</b> <span class="mini">{E(U["eg_leg_" + EDGE_CODE[t]])}</span></li>' for t in EDGE_TYPES)
    out = [f'<section id="chains" aria-labelledby="h-chains"><h2 id="h-chains">{E(U["eg_h"])}</h2><p class="lead">{E(U["eg_lead"])}</p>'
           f'<p class="mini mut">{E(U["eg_note_en"])} {E(U["eg_no_interactome"])} {E(U["eg_scroll"])} {E(U["eg_date"])} <span data-k="cur.graph_date" data-v="{E(str(eg["date"]))}">{E(str(eg["date"]))}</span>.</p>'
           f'<div class="eg-legend" role="group" aria-label="{E(U["eg_legend_h"])}"><b>{E(U["eg_legend_h"])}.</b> {E(U["eg_leg_line"])}:<ul class="eg-leg">{sw}</ul>'
           f'<p class="mini">{E(U["eg_leg_nodes"])}: ' + "; ".join(E(U["eg_scope_" + s]) for s in ("wwox", "wwox_other", "non_wwox", "computational", "proposed")) + f'. {E(U["eg_unres"])}: <span class="grp c1">{E(U["eg_unres"])}</span></p></div>']
    for ch in eg["chains"]:
        nm = {n["id"]: n for n in ch["nodes"]}
        rows = "".join(
            f'<tr><td data-label="{E(U["eg_th_from"])}">{E(nm[e["from"]]["label"])}<div class="mut">{E(col_label(nm[e["from"]]["col"]))}</div></td><td data-label="{E(U["eg_th_to"])}">{E(nm[e["to"]]["label"])}<div class="mut">{E(col_label(nm[e["to"]]["col"]))}</div></td>'
            f'<td data-label="{E(U["eg_th_type"])}"><b>{E(U["eg_leg_" + EDGE_CODE[e["type"]]].split(":")[0])}</b> <span class="mut">({EDGE_CODE[e["type"]]})</span></td><td data-label="{E(U["eg_th_src"])}">{E(e["src"]["label"])}' + (f' <span class="mut">{E(e["src"]["title"])}</span>' if e["src"]["title"] else "") + f'</td><td data-label="{E(U["eg_th_note"])}">{E(e["note"])}</td></tr>'
            for e in ch["edges"])
        out.append(
            f'<article class="chain" id="chain-{E(ch["id"])}" data-chain="{E(ch["id"])}" data-state="{E(ch["state"])}"><h3>{E(ch["title"])} <span class="grp {"c1" if ch["state"] == "non risolto" else "p1"}">{E(U["eg_state_" + ch["state"].replace(" ", "_")])}</span></h3>'
            f'<p class="mini">{E(ch["question"])}</p><p class="mini eg-cue">{E(U["eg_cue"])}</p><div class="eg-fig" tabindex="0" role="group" aria-label="{E(ch["title"])}">{render_chain_svg(ch)}</div><div class="eg-detail" aria-live="polite"><p class="mini mut">{E(U["eg_detail_hint"])}</p></div>'
            f'<details class="inl"><summary>{E(U["eg_table_sum"])} ({len(ch["edges"])})</summary><table class="tbl stk"><thead><tr><th>{E(U["eg_th_from"])}</th><th>{E(U["eg_th_to"])}</th><th>{E(U["eg_th_type"])}</th><th>{E(U["eg_th_src"])}</th><th>{E(U["eg_th_note"])}</th></tr></thead><tbody>{rows}</tbody></table></details></article>')
    out.append("</section>")
    return "".join(out)


def fmt_fig(v) -> str:
    return f"{v:g}".replace("-", "\u2212") if isinstance(v, float) else str(v).replace("-", "\u2212")


def render_figure(fig: dict, key: str) -> str:
    """Inline-SVG comparison figure of a work-order entry plus a visually hidden table that repeats every number. No script, no external resource; colours from the page tokens."""
    U = UI_IT
    rows = fig["rows"]
    W, RH = 360, 46
    H = RH * len(rows) + 6
    tid = f"fig-{key}"
    parts = []
    if fig["kind"] == "incidence":
        x0, wbar = 4, 252
        for i, r in enumerate(rows):
            y = 4 + i * RH
            fw = wbar * r["events"] / r["total"]
            parts.append(f'<text x="{x0}" y="{y + 13}" class="fg-l">{E(r["label"])}</text>'
                         f'<rect x="{x0}" y="{y + 19}" width="{wbar}" height="14" class="fg-track"/>'
                         + (f'<rect x="{x0}" y="{y + 19}" width="{fw:.1f}" height="14" class="fg-bar"/>' if r["events"] else "")
                         + f'<text x="{x0 + wbar + 8}" y="{y + 31}" class="fg-v">{r["events"]}/{r["total"]}</text>')
        cols = [U["wo_fig_ev"], U["wo_fig_tot"]]
        body = "".join(f'<tr><th scope="row">{E(r["label"])}</th><td>{r["events"]}</td><td>{r["total"]}</td></tr>' for r in rows)
    else:
        lo = min(r["mean"] - r["spread"] for r in rows)
        hi = max(r["mean"] + r["spread"] for r in rows)
        span = (hi - lo) or 1.0
        x0, wbar = 14, 200
        sx = lambda v: x0 + wbar * (v - lo) / span
        for i, r in enumerate(rows):
            y = 4 + i * RH
            cy = y + 26
            parts.append(f'<text x="4" y="{y + 13}" class="fg-l">{E(r["label"])}</text>'
                         f'<line x1="{sx(r["mean"] - r["spread"]):.1f}" x2="{sx(r["mean"] + r["spread"]):.1f}" y1="{cy}" y2="{cy}" class="fg-wh"/>'
                         f'<line x1="{sx(r["mean"] - r["spread"]):.1f}" x2="{sx(r["mean"] - r["spread"]):.1f}" y1="{cy - 5}" y2="{cy + 5}" class="fg-wh"/>'
                         f'<line x1="{sx(r["mean"] + r["spread"]):.1f}" x2="{sx(r["mean"] + r["spread"]):.1f}" y1="{cy - 5}" y2="{cy + 5}" class="fg-wh"/>'
                         f'<circle cx="{sx(r["mean"]):.1f}" cy="{cy}" r="4.5" class="fg-dot"/>'
                         f'<text x="{x0 + wbar + 12}" y="{cy + 4}" class="fg-v">{fmt_fig(r["mean"])} \u00b1 {fmt_fig(r["spread"])}</text>'
                         f'<text x="{x0 + wbar + 12}" y="{cy + 17}" class="fg-n">n = {r["n"]}</text>')
        cols = [f'{U["wo_fig_val"]} ({fig["value_unit"]})', f'{U["wo_fig_spr"]} ({fig["spread_label"]})', U["wo_fig_n"]]
        body = "".join(f'<tr><th scope="row">{E(r["label"])}</th><td>{E(fmt_fig(r["mean"]))}</td><td>{E(fmt_fig(r["spread"]))}</td><td>{r["n"]}</td></tr>' for r in rows)
    head = "".join(f"<th scope=\"col\">{E(c)}</th>" for c in cols)
    unitline = f'<p class="mini fg-unit"><b>{E(U["wo_fig_unit"])}:</b> {E(fig["unit"])}' + (f' · <b>{E(fig["value_unit"])}</b>, \u00b1 = {E(fig["spread_label"])}' if fig["kind"] == "values" else "") + "</p>"
    return (f'<figure class="wo-fig" data-fig-kind="{E(fig["kind"])}"><figcaption><b>{E(fig["title"])}</b></figcaption>'
            f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-labelledby="{tid}-t {tid}-d" focusable="false"><title id="{tid}-t">{E(fig["title"])}</title>'
            f'<desc id="{tid}-d">{E(fig["caption"])}</desc>{"".join(parts)}</svg>'
            f'{unitline}<p class="mini">{E(fig["caption"])}</p><p class="mini mut">{E(U["wo_fig_src"])}: {E(fig["source"])}</p>'
            f'<table class="wo-fig-tab"><caption>{E(U["wo_fig_tab"])}: {E(fig["title"])}</caption><thead><tr><th scope="col">{E(U["wo_fig_unit"])}: {E(fig["unit"])}</th>{head}</tr></thead><tbody>{body}</tbody></table></figure>')


def render_work_order(P: dict) -> str:
    """Work order per need, server-rendered inside the priorities section: the reason for the next study, the question, and (one click further) the data, the effect and the feasibility actually known."""
    U = UI_IT
    cur = P["cur"]
    wo = cur["work_order"]
    cat = str(cur["meta"].get("catalogue_generated"))
    kcls = {WO_KINDS[0]: "v", WO_KINDS[1]: "c", WO_KINDS[2]: "p"}
    nm = {n["id"]: n for n in cur["needs"]}
    items = []
    for e in wo["entries"]:
        n = nm[e["need"]]
        pos = "".join(pos_chip(g) for g in e["positions"]) or f'<span class="mut">{E(U["wo_no_pos"])}</span>'
        ws = "".join(f'<li><span class="chip ws ws-{E(x["state"])}" title="{E(x["note"])}">{E(U["ws_" + x["state"]])}</span> <span class="mini">{E(x["note"])}</span></li>' for x in e["window_state"])
        win = f'<div class="wo-win"><b class="mini">{E(U["wo_window"])}:</b><ul class="mini">{ws}</ul></div>' if ws else ""
        upd = (f'<dt>{E(U["wo_upd"])}</dt><dd>{E(", ".join(e["updated_by"]))}</dd>') if e["updated_by"] else ""
        cards = ", ".join(E(c) for c in e["cards"])
        fig = "".join(render_figure(f, re.sub(r"[^A-Za-z0-9]+", "-", e["need"]) + f"-{i + 1}") for i, f in enumerate(e.get("figure") or []))
        items.append(
            f'<article class="wo-item" id="wo-{E(e["need"])}" data-need="{E(e["need"])}" data-kind="{E(e["kind"])}"><h4>{E(NEED_IT.get(e["need"], n["short"]))} <span class="mut">{E(e["need"])}</span></h4>'
            f'<div class="wo-meta"><span class="chip wo-k wo-k-{kcls[e["kind"]]}" title="{E(U["wo_kind"])}">{E(U["wo_kind"])}: <b>{E(U[KIND_KEY[e["kind"]]])}</b></span> <span class="mini mut">{E(U["wo_pos"])}:</span> {pos}</div>'
            f'<p class="wo-sum"><b>{E(U["wo_brief"])}.</b> {lx(e["summary_it"])}</p><p class="wo-q"><b>{E(U["wo_q"])}.</b> {E(e["question"])}</p>{fig}{win}'
            f'<details class="inl"><summary>{E(U["wo_more"])}</summary><dl class="wo-dl"><dt>{E(U["wo_data"])}</dt><dd>{E(e["data"])}</dd><dt>{E(U["wo_change"])}</dt><dd>{E(e["would_change"])}</dd>'
            f'<dt>{E(U["wo_feas"])}</dt><dd class="wo-feas"><b>{lx(e["feasibility_it"])}</b><br>{E(e["feasibility"])}</dd><dt>{E(U["wo_date"])}</dt><dd>{E(e["date"])}</dd>{upd}<dt>{E(U["wo_cards"])}</dt><dd>{cards}</dd></dl>'
            f'<p class="mini mut">{E(U["wo_text_en"])}</p></details></article>')
    return (f'<div id="work-order" class="wo-wrap"><h3>{E(U["wo_h"])}</h3><p class="note">{E(U["wo_note"])}</p>'
            f'<p class="meta-line"><b>{E(U["wo_update"])}:</b> <span data-k="cur.work_order_date" data-v="{E(wo["research_update"])}">{E(wo["research_update"])}</span> · <b>{E(U["wo_catalogue"])}:</b> <span data-k="cur.catalogue_generated" data-v="{E(cat)}">{E(cat)}</span> <span class="mini mut">({E(U["wo_dates_note"])})</span></p>'
            + "".join(items) + '</div>')


# ------------------------------------------------------------------ IT7 P7: server-rendered sections (no JavaScript needed to read them)
def dec_it(v: float, digits: int) -> str:
    return f"{v:.{digits}f}".replace(".", ",")


def pct_str(a, b) -> str:
    return f"{100 * a / b:.1f}"


def pct_span(key: str, a, b, suffix: str) -> str:
    p = pct_str(a, b)
    return f'<span class="mut">(<span data-k="{E(key)}" data-v="{p}">{E(p.replace(".", ","))}%</span> {E(suffix)}{E(fmt_it(b))})</span>'


def sel_values(i: dict) -> str:
    U = UI_IT
    k = "sel." + i["id"]
    parts = []
    for lab, a, den, tk, dk, den2 in (("sel_c_rec", i["records"], i["den_records"], "records", "den_records", None), ("sel_c_fam", i["families"], i["den_families"], "families", "den_families", None)):
        if a is None:
            continue
        s = f'<span class="sel-v">{E(U[lab])} {numit(k + "." + tk, a)}'
        if den:
            s += " " + pct_span(k + "." + tk + ".pct", a, den, U["sel_of"] + " ")
        if tk == "families" and i.get("den2_fam"):
            s += " " + pct_span(k + ".families.pct_catalogue", a, i["den2_fam"], U["sel_of"] + " ")
        if i.get("testable_rec") and tk == "records":
            s += " " + pct_span(k + ".records.pct_testable", a, i["testable_rec"], U["sel_testable"] + " ")
        if i.get("testable_fam") and tk == "families":
            s += " " + pct_span(k + ".families.pct_testable", a, i["testable_fam"], U["sel_testable"] + " ")
        parts.append(s + "</span>")
    return " ".join(parts)


def render_selection(P: dict) -> str:
    """Selection funnel from measured units (usable-compound census, recomputed from the per-record flags at build time): every indicator carries its unit, its denominator, its overlaps and its unknown or excluded share."""
    U = UI_IT
    S = P["cur"]["selection"]
    cat = next(i for st in S["steps"] for i in st["indicators"] if i["id"] == "catalogued")
    ev = {i["id"]: i for st in S["steps"] for i in st["indicators"]}
    steps = []
    for st in S["steps"]:
        items = []
        for i in st["indicators"]:
            unit = U["sel_u_" + i["unit"]]
            if i["unit"] in ("cards", "needs", "r", "rows") and i.get("records") is not None:   # single-number indicators print the number once
                vals = f'<span class="sel-v">{numit("sel." + i["id"] + ".value", i["records"])}' + (" " + pct_span("sel." + i["id"] + ".pct", i["records"], i["den_records"], U["sel_of"] + " ") if i.get("den_records") else "") + "</span>"
            else:
                vals = sel_values(i)
            extra = ""
            if i.get("breakdown"):
                extra = " " + "; ".join(f'{E(U["sel_b_" + b["id"]])} {numit("sel.msig_unknown.reason." + b["id"], b["records"])}' for b in i["breakdown"]) + "."
            items.append(f'<div class="sel-ind" data-ind="{E(i["id"])}"><div class="sel-lab"><b>{E(U["sel_i_" + i["id"]])}</b> <span class="mut">[{E(unit)}]</span></div><div class="sel-vals">{vals}</div>'
                         f'<p class="mini sel-note">{E(U["sel_n_" + i["id"]])}{extra}</p></div>')
        steps.append(f'<div class="sel-step" data-step="{E(st["id"])}"><h3>{E(U["sel_s_" + st["id"]])}</h3>{"".join(items)}</div>')
    ov = S["overlap"]
    ovk = (("both", "sel_ov_both"), ("only_net_usable", "sel_ov_net"), ("only_sig_neural", "sel_ov_sig"), ("neither", "sel_ov_none"), ("denominator", "sel_ov_den"))
    rows = "".join(
        f'<tr><th scope="row">{E(U["sel_u_" + u[0]])}</th>' + "".join(f'<td data-label="{E(U[lab])}">{numit("sel.overlap." + u + "." + k, ov[u][k])}</td>' for k, lab in ovk) + "</tr>"
        for u in ("records", "families"))
    K = S["kinds"]
    kinds = (f'<ul class="sel-kinds"><li><b>{E(U["sel_k_l1"])}:</b> {numit("sel.kinds.L1", K["L1_documented"])}</li>'
             f'<li><b>{E(U["sel_k_l2"])}:</b> {numit("sel.kinds.L2.coherent", K["L2"]["coherent"])} / {numit("sel.kinds.L2.opposed", K["L2"]["opposed"])} / {numit("sel.kinds.L2.unresolved", K["L2"]["direction_unresolved"])}</li>'
             f'<li><b>{E(U["sel_k_l3"])}:</b> {numit("sel.kinds.L3", K["L3"])} ({numit("sel.kinds.L3w", K["L3_wwox_system"])})</li>'
             f'<li><b>{E(U["sel_k_l4"])}:</b> {numit("sel.kinds.L4", K["L4"])} ({numit("sel.kinds.L4e", K["L4_experimental"])})</li></ul>')
    pv = (f'<div class="sel-pv"><div class="sel-pv-b"><h4>{E(U["sel_pv_present_h"])}</h4><p><b>{numit("sel.pv.records", cat["records"])}</b> record · <b>{numit("sel.pv.families", cat["families"])}</b> {E(U["sel_u_f"])}: {E(U["sel_pv_present"])}</p></div>'
          f'<div class="sel-pv-b"><h4>{E(U["sel_pv_eval_h"])}</h4><ul><li><b>{numit("sel.pv.eval_methods", ev["eval_methods"]["records"])}</b> {E(U["sel_pv_eval0"])}</li>'
          f'<li><b>{numit("sel.pv.eval_p3", ev["eval_p3"]["families"])}</b> {E(U["sel_pv_eval1"])}</li><li><b>{numit("sel.pv.eval_wwox", ev["eval_wwox_readout"]["records"])}</b> {E(U["sel_pv_eval2"])}</li></ul></div></div>')
    return (f'<section id="selection" aria-labelledby="h-sel"><h2 id="h-sel">{E(U["sel_h"])}</h2><p class="lead">{E(U["sel_lead"])}</p><p class="mini mut">{E(U["sel_units"])}</p>'
            f'<h3>{E(U["sel_pv_h"])}</h3>{pv}{"".join(steps)}'
            f'<h3>{E(U["sel_ov_h"])}</h3><div class="scrollx"><table class="tbl stk"><thead><tr><th></th><th>{E(U["sel_ov_both"])}</th><th>{E(U["sel_ov_net"])}</th><th>{E(U["sel_ov_sig"])}</th><th>{E(U["sel_ov_none"])}</th><th>{E(U["sel_ov_den"])}</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p class="mini mut">{E(U["sel_ov_note"])}</p><h3>{E(U["sel_k_h"])}</h3><p class="mini mut">{E(U["sel_k_note"])}</p>{kinds}'
            f'<div class="note"><p>{E(U["sel_warn_share"])}</p><p><b>{E(U["sel_warn_prob"])}</b></p></div>'
            f'<p class="noprint"><a class="btnlink" href="#section=selection">{E(U["sec_print"])}</a></p></section>')


def render_hypotheses(P: dict) -> str:
    """Nine hypotheses compared; priority, model position and observed evidence are separate blocks, and favourable, contrary and missing evidence are separate labelled fields."""
    U = UI_IT
    cur = P["cur"]
    cm = {c["id"]: c for c in cur["cands"]}
    arts = []
    for h in cur["hypotheses"]:
        prio = "".join(
            f'<div class="hyp-card"><b>{E(cm[c]["short"])}</b> <span class="mut">{E(c)}</span> ' + (" ".join(f'{pos_chip(x["group"])} <span class="mini mut">{E(U["hyp_prio_on"])} {E(NEED_IT.get(x["need"], x["need"]))}</span>' for x in h["positions"][c]) or f'<span class="mut">{E(U["cd_no_need"])}</span>') + "</div>"
            for c in h["cards"])
        plan = "".join(f'<div class="mini"><b>{E(U["hyp_plan"])}:</b> <span class="chip wo-k">{E(U[KIND_KEY[w["kind"]]] if w["kind"] in KIND_KEY else w["kind"])}</span> <span class="mut">{E(NEED_IT.get(w["need"], w["need"]))}</span></div>' for w in h["work_order"]) or f'<div class="mini mut">{E(U["hyp_none_plan"])}</div>'
        reasons = "".join(f'<li>{E(U["hyp_r_" + r])}</li>' for r in h["model_reasons"])
        axis = f'<p class="mini"><span class="chip model-ok">{E(U["hyp_axis"])}</span> {E(U["hyp_axis_note"])}</p>' if h["model_axis"] else ""
        usable = f'<p class="mini">{E(U["hyp_usable"])}</p>' if h["model_usable"] else ""
        arts.append(
            f'<article class="hyp" id="hyp-{E(h["id"])}" data-hyp="{E(h["id"])}" data-model="{E(h["model"])}" data-axis="{1 if h["model_axis"] else 0}"><h3>{E(h["title"])} <span class="mut">{E(h["id"])}</span></h3>'
            f'<div class="hyp-three"><div class="hyp-b hyp-prio"><h4>{E(U["hyp_prio"])}</h4>{prio}{plan}</div>'
            f'<div class="hyp-b hyp-model"><h4>{E(U["hyp_model"])}</h4><p><span class="chip model-na">{E(U["hyp_model_none"])}</span></p>{axis}<ul class="mini">{reasons}</ul>{usable}</div>'
            f'<div class="hyp-b hyp-obs"><h4>{E(U["hyp_obs"])}</h4><p class="mini">{E(h["observed"])}</p></div></div>'
            f'<details class="inl"><summary>{E(U["hyp_more"])}</summary><dl class="hyp-dl"><dt>{E(U["hyp_track"])}</dt><dd>{E(h["track"])}</dd><dt>{E(U["hyp_depth"])}</dt><dd>{E(h["depth"])}</dd>'
            f'<dt>{E(U["hyp_dem"])}</dt><dd>{E(h["demonstrated"])}</dd><dt>{E(U["hyp_opp"])}</dt><dd>{E(h["opposed"])}</dd><dt>{E(U["hyp_missing"])}</dt><dd>{E(h["missing"])}</dd>'
            f'<dt>{E(U["hyp_ext"])}</dt><dd>{E(h["external"])}</dd><dt>{E(U["hyp_next"])}</dt><dd>{E(h["next"])}</dd><dt>{E(U["hyp_status"])}</dt><dd>{E(h["status"])}</dd></dl></details></article>')
    return (f'<section id="hypotheses" aria-labelledby="h-hyp"><h2 id="h-hyp">{E(U["hyp_h"])}</h2><p class="lead">{E(U["hyp_lead"])}</p><p class="mini">{E(U["hyp_intro_model"])}</p><p class="mini">{E(U["hyp_key"])}</p><p class="mini mut">{E(U["hyp_note_en"])} <b>{E(U["sel_warn_prob"])}</b></p>'
            + "".join(arts) + f'<p class="noprint"><a class="btnlink" href="#section=hypotheses">{E(U["sec_print"])}</a></p></section>')


def render_predictive(P: dict) -> str:
    """Predictive test (compact) and context concordance (compact), each from measured files; numbers are formatted with the Italian decimal comma."""
    U = UI_IT
    cur = P["cur"]
    pr, cx = cur["predictive"], cur["contexts"]
    vrows = []
    for vi, v in enumerate(pr["verdicts"]):
        nums = "; ".join(f'{lx(n["id"])} <b data-k="pred.v{vi}.{ni}" data-v="{n["value"]}">{E(dec_it(n["value"], n["digits"]))}</b>' for ni, n in enumerate(v["numbers"]))
        vrows.append(f'<tr data-verdict="{E(v["verdict"])}"><td data-label="{E(U["pred_c_cmp"])}">{lx(v["comparison_it"])}</td><td data-label="{E(U["pred_c_verdict"])}"><span class="chip vd vd-{E(v["verdict"])}">{E(U["pred_v_" + v["verdict"]])}</span></td><td data-label="{E(U["pred_c_num"])}">{nums}</td><td class="mini" data-label="{E(U["pred_c_reopen"])}">{lx(v["reopen_it"])}</td></tr>')
    meths = "".join(f'<li><b>{E(m["id"])}</b> {lx(m["it"])}</li>' for m in pr["methods"])
    uni = pr["universe"]
    uni_txt = (f'<b data-k="pred.universe" data-v="{uni["families"]}">{E(fmt_it(uni["families"]))}</b> ' + E(U["pred_universe_txt"].format(s=fmt_it(uni["signatures"]), p=fmt_it(uni["pilot_families"]), c=fmt_it(uni["catalogue_families"]))))
    thr = E(U["pred_threshold_txt"].format(t=dec_it(pr["threshold"], 2), n=uni["families"], m=dec_it(pr["minimum_detectable_effect"], 3)))
    crow = []
    for r in cx["rows"]:
        lab = lambda k: E(U[k])
        crow.append(f'<tr data-q="{E(r["id"])}" data-verdict="{E(r["verdict"])}"><th scope="row">{lx(r["quantity_it"])}<div class="mini mut">{E(r["id"])} · {lx(r["note_it"])}</div></th>'
                    f'<td data-label="{lab("ctx_c_hi")}">{numit("ctx." + r["id"] + ".higher", r["higher"])}</td><td data-label="{lab("ctx_c_lo")}">{numit("ctx." + r["id"] + ".lower", r["lower"])}</td>'
                    f'<td data-label="{lab("ctx_c_ns")}">{numit("ctx." + r["id"] + ".other", r["other"])}</td><td data-label="{lab("ctx_c_unk")}">{numit("ctx." + r["id"] + ".unknown", r["unknown"])}</td>'
                    f'<td data-label="{lab("ctx_c_models")}">{numit("ctx." + r["id"] + ".models", r["models_resolved"])} / {numit("ctx." + r["id"] + ".measured", r["models_measured"])}</td>'
                    f'<td data-label="{lab("ctx_c_verdict")}"><span class="chip vd vd-{E(r["verdict"])}">{E(U["ctx_v_" + r["verdict"]])}</span></td></tr>')
    heads = "".join(f"<th>{E(c)}</th>" for c in cx["context_ids"])
    wide = "".join(f'<tr><th scope="row">{lx(r["quantity_it"])}<div class="mini mut">{E(r["id"])}</div></th>' + "".join(f"<td>{E(U['ctx_d_' + d])}</td>" for d in r["directions"]) + "</tr>" for r in cx["rows"])
    mod = "; ".join(f'{E(c)}: {lx(cx["model_labels_it"][cx["models_of"][c]])}' for c in cx["context_ids"])
    facts = U["ctx_facts"].format(cells=f'<b data-k="ctx.cells" data-v="{cx["cells"]}">{fmt_it(cx["cells"])}</b>', contexts=f'<b data-k="ctx.contexts" data-v="{cx["contexts"]}">{cx["contexts"]}</b>',
                                  quantities=f'<b data-k="ctx.quantities" data-v="{cx["quantities"]}">{cx["quantities"]}</b>', measured=f'<b data-k="ctx.measured" data-v="{cx["measured"]}">{cx["measured"]}</b>',
                                  unknown=f'<b data-k="ctx.unknown" data-v="{cx["unknown"]}">{cx["unknown"]}</b>', models=f'<b data-k="ctx.models" data-v="{cx["models"]}">{cx["models"]}</b>')
    return (f'<section id="predictive" aria-labelledby="h-pred"><h2 id="h-pred">{E(U["pred_h"])}</h2><p class="note"><b>{E(U["pred_label"])}</b></p>'
            f'<dl class="pred-dl"><dt>{E(U["pred_q"])}</dt><dd>{lx(pr["question_it"])}</dd><dt>{E(U["pred_methods"])}</dt><dd><ul class="mini">{meths}</ul></dd>'
            f'<dt>{E(U["pred_prereg"])}</dt><dd>{E(U["pred_prereg_txt"])}</dd><dt>{E(U["pred_universe"])}</dt><dd>{uni_txt}</dd><dt>{E(U["pred_threshold"])}</dt><dd>{thr}</dd></dl>'
            f'<h3>{E(U["pred_verdict_h"])}</h3><div class="scrollx"><table class="tbl pred-t stk"><thead><tr><th>{E(U["pred_c_cmp"])}</th><th>{E(U["pred_c_verdict"])}</th><th>{E(U["pred_c_num"])}</th><th>{E(U["pred_c_reopen"])}</th></tr></thead><tbody>{"".join(vrows)}</tbody></table></div>'
            f'<h3>{E(U["pred_limits_h"])}</h3><ul class="mini">{"".join("<li>" + lx(x) + "</li>" for x in pr["limits_it"])}</ul><p class="mini"><b>{E(U["sel_warn_prob"])}</b></p>'
            f'<h2 id="contexts">{E(U["ctx_h"])}</h2><p class="lead">{E(U["ctx_lead"])}</p><p>{facts}</p><div class="note"><b>{E(U["ctx_no_subgroup"])}</b></div><p class="mini mut">{E(U["ctx_def"])}</p>'
            f'<div class="scrollx"><table class="tbl ctx-t stk"><thead><tr><th>{E(U["ctx_c_q"])}</th><th>{E(U["ctx_c_hi"])}</th><th>{E(U["ctx_c_lo"])}</th><th>{E(U["ctx_c_ns"])}</th><th>{E(U["ctx_c_unk"])}</th><th>{E(U["ctx_c_models"])}</th><th>{E(U["ctx_c_verdict"])}</th></tr></thead><tbody>{"".join(crow)}</tbody></table></div>'
            f'<details class="inl"><summary>{E(U["ctx_full"])}</summary><p class="mini mut">{E(U["ctx_models_h"])}: {mod}</p><div class="scrollx"><table class="tbl"><thead><tr><th></th>{heads}</tr></thead><tbody>{wide}</tbody></table></div></details>'
            f'<p class="noprint"><a class="btnlink" href="#section=predictive">{E(U["sec_print"])}</a></p></section>')


def NM_GOAL(needs: list, nid: str):
    return next((n["goal"] for n in needs if n["id"] == nid), None)


def render_charts(P: dict) -> str:
    """The five graphics, server-rendered (inline HTML and CSS, no script). Each carries its unit, its denominator and how to read it."""
    U, cur, f, a = UI_IT, P["cur"], P["funnel"], P["access"]
    needs, cands = cur["needs"], cur["cands"]
    out = [f'<section id="charts" aria-labelledby="h-ch"><h2 id="h-ch">{E(U["ch_h"])}</h2><p class="mini mut">{E(U["ch_note"])}</p>']
    # 1. funnel
    fam, rec = f["families"], f["records"]
    rows = [("records", U["g1_records"], rec, U["g1_u_records"], 100.0, f'data-step="records"', None),
            ("families", U["g1_families"], fam, U["g1_u_families"], 100.0, 'data-step="families"', None),
            ("families_with_link", U["g1_fam_link"], f["families_with_link"], U["g1_u_families"], pct(f["families_with_link"], fam), 'data-step="families_with_link"', U["g1_share"].format(den=fmt_it(fam))),
            ("families_with_action", U["g1_fam_act"], f["families_with_action"], U["g1_u_families"], pct(f["families_with_action"], fam), 'data-step="families_with_action"', U["g1_share"].format(den=fmt_it(fam)))]
    h = [f'<div class="chart" id="g1"><h3>{E(U["g1_h"])}</h3><p class="mini mut">{E(U["g1_how"])}</p><ol class="fun">']
    for key, lab, val, unit, p, attr, sharetxt in rows:
        share = f'<span class="pc">{pct_it(p)} <span class="mini mut">{E(sharetxt)}</span></span>' if sharetxt else ""
        h.append(f'<li {attr}><div class="fl">{E(lab)}</div><div class="fv">{numit("funnel." + key, val)} <span class="unit">{E(unit)}</span>{share}</div>{bar(p)}</li>')
    h.append(f'<li data-step="cards"><div class="fl">{E(U["g1_cards"])}</div><div class="fv">{numit("cur.cards", len(cands))} <span class="unit">{E(U["g1_u_cards"])}</span></div><p class="mini mut">{E(U["g1_cards_note"])}</p></li></ol>')
    h.append(f'<p class="mini">{E(U["g1_rec_sub"].format(link=fmt_it(f["records_with_link"]), act=fmt_it(f["records_with_action"])))}</p>'
             f'<span hidden data-k="funnel.records_with_link" data-v="{f["records_with_link"]}"></span><span hidden data-k="funnel.records_with_action" data-v="{f["records_with_action"]}"></span>'
             f'<p class="mini mut">{E(U["g1_note"])}</p></div>')
    out.append("".join(h))
    # 2. access
    tot = a["total"]
    order = ["supplement", "OTC", "prescription", "experimental", "unknown/unverified"]
    g2 = [f'<div class="chart" id="g2"><h3>{E(U["g2_h"])}</h3><p class="mini mut">{E(U["g2_how"].format(den=fmt_it(tot)))}</p><ul class="acc">']
    for k in order + sorted(set(a["overlapping"]) - set(order)):
        if k in a["overlapping"]:
            v = a["overlapping"][k]
            g2.append(f'<li data-access="{E(k)}"><span class="al">{E(U.get("acc_" + k, k))}</span><span class="av">{numit("access." + k, v)} {E(U["g2_unit"])} · {pct_it(pct(v, tot))} {E(U["g2_of"])} {fmt_it(tot)}</span>{bar(pct(v, tot))}</li>')
    g2.append(f'</ul><p class="mini">{numit("access.unknown", a["unknown"])} {E(U["g2_of"])} {fmt_it(tot)} {E(U["g2_unit"])} ({pct_it(pct(a["unknown"], tot))}) {E(U["g2_unknown"])}.</p><p class="mini mut">{E(U["g2_note"])}</p></div>')
    out.append("".join(g2))
    # 3. matrix per thread
    g3 = [f'<div class="chart" id="g3"><h3>{E(U["g3_h"])}</h3><p class="mini mut">{E(U["g3_how"])}</p>']
    g3.append('<p class="mxleg">' + "".join(f'{pos_chip(i, long=True)} ' for i in ("F1", "F2", "F3", "C1", "C2", "C3", "P1", "P2", "P3")) + '</p>')
    for t in cur["threads"]:
        nm = THREAD_IT.get(t["id"], (t["name"], ""))[0]
        v = thread_view(cur, t)
        cs = sorted({c["id"] for c, _, _ in v["links"]}, key=lambda i: v["cmap"][i]["short"].lower())
        if not cs:
            continue
        g3.append(f'<h4>{E(nm)}</h4><div class="mxwrap"><table class="mx stack"><thead><tr><th scope="col">{E(U["g3_cand"])}</th>' + "".join(f'<th scope="col">{E(NEED_IT.get(n["id"], n["short"]))}</th>' for n in v["needs"]) + '</tr></thead><tbody>')
        for i in cs:
            c = v["cmap"][i]
            g3.append(f'<tr><th scope="row">{E(c["short"])}</th>')
            for n in v["needs"]:
                l = c["links"].get(n["id"])
                lab = NEED_IT.get(n["id"], n["short"])
                if l:
                    g3.append(f'<td data-label="{E(lab)}">{pos_chip(l["group"])}<span class="mxt">{E(U["g3_cell_" + l["group"]])}</span></td>')
                else:
                    g3.append(f'<td class="empty" data-label="{E(lab)}"><span aria-label="{E(U["g3_empty"])}">·</span></td>')
            g3.append('</tr>')
        g3.append('</tbody></table></div>')
    g3.append('</div>')
    out.append("".join(g3))
    # 4. targets <-> candidates (catalogue action rows attached to cards)
    tg: dict[str, dict] = {}
    for c in cands:
        for x in c["actions"]:
            e = tg.setdefault(str(x["target"]), {"c": {}, "n": set()})
            e["c"].setdefault(c["id"], set()).add((x["action"], x["cons"]))
            e["n"].add(x["need"])
    g4 = [f'<div class="chart" id="g4"><h3>{E(U["g4_h"])}</h3><p class="mini mut">{E(U["g4_how"])}</p>']
    if tg:
        g4.append(f'<div class="bip"><div class="bh"><span>{E(U["g4_target"])}</span><span>{E(U["g4_cands"])}</span></div>')
        cmap = {c["id"]: c for c in cands}
        nmap = {n["id"]: n for n in needs}
        for t_, e in sorted(tg.items()):
            cl = []
            for cid, acts in sorted(e["c"].items(), key=lambda kv: cmap[kv[0]]["short"].lower()):
                for act, cons in sorted(acts):
                    opp = "oppos" in str(cons)
                    cl.append(f'<span class="bc{" opp" if opp else ""}">{E(cmap[cid]["short"])}: {E(U.get("act_" + str(act), str(act)))} <span class="mini">({E(U.get("cons_" + str(cons), str(cons).replace("_", " ")))})</span></span>')
            g4.append(f'<div class="br"><div class="bt"><b>{E(t_)}</b><div class="mini mut">{E(U["g4_needs"])}: ' + E("; ".join(NEED_IT.get(n, nmap[n]["short"] if n in nmap else n) for n in sorted(e["n"]))) + f'</div></div><div class="bl">{"".join(cl)}</div></div>')
        g4.append('</div>')
    else:
        g4.append(f'<p class="state-none">{E(U["g4_none_share"] if P["source"] == "shareable" else U["g4_none"])}</p>')
    g4.append(f'<p class="mini mut">{E(U["g4_note"])}</p></div>')
    out.append("".join(g4))
    # 5. coverage and gaps
    g5 = [f'<div class="chart" id="g5"><h3>{E(U["g5_h"])}</h3><p class="mini mut">{E(U["g5_how"])}</p><div class="mxwrap"><table class="mx stack cov"><thead><tr><th scope="col">{E(U["g5_need"])}</th><th scope="col">{E(U["g5_c1"])}</th><th scope="col">{E(U["g5_c2"])}</th><th scope="col">{E(U["g5_c3"])}</th><th scope="col">{E(U["g5_c4"])}</th></tr></thead><tbody>']
    cmap = {c["id"]: c for c in cands}
    for t in cur["threads"]:
        nm = THREAD_IT.get(t["id"], (t["name"], ""))[0]
        g5.append(f'<tr class="grow"><th colspan="5" scope="colgroup">{E(nm)}</th></tr>')
        for n in needs:
            if n["id"] not in t["needs"]:
                continue
            ncs = [cmap[i] for i in n["cards"] if i in cmap]
            with_res = sum(1 for c in ncs if c["links"].get(n["id"], {}).get("result", "none") != "none")
            yn = lambda b: f'<span class="yn {"y" if b else "n"}">{E(U["g5_yes"] if b else U["g5_no"])}</span>'
            g5.append(f'<tr data-need="{E(n["id"])}"><th scope="row">{E(NEED_IT.get(n["id"], n["short"]))}</th>'
                      f'<td data-label="{E(U["g5_c1"])}">{yn(n["n_wwox_obs"] > 0)} <span class="mini">{n["n_wwox_obs"]} {E(U["g5_obs1"] if n["n_wwox_obs"] == 1 else U["g5_obs"])}</span></td>'
                      f'<td data-label="{E(U["g5_c2"])}"><span class="mini">{len(ncs)} {E(U["g5_cards1"] if len(ncs) == 1 else U["g5_cards"])}</span></td>'
                      f'<td data-label="{E(U["g5_c3"])}">{yn(with_res > 0)} <span class="mini">{with_res} {E(U["g5_cards1"] if with_res == 1 else U["g5_cards"])}</span></td>'
                      f'<td data-label="{E(U["g5_c4"])}">{yn(not n["no_l4"])}</td></tr>')
    g5.append(f'</tbody></table></div><p class="mini mut">{E(U["g5_note"])}</p></div>')
    out.append("".join(g5))
    out.append("</section>")
    return "".join(out)


WWOX_FOUNDATION_RESEARCH_URL = "https://www.wwox.org/current-research"


def render_footer(P: dict) -> str:
    U = UI_IT
    ft = P["cur"]["footer"]
    h = [f'<h2>{E(U["ft_h"])} ({E(U["ft_build"])} {E(ft["source"])})</h2><p>{E(U["ft_note_share"] if ft["source"] == "shareable" else U["ft_note_full"])}</p><h3>{E(U["ft_embedded"])}</h3><ul>']
    for e in ft["embedded"]:
        u = f' <a href="{E(e["url"])}" rel="noopener noreferrer">{E(e["url"])}</a>' if e.get("url") else ""
        n = f' ({e["rows"]} {E(U["ft_rows"])})' if e.get("rows") else ""
        h.append(f'<li><b>{E(e["label"])}</b>{n}: {E(str(e.get("licence") or ""))}. {E(str(e.get("attribution") or ""))}{u}</li>')
    h.append("</ul>")
    if ft["counts_only"]:
        h.append(f'<h3>{E(U["ft_counts"])}</h3><ul>')
        for e in ft["counts_only"]:
            h.append(f'<li><b>{E(e["label"])}</b>: {E(e["terms"])}' + (f'; {E(U["ft_version"])} {E(str(e["version"]))}' if e.get("version") else "") + "</li>")
        h.append("</ul>")
    if ft.get("identifiers"):
        h.append(f'<h3>{E(U["ft_idsrc"])}</h3><ul>')
        for e in ft["identifiers"]:
            u = f' <a href="{E(e["url"])}" rel="noopener noreferrer">{E(e["url"])}</a>' if e.get("url") else ""
            h.append(f'<li><b>{E(e["label"])}</b>: {E(str(e.get("licence") or ""))}. {E(str(e.get("attribution") or ""))}{u}</li>')
        h.append("</ul>")
    if ft.get("class_b"):
        h.append(f'<h3>{E(U["ft_classb"])}</h3><p class="mini">{E(U["ft_classb_note"])}</p><ul>')
        for e in ft["class_b"]:
            h.append(f'<li><b>{E(e["label"])}</b>: {E(str(e.get("licence") or ""))}. {E(str(e.get("credit") or ""))}. {E(U["ft_classb_where"])} <code>{E(str(e.get("path") or ""))}</code></li>')
        h.append("</ul>")
    h.append(f'<p class="mini">{E(U["ft_ids"])}</p>')
    h.append(f'<p class="mini foundation"><a href="{WWOX_FOUNDATION_RESEARCH_URL}" rel="noopener noreferrer">{E(U["ft_found_link"])}</a></p>')
    return "".join(h)


# ------------------------------------------------------------------ IT8 P9: provisional, explainable, updatable ranking of the interventions
RANK_DIR = "ranking_it8_p9_20261029"
RK_GROUP_IDS = ["G1", "G2a", "G2b", "G3", "G4a", "G4b", "G5", "GU"]
RK_CLASSES = ["ORD", "WEAK", "INSUFF", "EXCL"]
RK_VIEWS = ["general", "broad", "partial"]
RK_TYPES = ["molecule", "class_of_molecules", "diet", "gene_therapy", "tool_compound", "tool_compound_and_class", "mechanism_probe"]
RK_ORIGINS = ["known_track_before_it9", "generated_in_it9", "generated_in_it10", "generated_in_it11", "reference_or_control"]
RK_NX = ["NX1", "NX2", "NX3"]
RK_LINKS = ["effect_observed_in_wwox_system", "directionally_compatible_documented_action", "documented_association_target_listed", "other_disease_precedent_only", "other_disease_precedent_plus_wwox_case_level_signal", "card_inference_by_mechanism_no_catalogue_row", "computational_prediction_generated_in_it9"]
RK_EVQ = ["favourable_with_comparator_may_rest_on_one_row", "favourable_thin", "favourable_thin_specificity_uncertain", "contested", "no_wwox_test_target_supported", "no_wwox_test_target_hypothesis", "weak_pertinence_or_outside_counter", "premise_missing"]


def rk_proposal_skeleton(u: dict) -> dict:
    """Shareable edition: a generated proposal is known from catalogue rows and qualification text that carry third-party names and values; only its state, type, origin, class and group stay."""
    w = "withheld in this edition (names and values of generated proposals are in the full edition)"
    u = json.loads(json.dumps(u))
    u["label"] = f"{u.get('era', 'IT9')} {u['class_label'].lower()} ({u['unit_id']}): name withheld in this edition"
    for v in u["views"].values():
        if v.get("member"):
            v["evidence"]["text"] = w
            v["next"] = {"kind": v["next"]["kind"], "question": w, "would_change": w, "feasibility": w, "need": v["next"]["need"]}
            v["triggers"] = {"rise": w, "fall": w, "leave": w}
            v["main_limit"] = w
            v["counter_statements"] = []
    c = u["components"]
    c["M_mechanism"]["text"] = w
    c["T_transferability"]["transfer_limits"] = []
    c["P_pharmacology"] = {"state": "qualified in " + u.get("era", "IT9") + "; " + w, "potency_with_assay_context": w, "human_exposure": w, "brain_penetration": w, "record": c["P_pharmacology"]["record"]}
    c["X_counter_evidence"]["tags"] = []
    c["U_uncertainty"]["unknown"] = [w]
    c["U_uncertainty"]["text"] = "no WWOX-system result of the compound"
    u["member_evidence"] = [dict(m, member="proposal (name withheld)", what="no WWOX-system assertion attributed to this member") for m in u["member_evidence"]]
    u["evidence_level_note"] = {"of_molecule": "no WWOX-system result of the compound (proposed, not performed)", "of_mechanism_or_class": "the WWOX-side link is a seed observation", "untested_members": [], "attribution_rule": u["evidence_level_note"]["attribution_rule"]}
    u["evaluation_depth_text"] = u.get("era", "IT9") + " qualification record, no card"
    u["access"] = w
    u["merge_reason"] = ""
    return u


def rk_digest_ok(o) -> bool:
    return isinstance(o, dict) and o.get("summary", {}).get("schema") == "legend.wwox.ranking/1"


def validate_ranking(R: dict, cands: dict, need_ids: set) -> list[str]:
    """The page and the generated data must agree: every reference resolves and every headline count is recomputed from the units."""
    errs = []
    units = {u["id"]: u for u in R["units"]}
    if len(units) != len(R["units"]):
        errs.append("duplicate unit ids")
    seen = Counter(c for u in R["units"] for c in u["cards"])
    if set(seen) != set(cands) or any(n != 1 for n in seen.values()):
        errs.append(f"the units do not cover the cards exactly once: missing {sorted(set(cands) - set(seen))}, unknown {sorted(set(seen) - set(cands))}")
    for u in R["units"]:
        if u["class"] not in RK_CLASSES:
            errs.append(f"{u['id']}: unknown class {u['class']!r}")
        for obj, va in u["views"].items():
            if va.get("member") and va.get("group") not in RK_GROUP_IDS:
                errs.append(f"{u['id']}.{obj}: unknown group {va.get('group')!r}")
            if va.get("member") and va.get("lead_need") and va["lead_need"] not in need_ids:
                errs.append(f"{u['id']}.{obj}: need {va['lead_need']!r} does not exist")
            if va.get("member") and va.get("group") == "G1" and va.get("lead") != "F1":
                errs.append(f"{u['id']}.{obj}: G1 requires the F1 position")
        for p in u["pathways"]:
            if p["need"] not in need_ids:
                errs.append(f"{u['id']}: pathway need {p['need']!r} does not exist")
            if p["link_evidence"] not in RK_LINKS:
                errs.append(f"{u['id']}: unknown link evidence {p['link_evidence']!r}")
        # the group is a function of the card positions: recompute it from the page's own card data
        for c in u["cards"]:
            for nid, lk in (cands[c].get("links") or {}).items():
                got = next((p for p in u["pathways"] if p["need"] == nid), None)
                if got is None:
                    errs.append(f"{u['id']}: card {c} links {nid} but the unit has no pathway row")
    for view, s in R["selections"].items():
        for uid in s["top"]:
            if uid not in units:
                errs.append(f"selection {view}: unknown unit {uid}")
            elif s["groups"][uid] not in R["meta"]["selectable_groups"]:
                errs.append(f"selection {view}: {uid} stands in group {s['groups'][uid]}, which is not selectable")
        if len(s["top"]) > 10:
            errs.append(f"selection {view}: more than ten items")
        if set(s["top"]) & {a["id"] for a in s["apart"]}:
            errs.append(f"selection {view}: an item is both listed and apart")
    for u in R["units"]:
        if u["class"] != "EXCL" and u.get("unit_type") not in RK_TYPES:
            errs.append(f"{u['id']}: unit type {u.get('unit_type')!r} is not one of {RK_TYPES}")
        if u.get("origin") not in RK_ORIGINS:
            errs.append(f"{u['id']}: origin {u.get('origin')!r} is not one of {RK_ORIGINS}")
        for obj, va in u["views"].items():
            if va.get("member") and va.get("next_priority", {}).get("level") not in RK_NX:
                errs.append(f"{u['id']}.{obj}: no next-experiment priority")
        if u["class"] != "EXCL" and not u.get("member_evidence"):
            errs.append(f"{u['id']}: no member-level evidence table")
        ids = [i for m in u.get("member_evidence") or [] for i in m["assertion_ids"]]
        if len(ids) != len(set(ids)):
            errs.append(f"{u['id']}: one assertion is attributed to more than one member")
    for r in R.get("uncarded") or []:
        if r["class"] not in RK_CLASSES or (r["related_unit"] and r["related_unit"] not in units):
            errs.append(f"uncarded {r['item_id']}: invalid class or unit")
    n_rank = sum(1 for u in R["units"] if u["class"] != "EXCL")
    if R["meta"]["units_ranked"] != n_rank:
        errs.append(f"units_ranked {R['meta']['units_ranked']} != recomputed {n_rank}")
    cls = Counter(u["class"] for u in R["units"])
    if {k: cls.get(k, 0) for k in RK_CLASSES} != R["meta"]["by_class"]:
        errs.append("by_class does not match the units")
    return errs


def shareable_deepened_cases(cases: list[dict], allow: dict) -> list[dict]:
    """Shareable projection of the deepened cases (IT16 P7): own-text fields only, compound-and-action replaced by a class label written in the allowlist.
    A case without a class label is not exposed; a label or override for an unknown case, or a withheld field that is still listed, is a build error."""
    pol = allow.get("deepened_cases_shareable") or {}
    if not pol:
        return []
    withheld = set(pol.get("withheld_fields") or [])
    ids = {c["case_id"] for c in cases}
    for k in list(pol.get("class_labels") or {}) + list(pol.get("overrides") or {}):
        if k not in ids:
            raise SystemExit(f"stale deepened_cases_shareable entry (no such case): {k}")
    out = []
    for c in cases:
        lab = (pol.get("class_labels") or {}).get(c["case_id"])
        if not lab:
            continue
        ov = (pol.get("overrides") or {}).get(c["case_id"]) or {}
        for f in ov:
            if f in withheld or f not in c:
                raise SystemExit(f"deepened_cases_shareable override of a withheld or unknown field: {c['case_id']}.{f}")
        e = {k: ov.get(k, c[k]) for k in ("case_id", "level", "question", "system", "wwox_evidence", "counter_evidence", "next_experiment")}
        e["compound_action"] = lab
        out.append(e)
    return out


def build_ranking(dr: Path, cur: dict, source: str):
    """Projection of ranking_it8_p9_20261029/ranking.json into the page. Full edition: everything. Shareable edition: no catalogue member names, no status classes, no
    potency or exposure text from the pharmacological table, and only class-A access statements (openFDA NDC, MATRIX) per compound; the other access categories survive as counts."""
    p = dr / RANK_DIR / "ranking.json"
    if not p.exists():
        return None
    J = jload(p)
    if not rk_digest_ok(J):
        raise SystemExit(f"{RANK_DIR}/ranking.json has an unknown schema")
    full = source == "full"
    cands = {c["id"]: c for c in cur["cands"]}
    need_ids = {n["id"] for n in cur["needs"]}
    S = J["summary"]
    units = []
    for u in J["units"]:
        if not full and u["kind"] == "it9_proposal":
            u = rk_proposal_skeleton(u)
        views = {}
        for obj, va in u["views"].items():
            if not va.get("member"):
                views[obj] = {"member": False}
                continue
            ev = va["evidence"]
            views[obj] = {"member": True, "declared": va["declared"], "group": va["group"], "lead": va.get("lead"), "lead_need": va.get("lead_need"), "positions": va["positions"],
                          "contested": bool(va.get("contested")), "counter_needs": va.get("counter_needs") or [], "evq": va["evidence_quality"], "group_reason": va["group_reason"],
                          "evidence": {k: ev.get(k) for k in ("in_wwox", "carrier_of_position", "id", "text", "scope", "species", "genotype", "depth", "pmids", "other_favourable_wwox_assertions")} | {"flags": (ev.get("flags") or [])[:8]},
                          "next": {k: va["next"].get(k) for k in ("kind", "question", "would_change", "feasibility", "need")}, "triggers": va["triggers"], "main_limit": va["main_limit"],
                          "next_priority": va.get("next_priority"), "counter_statements": va.get("counter_statements") or [], "objective_note": va.get("objective_note") or "", "view_note": va.get("view_note") or "", "notes": va.get("notes") or [],
                          "lead_summary": va.get("lead_summary") or {}}
        comp = u["components"]
        ph = comp["P_pharmacology"]
        items = [i for i in u["access_items"] if full or i["licence_class"] == "A"]
        withheld = [i for i in u["access_items"] if not (full or i["licence_class"] == "A")]
        if full:
            acc_text = u["access"]
        elif items:
            acc_text = " | ".join(f"{i['member']}: {i['category']} ({i['jurisdiction']}; {i['source']}; {i['strength']}; {i['date']})" for i in items) + " -- descriptive listing evidence, not efficacy or safety"
            if withheld:
                acc_text += f" | {len(withheld)} further access statement(s) withheld in this edition (licence class B/C)"
        elif withheld:
            acc_text = f"{len(withheld)} access statement(s) withheld in this edition (licence class B/C); category counts only"
        else:
            acc_text = u["access"]
        pm = {"state": ph["state"], "record": ph["record"]}
        if ph.get("qualification"):
            pm["qualification"] = ph["qualification"] if full else [{"case": q["case"], "status": q["status"]} for q in ph["qualification"]]
        if full:
            pm.update({"potency_with_assay_context": ph["potency_with_assay_context"], "human_exposure": ph["human_exposure"], "brain_penetration": ph["brain_penetration"]})
        units.append({
            "id": u["unit_id"], "label": u["label"], "kind": u["kind"], "unit_type": u["unit_type"], "origin": u["origin"], "class": u["class"],
            "member_evidence": [{k: m[k] for k in ("member_type", "member_key", "tested_in_wwox_system", "wwox_assertions", "signs", "source_pmids", "depth", "assertion_ids", "outside_wwox_assertions")} |
                                ({"member": m["member"], "what": m["what"]} if (full or m["tested_in_wwox_system"] == "yes" or m["member_type"] == "class_level") else {"member": "untested member (name in the full edition)", "what": "no WWOX-system assertion attributed to this member"})
                                for m in u["member_evidence"]],
            "evidence_level": ({k: u["evidence_level_note"][k] for k in ("of_molecule", "of_mechanism_or_class", "attribution_rule")} | {"untested_members": u["evidence_level_note"]["untested_members"] if full else len(u["evidence_level_note"]["untested_members"])}), "class_reason": u["class_reason"], "cards": u["cards"], "tracks": u["tracks"], "goals": u["declared_goals"],
            "depth": u["evaluation_depth"], "depth_text": u["evaluation_depth_text"], "views": views, "merge_reason": u["merge_reason"],
            "comp": {"W": comp["W_wwox_evidence"], "M": {"text": comp["M_mechanism"]["text"], "l2": comp["M_mechanism"]["l2"], "opposed_needs": comp["M_mechanism"]["opposed_needs"], "n_families": len(comp["M_mechanism"]["families"])},
                     "T": comp["T_transferability"], "P": pm, "X": comp["X_counter_evidence"], "U": comp["U_uncertainty"]},
            "access": acc_text, "access_cats": sorted({i["category"] for i in items}) if not full else u["access_categories"],
            "pathways": [{k: p_[k] for k in ("need", "thread", "objective", "need_direction", "position", "position_by_card", "same_need_conflict", "link_evidence", "opposed_action", "wwox_observations_on_need")} for p_ in u["pathways"]],
            "members": ([{"name": m["name"], "family": m["family_id"], "roles": m["roles"], "status": m["status_class"], "twins": m["name_twins_not_merged"]} for m in u["members"]] if full else len(u["members"])),
            "pmids": u["pmids"], "receipts": u["receipts_on_cited_pmids"], "model_exclusions": u["model_exclusions"], "comparison_record": u["comparison_record"],
            "depth_of_benefit_sought": u["depth_of_benefit_sought"],
        })
    inv = S["inventory"]
    hist = []
    ch = dr / RANK_DIR / "changes.tsv"
    if ch.exists():
        rows = read_tsv(ch)
        by = {}
        for r in rows:
            d = by.setdefault(r["snapshot"], {"snapshot": r["snapshot"], "n": 0, "reasons": Counter(), "kinds": Counter()})
            d["n"] += 1
            d["reasons"][r["reason_class"]] += 1
            d["kinds"][r["kind_of_change"]] += 1
        hist = [{"snapshot": k, "n": v["n"], "reasons": dict(sorted(v["reasons"].items())), "kinds": dict(sorted(v["kinds"].items()))} for k, v in sorted(by.items())]
    trig = read_tsv(dr / RANK_DIR / "triggers.tsv")
    R = {
        "meta": {"as_of": S["as_of"], "rules_version": S["rules_version"], "order_digest": S["order_digest"], "needs_total": S["needs_total"], "units_total": len(units),
                 "units_ranked": S["units"]["ranked_interventions"], "by_class": {k: S["units"]["by_class"][v] for k, v in {"ORD": "EVALUATED AND ORDERABLE", "WEAK": "EVALUATED WITH WEAK PERTINENCE OR COUNTER-EVIDENCE", "INSUFF": "STILL INSUFFICIENTLY EVALUATED", "EXCL": "EXCLUDED FROM A SPECIFIC COMPARISON WITH REASON"}.items()},
                 "selectable_groups": [g for g in RK_GROUP_IDS if g in ("G1", "G2a", "G2b", "G3", "G4a")], "groups_en": {g: S["groups"][g] for g in RK_GROUP_IDS}, "classes_en": S["classes"],
                 "reason_classes": S["reason_classes"], "non_assessment_changes": S["non_assessment_changes"], "p3_note": S["p3_note"], "plain_statement": S["plain_statement"]},
        "units": units,
        # Curated pilot has full-edition member identities. Preserve the existing
        # shareable projection boundary rather than exporting catalogue-derived names.
        "matching_pilot": J.get("matching_pilot", []) if full else [],
        # IT16 P7: the full edition carries every field; the shareable edition carries the own-text fields with a class label instead of compound names
        # (allowlist key deepened_cases_shareable) and never external_precedent, pharmacology, its limits or the source paths.
        "deepened_cases": J.get("deepened_cases", []) if full else shareable_deepened_cases(J.get("deepened_cases", []), load_allowlist(dr)),
        "deepened_cases_n": len(J.get("deepened_cases", [])),
        # IT20 P6: "Principali indagini da portare avanti" (generated by the hypothesis branch; None while the key is absent -> "in preparazione" on the page)
        "investigations": investigations_view(J.get("investigations"), cur["cands"], full, load_allowlist(dr)),
        "investigations_context": investigations_context_view(J.get("investigations_context"), full),
        "investigation_comparators": comparators_view(dr, full),     # IT39 P10: comparators by investigation; names and details only in the full edition, counts in both
        "compound_view": credit_name_source(cur, compound_view(dr, full), load_allowlist(dr)),     # IT41 P9: short list of compounds and hypotheses by research order, kinds marked; names and registry notes only in the full edition
        "investigation_physiological": physiological_view(dr),     # IT40 P9: conditional physiological hypotheses by investigation (observed, hypothesised, alternatives, what strengthens, what weakens)
        "conditional_hypotheses": conditional_hypotheses_view(J.get("conditional_hypotheses"), cur["cands"], full, load_allowlist(dr)),
        "further_investigations": further_investigations_view(J.get("further_investigations"), cur["cands"], full, load_allowlist(dr)),
        # IT19 P6: full edition every field; shareable edition class labels, codes and counts only (no compound, ChEMBL action, record id, locator or note)
        "matching_direction": J.get("matching_direction", {}) if full else shareable_matching_direction(J.get("matching_direction", {})),
        "selections": {v: {"top": s["top"], "groups": s["top_groups"], "objective": s["top_objective"], "apart": [{"id": a["unit_id"], "group": a["group"], "objective": a["objective"]} for a in s["not_in_top_listed_apart"]], "n_listed": s["n_listed"], "cut_rule": s["cut_rule"]}
                       for v, s in S["selections"].items()},
        "inventory": {k: inv[k] for k in ("families", "records", "by_class", "by_first_order", "need_linked_families_q1_q2_q3", "need_linked_families_plus_units", "distinct_display_names_total", "distinct_display_names_in_q1",
                                          "q1_with_opposed_action_elsewhere", "mnet_usable_families", "msig_neural_families", "need_linked_by_access_category", "all_families_by_access_category")},
        "queue": {"compounds": S["deepening_queue_compounds"]},
        "it9": {"summary": S["it9"], "records": [dict(r) if full else {k: ("withheld" if k in ("compound", "decision") else v) for k, v in r.items()} for r in J.get("it9_records") or []]},
        "it10": {"summary": S.get("it10"), "records": [dict(r) if full else {k: ("withheld" if k in ("compound", "decision") else v) for k, v in r.items()} for r in J.get("it10_records") or []]},
        "uncarded": [({k: r[k] for k in ("item_id", "item", "kind", "class", "evaluation_depth", "provenance", "related_unit", "reason", "what_would_reopen", "source_pointers")} if full else
                      {"item_id": r["item_id"], "item": "item without a card (name withheld in this edition)", "kind": r["kind"], "class": r["class"], "evaluation_depth": r["evaluation_depth"], "provenance": r["provenance"],
                       "related_unit": r["related_unit"], "reason": "withheld in this edition (names and reasons of items without a card are in the full edition)", "what_would_reopen": "", "source_pointers": ""}) for r in J.get("uncarded") or []],
        "triggers": [{k: t[k] for k in ("trigger", "what", "detected_by", "re_evaluates", "reason_class_when_order_moves")} for t in trig],
        "history": hist,
    }
    errs = validate_ranking(R, cands, need_ids)
    if errs:
        raise SystemExit("the ranking is inconsistent with the cards and needs:\n  " + "\n  ".join(errs))
    return R


UI_IT8 = {
    "nav_ranking": "Ranking",
    "rk_h": "Provisional ranking of interventions by priority of verification",
    "rk_lead": "A first, explainable and updatable ordering of the interventions that LEGEND has identified so far. It expresses scientific promise and the priority of the next study. It is not a validated prediction of clinical benefit, not a probability of success, not a therapeutic recommendation and not medical advice.",
    "rk_not_h": "What it is not",
    "rk_not_1": "It is not a score: the groups are ordinal, have visible components and no hidden weight. No percentage is to be read as a probability of success.",
    "rk_not_2": "It is not a ranking of safety or efficacy: access (prescription, over the counter, supplement) is only a description of source, with date and jurisdiction.",
    "rk_not_3": "An intervention “still to be evaluated” is not “unpromising”: it is not at the bottom, it is in a separate group with the missing datum named.",
    "rk_not_4": "Evidence from other diseases supports a mechanism or an experiment, never a result in WWOX. The same evidence is not counted more than once (preprint, article, database, articles that cite it).",
    "rk_how_h": "How to read it",
    "rk_how_1": "The group (G1…GU) says how strong the reason is today to study the intervention further. Within a group there is a tie: the alphabetical order means nothing.",
    "rk_how_2": "Three views: general, broad and lasting recovery, partial benefit or bridge. The same intervention can sit in different groups because each view uses only the needs of its own aim; a strong result on symptoms does not cancel interest in a broad-recovery hypothesis, and vice versa.",
    "rk_how_3": "Track A/B (dependence on the variant or on the lesion) is a field separate from the group: depth of benefit and genetic applicability are different dimensions.",
    "rk_how_4": "An absent datum is “unknown”, not zero. Each count has its own denominator and is not a share of disease treated; linking more needs does not raise the group.",
    "rk_groups_h": "Priority groups",
    "rk_i_cstat": "Counter-evidence (claims from the needs record)", "rk_i_notes": "Notes",
    "rk_cov_note": "This view lists a single intervention because of a limit in test coverage, not of the field: only gene addition has been tried in a WWOX system.",
    "rk_g_G1": "G1 · Strongest case today, specific to WWOX (in the knockout mouse)", "rk_g_G2a": "G2a · Favourable but thin, WWOX outcome with limits of reading or design",
    "rk_g_G2b": "G2b · Favourable but thin, specificity uncertain or untested", "rk_g_G3": "G3 · Tried in a WWOX system: mixed, neutral or case-level results",
    "rk_g_G4a": "G4a · Hypothesis from the target, coherent action documented", "rk_g_G4b": "G4b · Hypothesis from the target, direction not established",
    "rk_g_G5": "G5 · Weak pertinence or counter-evidence from outside WWOX", "rk_g_GU": "GU · Not yet orderable: missing premise",
    "rk_gp_G1": "A favourable result in a WWOX system, read against an untreated group of the same genotype, with no flag blocking the position and no neutral or unfavourable results alongside (position F1: a reading-quality filter on the rows that support the position, which may be a single row; not a measure of the effect and not a recovery after onset).",
    "rk_gp_G2a": "A favourable result in a WWOX system with only limits of reading or design (uncontrolled, graph, a single experiment), with no neutral results alongside (position F2).",
    "rk_gp_G2b": "As G2a, but with a specificity flag: the effect also appears in wild type, or it is a tool compound, or a drug-by-genotype test is missing, or the wild-type arm is limited by the floor. Not having tested specificity is an unknown, never a clean reading; G2a versus G2b is not an order of efficacy (the source reports lithium better than ethosuximide, a single article, a single laboratory).",
    "rk_gp_G3": "Favourable and neutral or unfavourable results in WWOX side by side, or only a neutral result: the study serves to understand which one holds (positions C2, C1). The intervention is listed because it has been tried in a WWOX system, not because its favourable part is stronger than that of untried candidates; the class label describes the pertinence of the favourable part and is not a verdict.",
    "rk_gp_G4a": "No test of the intervention in WWOX; favourable support from outside WWOX; the need has observations in WWOX; an action coherent with the direction of the need is documented (position F3). The documented action does not by itself support the relevance to WWOX: the WWOX observation on the need may rest on another intervention.",
    "rk_gp_G4b": "As G4a but without a documented coherent action: direction uncertain, action unresolved or no identity in the catalogue (position F3).",
    "rk_gp_G5": "No signed result in WWOX, and a signal of harm or a neutral from outside WWOX with nothing favourable alongside, or a link by mechanism only (positions C3, P3).",
    "rk_gp_GU": "An abstention: a datum is missing before a test can be designed, or no linked need of this aim has a position. It is not a judgement of poor promise.",
    "rk_sel_note": "A selection lists at most ten interventions from groups G1, G2a, G2b, G3 and G4a, only when the evaluation supports them; never padded to reach ten. Ties stay whole. G4b and the following groups are listed separately.",
    "rk_ctl_view": "View", "rk_v_general": "General (the best group between the two aims)", "rk_v_broad": "Broad and lasting recovery", "rk_v_partial": "Partial benefit or bridge",
    "rk_f_class": "Class", "rk_f_group": "Group", "rk_f_track": "Track", "rk_f_need": "Need / pathway", "rk_f_access": "Access category", "rk_f_evq": "Quality of the evidence in WWOX", "rk_f_q": "Search", "rk_f_any": "all",
    "rk_f_q_ph": "name, card, need",
    "rk_btn_tsv": "Download TSV (visible rows)", "rk_btn_json": "Download JSON (full list)", "rk_btn_print1": "Print one page (A4)", "rk_btn_printall": "Print the whole section", "rk_btn_reset": "Reset the filters",
    "rk_count": "{n} of {m} interventions", "rk_f_noscope": "(none)",
    "rk_top_h": "Selection for the chosen view", "rk_top_none": "No intervention of this view is in a selectable group.", "rk_apart_h": "Listed separately (they are not “at the bottom”)", "rk_apart_note": "Group and reason are in the full table; a separate group is not a judgement of poor promise.",
    "rk_i_group": "Group", "rk_i_obj": "Research aim", "rk_i_track": "Applicability (Track)", "rk_i_access": "Access (descriptive: neither efficacy nor safety)", "rk_i_context": "Context",
    "rk_i_reason": "Main reason", "rk_i_evid": "Best pertinent evidence", "rk_i_limit": "Main limit", "rk_i_paths": "Needs and pathways", "rk_i_next": "Next useful experiment or check",
    "rk_i_rise": "It could rise if", "rk_i_fall": "It could fall if", "rk_i_leave": "It could leave the selection if", "rk_i_src": "Sources", "rk_i_date": "Evaluated on", "rk_i_depth": "Depth of evaluation",
    "rk_i_counter": "Counter-evidence on other needs of this aim", "rk_i_also": "In the other aim", "rk_i_feas": "Feasibility of the next step (separate from the biological promise)", "rk_i_class": "Class",
    "rk_pos_on": "position", "rk_none": "none", "rk_unknown": "unknown", "rk_not_member": "is not among the interventions of this aim",
    "rk_t_h": "Complete list", "rk_t_note": "All the interventions, including those that cannot be ordered: none is omitted. The group of each view is a result of the rule, not a hand-made choice.",
    "rk_t_unit": "Intervention", "rk_t_class": "Class", "rk_t_gen": "General", "rk_t_broad": "Broad recovery", "rk_t_part": "Partial or bridge", "rk_t_lead": "Leading position", "rk_t_evq": "Evidence in WWOX", "rk_t_ctr": "Counter-evidence",
    "rk_t_acc": "Access", "rk_t_depth": "Depth", "rk_t_track": "Track", "rk_t_cards": "Cards", "rk_yes": "yes", "rk_no": "no",
    "rk_c_h": "Components: the same dimensions as the module, without a score", "rk_c_note": "WWOX evidence, mechanistic coherence, transferability, pharmacology, counter-evidence, uncertainty. These are descriptions, not weights. Feasibility is separate.",
    "rk_c_W": "Evidence in WWOX", "rk_c_M": "Mechanistic coherence", "rk_c_T": "Transferability", "rk_c_P": "Pharmacology", "rk_c_X": "Counter-evidence", "rk_c_U": "Uncertainty: measured, hypothesised, unknown",
    "rk_c_rep": "Replication", "rk_c_ex": "Exclusions from the comparisons", "rk_c_sum": "Components, needs and pathways", "rk_c_merge": "Why it is a single entry", "rk_c_mem": "Compounds in the catalogue (merged by family; twins by name not merged)",
    "rk_c_members_n": "catalogue families linked",
    "rk_c_qual": "IT8 P3 pharmacological qualification (measurements by assay type, never aggregated: a binding or enzymatic measurement is not functional benefit)", "rk_c_qual_status": "Decision status", "rk_c_qual_nerv": "Nervous-system data", "rk_c_qual_ctr": "Counter signals", "rk_c_qual_unk": "Unknown signals",
    "rk_c_pot": "Potency in the assay context", "rk_c_exp": "Human exposure", "rk_c_brain": "Brain penetration", "rk_c_expl": "IT7 exploratory information (does not drive the ranking)",
    "rk_x_w": "neutral, harmful or mixed claims in WWOX systems", "rk_x_o": "neutral or harmful claims from outside WWOX", "rk_x_n": "entries of counter-evidence at need level (of the need, not of the intervention)", "rk_x_opp": "needs with a documented opposite action",
    "rk_p_h": "Needs and pathways involved", "rk_p_need": "Need", "rk_p_thread": "Thread", "rk_p_obj": "Aim", "rk_p_pos": "Position", "rk_p_link": "Type of link", "rk_p_opp": "Opposite action",
    "rk_p_den": "{n} linked needs out of {m}: a count of links, not a share of disease treated; it does not raise the group.",
    "rk_p_comp": "Computational prediction: none for this intervention. The IT7 pilot comparison was exploratory, deliberately excluded the curated cards and cannot by itself drive the ranking.",
    "rk_p_shared": "Needs shared with other interventions", "rk_p_conflict": "two cards of the same intervention have different positions on this need; the position that does not hide the counter-evidence remains",
    "rk_le_effect_observed_in_wwox_system": "effect observed in the relevant system", "rk_le_directionally_compatible_documented_action": "documented action compatible with the direction",
    "rk_le_documented_association_target_listed": "documented association (target listed)", "rk_le_other_disease_precedent_only": "other-disease precedent only", "rk_le_other_disease_precedent_plus_wwox_case_level_signal": "other-disease precedent plus a WWOX case-level signal",
    "rk_le_card_inference_by_mechanism_no_catalogue_row": "card inference by mechanism, no catalogue row",
    "rk_evq_favourable_with_comparator_may_rest_on_one_row": "favourable, with comparison group, may rest on a single row", "rk_evq_favourable_thin": "favourable, thin", "rk_evq_favourable_thin_specificity_uncertain": "favourable, thin, specificity uncertain",
    "rk_evq_contested": "contested", "rk_evq_no_wwox_test_target_supported": "no test in WWOX, target supported", "rk_evq_no_wwox_test_target_hypothesis": "no test in WWOX, hypothesis from the target",
    "rk_evq_weak_pertinence_or_outside_counter": "weak pertinence or outside counter-evidence", "rk_evq_premise_missing": "missing premise",
    "rk_cl_ORD": "EVALUATED AND ORDERABLE", "rk_cl_WEAK": "EVALUATED WITH WEAK PERTINENCE OR COUNTER-EVIDENCE", "rk_cl_INSUFF": "STILL INSUFFICIENTLY EVALUATED", "rk_cl_EXCL": "EXCLUDED FROM A SPECIFIC COMPARISON, WITH REASON",
    "rk_cl_ORD_t": "at least one linked need has a favourable position (F1, F2 or F3)", "rk_cl_WEAK_t": "evaluated at card level but every position is counter-evidence or a link by mechanism only",
    "rk_cl_INSUFF_t": "each card is an abstention or indicates no step: a datum is missing before a test; it is not placed at the bottom", "rk_cl_EXCL_t": "an endpoint axis with no candidate: it is not an intervention and there is nothing to order",
    "rk_inv_h": "Inventory: from the catalogue to the ordered interventions", "rk_inv_lead": "We start from the catalogue; a compound present only in a database has, by definition, no WWOX rationale. The families merge salts and relatives by structural key; twins by name are not merged and do not inflate the positions, because each intervention is a single entry.",
    "rk_inv_units": "Entries of the ranking", "rk_inv_units_n": "{u} entries mapped from {c} cards out of {c} (all covered once only): {x} excluded from a specific comparison, with reason; {r} not excluded and ranked, of which only a part is already evaluated sufficiently to be ordered. They are entries, not supported drugs",
    "rk_inv_fam": "Catalogue: {r} records, {f} families", "rk_inv_fam_note": "The families are an upper bound (the same drug may appear in two families). No family outside the entries above has a card: they are all “still insufficiently evaluated”, with the depth declared.",
    "rk_inv_q": "First ordering of the catalogue families (by existing annotations; it is not a ranking of promise)",
    "rk_q_Q1": "Q1 · target listed with action coherent with the direction, on a need with an evaluable direction (depth E1c)", "rk_q_Q2": "Q2 · target listed on a need of uncertain direction or unresolved action: exploration list only (E1)",
    "rk_q_Q3": "Q3 · linked only through a pathway member, counted separately (E1p)", "rk_q_Q4": "Q4 · documented action but no linked need of the module (E0a)", "rk_q_Q5": "Q5 · database record only (E0)", "rk_q_UNIT": "members of an entry already ordered (E3)",
    "rk_inv_of": "of", "rk_inv_names": "{n} distinct names in Q1 (after grouping by name and salt, for display only)", "rk_inv_access": "Access categories in the families linked to the needs (they overlap)",
    "rk_inv_opp": "Q1 families with an opposite action on another need", "rk_inv_queue": "Deepening queue: {n} Q1 compounds on needs with observations in WWOX, with approved status or access not unknown. If deepened they would enter as siblings of an existing entry, not as new positions.",
    "rk_inv_depth_h": "Declared depth of evaluation", "rk_inv_depth": "E4 card with readings beyond the abstract · E3 card with claims · E3q IT9 qualification record without a card · E2 abstention card · E1c/E1/E1p/E0a/E0 catalogue only (from most to least linked to the needs).",
    "rk_ev_h": "Evolution: how it changes and when", "rk_ev_lead": "The order is regenerated from a single command, with no new scheduler: without new information the result is identical byte for byte. Each version is a dated snapshot; when a group changes the reason is declared, and the entry of new compounds or the resolution of a tie are not mistaken for a change of judgement.",
    "rk_ev_asof": "Data as of", "rk_ev_rules": "Version rules", "rk_ev_digest": "Order digest", "rk_ev_snaps": "Recorded snapshots", "rk_ev_none": "none yet: the first snapshot fixes this order",
    "rk_ev_reasons": "Classes of reason for a change of evaluation", "rk_ev_non": "Changes that are not a change of judgement",
    "rk_r_new_evidence": "new evidence", "rk_r_counter_evidence": "counter-evidence", "rk_r_identity_correction": "identity correction", "rk_r_better_pharmacological_qualification": "better pharmacological qualification",
    "rk_r_context_change": "change of context", "rk_r_method_revision": "method revision", "rk_r_new_entry": "new compound entry", "rk_r_tie_resolution": "resolution of a tie",
    "rk_trg_h": "Which new developments prompt a re-evaluation", "rk_trg_note": "The new developments that prompt a re-evaluation of an intervention are detected by a fingerprint of its inputs; the fingerprint raises a flag, a reader decides. The existing daily radar flags the sources that changed.",
    "rk_trg_c_t": "New development", "rk_trg_c_d": "How it is detected", "rk_trg_c_r": "What is re-evaluated",
    "rk_one_h": "One-page summary", "rk_one_note": "The general selection and the two selections by aim on one A4 page. The full fields are in the cards above.",
    "rk_one_c_i": "Intervention", "rk_one_c_g": "Group", "rk_one_c_why": "Main reason", "rk_one_c_lim": "Main limit", "rk_one_c_chg": "What could change the position",
    "rk_plain_h": "Statement", "rk_p3": "IT7 exploratory information: the network and signature comparison (256 families) was neither detected nor excluded, deliberately excluded the curated cards and cannot by itself drive any position. No entry is ordered or reordered by it.",
    "rk_ty_h": "Type", "rk_ty_molecule": "molecule", "rk_ty_class_of_molecules": "class of molecules", "rk_ty_diet": "diet", "rk_ty_gene_therapy": "gene therapy / gene modality", "rk_ty_tool_compound": "tool compound",
    "rk_ty_tool_compound_and_class": "tool compound + class", "rk_ty_mechanism_probe": "mechanism probe (experiment, not treatment)",
    "rk_le_computational_prediction_generated_in_it9": "computational prediction generated in IT9 (seed engine), not an observation",
    "rk_it9_h": "Candidates qualified in IT9: generated proposals, references and discards", "rk_it9_lead": "The proposals generated in IT9 are distinct from the leads known before IT9 (“Origin” filter). A qualified record has a state: PROPOSAL KEPT (ordered as a proposal, never as a result), INCONCLUSIVE (still insufficiently evaluated: it is not at the bottom and is not a judgement of poor promise), DISCARDED (excluded from this comparison, with the reason: insufficient support for the chain or for the compound–target step, never “inactive”), REFERENCE ONLY (control or reference).",
    "rk_it10_h": "Candidates qualified in IT10 (NRF2 axes): generated proposals, references and discards", "rk_it10_lead": "Same states and same rule as the IT9 candidates; “CONDITIONAL” indicates a member of an entry with a card (the entry, not the record, has its own class). No IT10 candidate is a result in a WWOX system.", "rk_it10_n": "{n} qualified records in {d} entries",
    "rk_it9_s_CONDITIONAL": "conditional (member of an entry with a card)",
    "rk_it9_n": "{n} qualified records, {d} distinct compounds (JTE-151 has two records)", "rk_it9_state": "State", "rk_it9_count": "Records", "rk_it9_cls": "Class in the ranking",
    "rk_it9_s_KEEP": "proposal kept", "rk_it9_s_INCONCLUSIVE": "inconclusive", "rk_it9_s_DROP": "discarded", "rk_it9_s_REFERENCE": "reference only",
    "rk_it9_org": "Entries by origin", "rk_it9_rec_h": "List of records", "rk_it9_rec_withheld": "The compound names of the records with catalogue-only origin are in the full edition.",
    "rk_it9_c_id": "Record", "rk_it9_c_c": "Compound", "rk_it9_c_u": "Entry", "rk_or_h": "Origin", "rk_or_known_track_before_it9": "lead known before IT9", "rk_or_generated_in_it9": "generated in IT9", "rk_or_generated_in_it10": "generated in IT10", "rk_or_generated_in_it11": "generated in IT11", "rk_or_reference_or_control": "reference or control",
    "rk_nx_h": "Priority of the next experiment", "rk_nx_NX1": "NX1 · decisive", "rk_nx_NX2": "NX2 · informative", "rk_nx_NX3": "NX3 · low or neutral today",
    "rk_nxp_NX1": "The next discriminating experiment would change a decision (raise or stop).", "rk_nxp_NX2": "The next experiment resolves a limit; the decision shifts by one step at most.",
    "rk_nxp_NX3": "No discriminating step indicated, or the outcome could not change the decision before a premise exists.",
    "rk_f_type": "Type of intervention", "rk_f_origin": "Origin", "rk_f_nx": "Priority of the next experiment",
    "rk_three_h": "Three separate fields, readable on their own", "rk_three_1": "Biological promise: this is the group (G1…GU), computed from the positions; it contains neither the depth nor the priority of the next experiment.",
    "rk_three_2": "Depth of evidence: how much has been read and at what level (E0…E4); it does not enter the group.",
    "rk_three_3": "Priority of the next experiment (NX1…NX3): informative value = how much the next discriminating experiment would change a decision. It does not depend on how many times a candidate has been studied (a heavily studied candidate is not for that reason more promising, a little-studied one is not for that reason a discovery) nor on cost: cost and feasibility are a separate flag.",
    "rk_i_type": "Type and origin", "rk_i_promise": "Biological promise (group)", "rk_i_depthf": "Depth of evidence", "rk_i_nx": "Priority of the next experiment", "rk_i_stake": "What is being decided", "rk_i_feasf": "Feasibility flags (separate)",
    "rk_i_evmol": "Evidence of the molecule", "rk_i_evmech": "Evidence of the mechanism or class", "rk_i_untested": "Members not tried in a WWOX system",
    "rk_me_h": "Evidence by member (a result for a tool compound or for one member is not a result for the other members)", "rk_me_member": "Member", "rk_me_tested": "Tried in a WWOX system", "rk_me_what": "What", "rk_me_src": "Source (PMID)", "rk_me_depth": "Depth",
    "rk_me_type_molecule": "molecule", "rk_me_type_tool_compound": "tool compound", "rk_me_type_class_level": "class or mechanism level", "rk_me_type_diet": "diet", "rk_me_type_gene_therapy": "gene therapy", "rk_me_type_class_of_molecules": "class",
    "rk_me_type_tool_compound_and_class": "tool compound and class", "rk_me_type_molecule_unit": "molecule",
    "rk_denom_groups": "entries per group and view", "rk_total": "Total",
    "rk_unc_h": "Other interventions identified, without a card", "rk_unc_note": "Searched for, excluded or with a potentially opposite effect, but without a card: they are not ordered and are not at the bottom. Each has a class, a depth and what would reopen it. A search that abstains has not shown that the item is unpromising.",
    "rk_unc_c_i": "Item", "rk_unc_c_c": "Class", "rk_unc_c_d": "Depth", "rk_unc_c_r": "Reason and what would reopen it", "rk_unc_c_u": "Linked entry", "rk_unc_n": "{n} entries without a card",
}
UI_IT.update(UI_IT8)

# IT19 P6: matching direction, abstention and limits. Italian strings are data; codes come from the regenerated ranking.json (matching_direction).
UI_IT19 = {
    "md_h": "Matching direction, abstentions and limits",
    "md_badge": "EXPERIMENTAL",
    "md_lead": "For each need–intervention pair: the direction stated by the need, the documented action of the compound, the target level at which the source describes it, whether the relation is compatible, opposite or indeterminable, the reason for an abstention, the reference evidence with its independence, the datum that is missing and the useful next check.",
    "md_lim_h": "Limits (to be read first)",
    "md_lim_1": "Experimental capacity: retrospective comparison on a small reference chosen on purpose, not at random ({p} pairs selected out of {c} compounds; {d} with a determinate reference, {f} from a functional measurement and {k} from a class-level attribution). No general accuracy and no superiority of one method over the other.",
    "md_lim_2": "“Compatible” says only that the documented action goes in the direction that the need states. It is not research priority, not benefit in WWOX deficiency, and says nothing about safety or about whether that direction is the beneficial one.",
    "md_lim_3": "Unknown does not mean negative: the bounded search found nothing, and that is a statement about the search, not about the compound.",
    "md_lim_4": "An abstention leaves the row visible with action and reason: it removes a direction that the source record cannot support. On this selection it also removed a direction that the reference supports (a measurement on a single subunit): a field that would let a documented measurement restore it is still missing.",
    "md_lim_5": "The reference was built by a single actor who knew the earlier labels; the module part is generated by the code. {i} of the {d} determinate references are independent of the sources with which the module was built; agreement on the others is not an independent confirmation.",
    "md_how_h": "How to read",
    "md_how_1": "Compatible: the action goes in the direction stated by the need. Opposite: it goes in the contrary direction (a reason for exclusion, not for interest). Indeterminable: the module abstains and says why.",
    "md_how_2": "The target level says what the source is talking about: a single protein, a family, a complex, a group of complexes or a gene listed without a stated level. An action written for a broad group is not attributed to a single gene when fewer than half of the components are targets of the module.",
    "md_how_3": "The reference is determinate (compatible or opposite), indeterminable (the evidence exists but not at the required resolution, or is binding only) or unknown (nothing found).",
    "md_src_h": "Source of each value",
    "md_src_need": "direction of the need: needs register",
    "md_src_label": "action, target level, label and reason: active search path, regenerated coverage",
    "md_src_ref": "reference, type of measurement and independence: IT19 P5 comparison package",
    "md_src_before": "label before the group correction: module answers recorded in IT19 P5 before the correction",
    "md_need_h": "From the need to the interventions",
    "md_need_note": "All catalogue rows on the intervention targets of each need (rows, not families; excluded rows not counted), by outcome and by target level. A count of rows is not a share of the disease treated.",
    "md_c_need": "Need and stated direction", "md_c_rows": "Rows", "md_c_bylabel": "Outcome", "md_c_bylevel": "By target level", "md_c_abst": "Abstentions by reason",
    "md_pairs_h": "Pairs evaluated against the reference",
    "md_pairs_note": "Ordered by need. The outcome is that of the path active today; in brackets the outcome before the correction of the group records when it is different.",
    "md_c_pair": "Pair", "md_c_int": "Intervention and documented action", "md_c_lvl": "Target level", "md_c_rel": "Relation and reason", "md_c_ev": "Reference evidence", "md_c_miss": "Missing datum", "md_c_next": "Useful next check",
    "md_withheld_int": "name and action in the full local edition",
    "md_cmp_h": "From the intervention to the needs",
    "md_cmp_note": "For each compound evaluated, the needs touched and the outcome on each.",
    "md_cmp_withheld": "In this edition the compound names and the actions curated by ChEMBL are not reported (licence and sharing rules): the search from the intervention to the needs, with names and actions, is in the full local edition. Counts and classes remain here.",
    "md_counts": "{p} pairs: {a} compatible, {o} opposite, {x} abstentions; reference: {rc} compatible, {ro} opposite, {ri} indeterminable, {ru} unknown. Agreement on the pairs with a determinate direction and reference: {ag} of {ad}; no disagreement found on a selection built to find some. The correction of the group records changed {g} pairs.",
    "md_before": "before the correction",
    "md_mixed": "mixed rows: some catalogue rows of the pair have a direction, the others abstain for the reason given",
    "md_of": "of", "md_comp": "components in the module", "md_why": "Reason", "md_none": "—",
    "md_mkind_functional": "functional measurement", "md_mkind_class_level": "class-level attribution", "md_mkind_none": "no usable measurement",
    "md_lab_compatible": "compatible", "md_lab_opposite": "opposite", "md_lab_abstained": "indeterminable (abstention)",
    "md_ref_compatible": "compatible", "md_ref_opposite": "opposite", "md_ref_indeterminable": "indeterminable", "md_ref_unknown": "unknown (not negative)",
    "md_ind_independent": "independent of the sources of the module", "md_ind_partly_shared": "partly shared with the sources of the module", "md_ind_shared": "shared derivation (the same source cited by the mechanism)", "md_ind_not_applicable": "not applicable", "md_ind_unclassified": "not classified",
    "md_agr_asserted_and_agrees": "the module states a direction and the reference agrees",
    "md_agr_asserted_and_disagrees": "the module states a direction and the reference contradicts it",
    "md_agr_asserted_reference_not_determinate": "the module states a direction that the reference cannot yet confirm",
    "md_agr_abstained_reference_determinate": "the module abstains although the reference has a direction",
    "md_agr_abstained_reference_not_determinate": "the module abstains and the reference has no direction either",
    "md_next_measure_in_wwox_system": "measure in a WWOX system (pharmacological compatibility is not benefit)",
    "md_next_reopen_only_if_need_direction_changes": "none: excluded by direction; reopen only if the direction stated by the need changes",
    "md_next_sourced_per_gene_override": "a documented per-gene correction with a receipt, still missing in the module, would allow the measurement on the subunit to restore the direction",
    "md_next_measure_target_to_need_coupling": "measure in a WWOX system the link between the activity of the target and the quantity of the need (today inferred, not measured)",
    "md_next_measure_at_required_resolution": "a functional measurement at the resolution at which the need is written (subtype or subunit indicated)",
    "md_next_extend_bounded_search": "extend the bounded search (primary pharmacology): nothing found does not mean nothing to be found",
    "md_next_reconcile_source_and_module": "reconcile the source of the module with the reference",
    "md_rs_determinate_functional": "functional measurement on the target",
    "md_rs_determinate_class_level": "class-level attribution (review, clinical endpoint or in vivo pharmacology)",
    "md_rs_determinate_class_level_source_conflict": "class-level attribution with conflicting sources (conflict recorded, not resolved)",
    "md_rs_indeterminable_binding_only": "binding only: no direction on a channel",
    "md_rs_indeterminable_binding_only_other_channel_type": "binding only, and on another channel type",
    "md_rs_indeterminable_family_level_only": "family level only, not the requested gene",
    "md_rs_indeterminable_other_channel_type_only": "measurements only on another channel type",
    "md_rs_indeterminable_target_outside_need_genes": "the measured target is not among the genes of the need",
    "md_rs_unknown_no_channel_measurement_found": "no measurement on the channel found",
    "md_rs_unknown_no_source_in_bounded_search": "no source in the bounded search",
    "abst_group_record_mostly_outside_module_targets": "group record: most of the components are not module targets, so the only curated action is not attributed to this gene",
    "abst_group_counts": "group record: {i} of {n} components are module targets; the only curated action is not attributed to this gene",
    # IT20 P2: una riga ripubblicata da una banca dati terza porta l'azione ma non il record originale né il suo livello
    "abst_republished_claim_level_not_carried": "row republished from another database: it carries the action but neither the original record nor its level, so the direction is not attributed to this gene",
    "abst_need_direction_not_evaluable": "the direction of the need is uncertain or one of modulation: exploration only",
    "abst_not_an_intervention_target": "the gene is not an intervention target of this need",
    "abst_action_not_stated": "the source does not state whether the action increases or reduces activity",
    "abst_no_coupling_row": "no row links the activity of the target to the quantity of the need",
    "abst_coupling_not_measured": "the link between target and need is inferred, not measured in a WWOX system",
    "abst_excluded_source_artefact": "row excluded: source artefact or identity risk",
    "lvl_single_protein": "single protein", "lvl_protein_family": "protein family", "lvl_protein_complex": "defined complex", "lvl_protein_complex_group": "group of complexes",
    "lvl_selectivity_group": "selectivity group", "lvl_protein_protein_interaction": "protein–protein interaction", "lvl_chimeric_protein": "chimeric protein",
    "lvl_protein_nucleic_acid_complex": "protein–nucleic acid complex", "lvl_other_chembl_target_type": "other target type", "lvl_gene_listing": "gene listed (level not stated by the source)",
    "tc_lvl": "Target level",
    "md_raw_reason": "reason as written by the code (technical text in English)", "md_locator": "type of measurement and location in the source",
    "tc_lvl_note": "The level is that of the source record; an action on a broad group is not a measurement on the single gene. An abstention explains why the direction is not attributed.",
}
UI_IT.update(UI_IT19)

# ------------------------------------------------------------------ IT20 P6: quick guide, reproducible funnel, explorer (need <-> compound), evidence classes
# The evidence class of a card x need link is read from facts the view already computed (never a new rule): a signed result of the intervention in a
# WWOX system exists -> measurement; otherwise outside-WWOX rows exist (other disease, safety, label, target assay) -> inference by transfer; otherwise
# the link rests on mechanism only -> hypothesis. A card whose rows carry no kind is "not classified".
EVCLASS = ("mis", "inf", "ipo")
UI_IT20 = {
    "qk_h": "At a glance: where to start",
    "qk_lead": "Three questions, in the order in which it is useful to ask them: which biological threads already have something measured in WWOX, which interventions deserve a study and why, what is still missing. No entry is a probability of benefit or a ranking of treatments.",
    "qk_ev_h": "What type of evidence: three classes, always with the word next to the symbol",
    "ev_mis": "Measurement in WWOX", "ev_mis_txt": "a signed result of the intervention exists in a WWOX system (animal, cells, clinical cases); it may be weak or uncontrolled.",
    "ev_inf": "Inference from outside WWOX", "ev_inf_txt": "no result in WWOX; the support or the counter-signal comes from other diseases, from safety or label data, or from a target assay.",
    "ev_ipo": "Hypothesis", "ev_ipo_txt": "nothing measured for this intervention on this need: the link is by mechanism only.",
    "ev_unk": "Unclassified", "ev_unk_txt": "the type of evidence is not recorded: it is not a negative datum.",
    "qk_rule": "Rule: the class is read from the facts already computed for each card–need link; it is not a new score.",
    "qk_th_h": "Biological threads: what supports, what weakens, what is missing",
    "qk_th_note": "Each cell counts card–need links of the thread (an intervention linked to two needs counts twice). Order of the threads as in the register, not a ranking. Coverage counts needs of the thread with at least one observation in a WWOX system: it is not the share of disease treated.",
    "qk_c_thread": "Thread", "qk_c_mis": "With a measurement in WWOX", "qk_c_inf": "Inference only, from outside WWOX", "qk_c_ipo": "Hypothesis only",
    "qk_c_counter": "Counter-evidence to clarify (C)", "qk_c_cov": "Needs with a WWOX observation", "qk_c_go": "Explore",
    "qk_cov_fmt": "{a} of {b} needs", "qk_links": "links", "qk_go": "open",
    "qk_iv_h": "Interventions to study first, and why",
    "qk_iv_note": "Links with a favourable result already measured in a WWOX system (F1, F2) appear here. Grouped by type of reason; alphabetical within a group. The other interventions, with support only from outside WWOX or with counter-evidence, are in the exploration below.",
    "qk_iv_need": "Need", "qk_iv_why": "Why it has priority", "qk_iv_against": "What weakens it", "qk_iv_missing": "Measurement that is missing", "qk_iv_next": "Next named test",
    "qk_iv_ctr": "{n} counter-evidence entries in the card; {r} neutral or harmful results in the relevant rows",
    "qk_iv_none": "no counter-evidence entry recorded in the card (absence of a record, not absence of risk)",
    "qk_iv_rest": "Other links: {f3} with support only from outside WWOX (F3), {c} with counter-evidence to clarify (C), {p} with a missing premise (P).",
    "qk_more": "Full reading: dates, perimeter and how to read the page",
    "fu_h": "From the catalogue to the next test: how many compounds reach each step",
    "fu_lead": "Each step has its own unit and its own denominator; the numbers of different steps are not added up and are not compared as a single number. The bar shows the share of the denominator of the step itself.",
    "fu_src": "Reproducible counts: table of the IT18 P2 package (catalogue_funnel_it18_p2_20261101), regenerated offline by its counting script on the existing rules of the module.",
    "fu_s1": "1. Catalogued", "fu_s2": "2. Usable by the method", "fu_s3": "3. Actually evaluated", "fu_s4": "4. Relevant to a need", "fu_s5": "5. Ready for a named test",
    "fu_S0": "source entries in the catalogue (a salt, a stereoisomer, a source-only row each count once)",
    "fu_S1": "compounds with reconciled identity (family with at least one ChEMBL record) out of the total number of families",
    "fu_S2": "compounds with a curated human mechanism with a determinate direction (increases or reduces), not excluded by an anti-artefact rule",
    "fu_S2w": "for comparison, broader rule (any source with a sign): not a step of the chain",
    "fu_S3": "usable compounds that are in a card or in a ranking unit",
    "fu_S3u": "ranking units with at least one catalogue family",
    "fu_S4m": "compound–need pairs with a comparable direction (compatible or opposite) in the module comparison; the denominator counts the pairs linked by identifier to an intervention target of a need, over all reconciled compounds: this step is not nested in the previous one",
    "fu_S4": "unit–need pairs of the ranking with a compatible or opposite comparison possible",
    "fu_s5_na": "Not measured in the compound–need unit: no reproducible table says how many of these pairs have a named test. It is not replaced with counts of source rows.",
    "fu_s5_other": "In a different unit (cards, not compounds): {a} of {b} non-abstention cards name a next step; {c} of {d} needs have an entry in the work plan.",
    "fu_unit_record": "records", "fu_unit_family": "families", "fu_unit_pair": "pairs", "fu_unit_unit": "units",
    "fu_of": "of", "fu_noden": "no denominator: it is the starting point", "fu_side": "aside, outside the chain",
    "fu_read": "Reading: the catalogue has many entries, but the comparison method can use only a small part of them and still fewer have been evaluated. The number of entries says little about the reach of the method.",
    "xp_h": "Explore: from a need to the interventions, or from a compound to its needs",
    "xp_lead": "Choose a need to see targets, linked interventions and what supports or weakens them; or choose a compound or intervention to see actions, linked needs, counter-evidence and gaps.",
    "xp_need": "From a need", "xp_cand": "From a compound or intervention", "xp_pick": "choose…",
    "xp_graph_h": "Need – target – action – compound links",
    "xp_graph_note": "Solid line: measurement in WWOX; dashed: inference from outside WWOX; dotted: hypothesis. Thin grey: target declared by the needs register. The table below the graph says the same things in words.",
    "xp_noscript": "This exploration requires JavaScript; the same information is in the cards and in the navigation by need further down.",
    "xp_targets": "Declared targets of the need", "xp_target": "Target", "xp_targets_none": "no molecular target listed (the need is defined on a function or a phenotype)",
    "xp_dir": "Intended direction", "xp_obs": "Observations in WWOX systems", "xp_need_counter": "What argues against, on the need",
    "xp_cards_for_need": "Interventions linked to this need", "xp_no_cards": "no card links this need",
    "xp_actions": "Documented actions on the targets",
    "xp_actions_withheld": "The actions of the compound on the targets come from databases whose content is not redistributable in this version (ChEMBL CC BY-SA 3.0, DGIdb): they are in the complete local version. Here the card–need link is the one declared by the card.",
    "xp_actions_none": "no action on a target of the need recorded in the catalogue for this card",
    "xp_extra": "other fields of the source",
    "xp_needs_of_card": "Linked needs and reason for the priority", "xp_counter": "Counter-evidence and opposing signals",
    "xp_gaps": "Gaps: what is not known", "xp_next": "Next named test", "xp_access": "Access and jurisdiction",
    "xp_access_note": "Access category as declared by the source, with the country when known; a historical approval does not prove current availability and the absence of data does not mean “not accessible”. Dietary interventions remain complex interventions.",
    "xp_open_card": "open the full card", "xp_status": "Status of the card", "xp_ev": "Type of evidence", "xp_pos": "Position",
    "xp_res_rows": "pertinent rows: {w} in WWOX, {o} outside WWOX; {n} neutral, {h} of harm",
    "xp_table_h": "The same links, as text", "xp_from": "from", "xp_to": "to", "xp_kind": "type of link",
    "xp_k_target": "declared target", "xp_k_action": "documented action", "xp_k_link": "link declared by the card",
    "xp_future": "Fields that the engine is adding (original source and republishing source, effective level of the target, specific evidence) appear here on their own when present in the data.",
    "xp_unknown": "unknown",
    "nav_start": "At a glance", "nav_explore": "Explore the links", "nav_funnel": "Funnel",
}
UI_IT.update(UI_IT20)


def link_evclass(l: dict) -> str:
    """Evidence class of one card x need link, read from the facts the position rule already computed (see EVCLASS)."""
    if l.get("result") and l["result"] != "none":
        return "mis"
    if (l.get("n_o") or 0) > 0:
        return "inf"
    return "ipo"


def ev_chip(cls: str, n: int | None = None) -> str:
    """Evidence-class chip: glyph + word + border style; colour never carries the meaning alone."""
    g = {"mis": "●", "inf": "◇", "ipo": "?", "unk": "–"}[cls]
    return f'<span class="ev ev-{cls}" title="{E(UI_IT["ev_" + cls + "_txt"])}"><span class="gl" aria-hidden="true">{g}</span>{E(UI_IT["ev_" + cls])}' + (f' ×{n}' if n is not None else "") + '</span>'


FUNNEL18_DIR = "catalogue_funnel_it18_p2_20261101"
FUNNEL18_STEPS = ("S0", "S1", "S2", "S2w", "S3", "S3u", "S4", "S4m")


def load_funnel18(dr: Path) -> dict:
    """IT20 P6: the reproducible catalogue funnel of IT18 P2 (funnel.tsv, written by its funnel.py). A missing step, a non-integer or a chain whose
    denominators do not nest fails the build; the view never recomputes or patches a count."""
    p = dr / FUNNEL18_DIR / "funnel.tsv"
    if not p.exists():
        return {}
    rows = {r["step"]: r for r in read_tsv(p)}
    errs = [f"step {s} missing" for s in FUNNEL18_STEPS if s not in rows]
    out = {}
    for s in FUNNEL18_STEPS:
        r = rows.get(s)
        if not r:
            continue
        try:
            out[s] = {"count": int(r["count"]), "of": int(r["of"]) if str(r.get("of") or "").strip() else None, "unit": r["unit"]}
        except ValueError:
            errs.append(f"step {s}: count or denominator is not an integer")
    if not errs:
        if out["S2"]["of"] != out["S1"]["count"] or out["S3"]["of"] != out["S2"]["count"] or out["S2w"]["of"] != out["S1"]["count"]:
            errs.append("denominators do not nest (S2 of S1, S3 of S2, S2w of S1)")
        if any(v["of"] is not None and v["count"] > v["of"] for v in out.values()):
            errs.append("a count exceeds its denominator")
    if errs:
        raise SystemExit(f"{FUNNEL18_DIR}/funnel.tsv is invalid:\n  " + "\n  ".join(errs))
    return out


def render_funnel18(P: dict) -> str:
    """Five stages, each with its own unit and denominator; stage 5 is stated as not measured in the chain's unit (never substituted)."""
    S = P["cur"]["selection"]
    F = S.get("it18_funnel") or {}
    if not F:
        return ""
    U = UI_IT
    unit = {"catalogue record": U["fu_unit_record"], "family": U["fu_unit_family"], "family-need pair": U["fu_unit_pair"], "unit-need pair": U["fu_unit_pair"], "ranking unit": U["fu_unit_unit"]}

    def ind(sid, side=False):
        x = F[sid]
        u = unit.get(x["unit"], x["unit"])
        if x["of"]:
            p = 100.0 * x["count"] / x["of"]
            barw = max(0.6, p)
            bar = f'<span class="fu-bar" aria-hidden="true"><span style="width:{barw:.1f}%"></span></span>'
            num = f'{numit("fu." + sid, x["count"])} {E(u)} <span class="mut">{E(U["fu_of"])} {E(fmt_it(x["of"]))} ({E(pct_it(round(p, 1)))})</span>'
        else:
            bar, num = "", f'{numit("fu." + sid, x["count"])} {E(u)} <span class="mut">({E(U["fu_noden"])})</span>'
        return (f'<div class="fu-ind{" fu-side" if side else ""}" data-step="{E(sid)}">' + (f'<span class="fu-tag">{E(U["fu_side"])}</span> ' if side else "")
                + f'<div class="fu-num">{num}</div>{bar}<div class="mini">{E(U["fu_" + sid])}</div></div>')
    ready = next((s for s in S["steps"] if s["id"] == "ready"), {"indicators": []})
    rd = {i["id"]: i for i in ready["indicators"]}
    cn, nd = rd.get("cards_next", {}), rd.get("needs_plan", {})
    n_abst = sum(1 for c in P["cur"]["cands"] if c["abstention"])
    stages = [("fu_s1", ind("S0") + ind("S1")), ("fu_s2", ind("S2") + ind("S2w", True)), ("fu_s3", ind("S3") + ind("S3u", True)),
              ("fu_s4", ind("S4m") + ind("S4")),
              ("fu_s5", f'<div class="fu-ind fu-na" data-step="S5"><div class="fu-num"><b>{E(U["xp_unknown"])}</b></div><div class="mini">{E(U["fu_s5_na"])}</div>'
                        f'<div class="mini">{E(U["fu_s5_other"].format(a=cn.get("records"), b=(cn.get("den_records") or 0) - n_abst, c=nd.get("records"), d=nd.get("den_records")))}</div></div>')]
    body = "".join(f'<li class="fu-stage"><h4>{E(U[k])}</h4>{v}</li>' for k, v in stages)
    return (f'<section id="funnel-it20" aria-labelledby="h-fu"><h2 id="h-fu">{E(U["fu_h"])}</h2><p class="lead">{E(U["fu_lead"])}</p>'
            f'<ol class="fu">{body}</ol><p class="mini">{E(U["fu_read"])}</p><p class="mini mut">{E(U["fu_src"])}</p></section>')


COMPARATORS_FILE = "comparators_it39_20261109/output/comparators.tsv"


def comparators_view(dr: Path, full: bool) -> dict:
    """IT39 P10: the comparator table (built from repository files, spot-checked) as {inv_id: {functional, mechanism, items}}. The shareable edition carries the two counts only (the names of
    compounds stay out of it); the full edition carries every row with its role, target and action, selectivity limits and source. Absent file: an empty map and the page says so."""
    fp = Path(dr) / COMPARATORS_FILE
    if not fp.exists():
        return {}
    out: dict = {}
    with open(fp, encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            d = out.setdefault(r["inv_id"], {"functional": 0, "mechanism": 0, "items": []})
            d["functional" if r["role"] == "functional_outcome" else "mechanism"] += 1
            if full:
                d["items"].append({k: r[k] for k in ("comparator", "role", "target_and_action", "selectivity_limits", "what_it_separates", "what_it_does_not_separate", "source_file_and_row")})
    return out


PHYSIO_FILE = "generation_it40_20261109/reader_view.tsv"
PHYSIO_FIELDS = ("label", "observed", "hypothesised", "alternatives", "strengthen", "weaken")


def physiological_view(dr: Path) -> dict:
    """IT40 P9: conditional physiological hypotheses by investigation ({inv_id: [rows]}), from the reader-view table whose every row cites its source rows in the packages.
    No compound name and no gene arc is in the table, so both editions carry it whole. Absent file: an empty map and the page shows nothing."""
    fp = Path(dr) / PHYSIO_FILE
    if not fp.exists():
        return {}
    out: dict = {}
    with open(fp, encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            out.setdefault(r["inv_id"], []).append({k: r[k] for k in ("hyp_id",) + PHYSIO_FIELDS + ("source_rows",)})
    return out


COMPOUND_FILE = "generation_it41_20261109/compound_view.tsv"
COMPOUND_KINDS = ("control", "probe", "known_requalified", "emerged", "unresolved", "weakened")
COMPOUND_TEXT = ("label", "action", "rationale", "open_premise", "counter", "next_test", "moves")
COMPOUND_ORIGINS = ("carded_lever", "relation_search", "physiological_hypothesis", "comparison_package")   # IT43 P6: where the hypothesis came from
COMPOUND_WHERE = ("in_silico", "laboratory", "both", "in_silico_then_laboratory")
IDENTITY_JOIN_FILE = "generation_it41_20261109/compound_identity_join.tsv"
NO_IDENTITY_STATES = ("NO_IDENTITY_ROW", "NOT_FOUND_BY_NAME")   # a name that reaches no record is not a verified identity


NAME_WD_FILE = "view/name_source_wikidata.tsv"      # HE43 H5: English labels from Wikidata (CC0), joined by ChEMBL id (framework/scripts/name_source_wikidata.py)
IDENTITY_TABLE_FILE = "identity_it41_20261109/identity_table.tsv"
WD_SOURCE_KEY = "Wikidata label (CC0)"


def _parent_key(name: str):
    import compound_identity as ci     # the identity component's own split into parent, stereo/isotope qualifier and salt: no second normalizer here
    f = ci.parent_form(name)
    return f["key"], f["stereo_isotope"]


def _salt(name: str) -> str:
    import compound_identity as ci
    return ci.parent_form(name)["salt"]


def _item_chembl_ids(dr: Path) -> dict:
    """item_id -> [(name, ChEMBL id)] for names with an EXACT identity link, exactly one ChEMBL id in the identity table, and a row that is not ID_NOT_RESOLVED (an id the ChEMBL release does not hold is
    not carried to another source or to a link). Absent files: an empty dict."""
    tbl = Path(dr) / IDENTITY_TABLE_FILE
    jf = Path(dr) / IDENTITY_JOIN_FILE
    if not (tbl.exists() and jf.exists()):
        return {}
    ids_of, unresolved = {}, set()
    with open(tbl, encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            found = {x.strip() for c in (r["record_chembl_refs"], r["declared_chembl_id"]) for x in c.replace(";", ",").split(",") if x.strip().startswith("CHEMBL")}
            ids_of.setdefault(r["query_name"].strip().lower(), set()).update(found)
            if r.get("evidence_level") == "ID_NOT_RESOLVED":      # HE44 H4: an id the ChEMBL release does not hold must not carry a name from another source
                unresolved.add(r["query_name"].strip().lower())
    out = {}
    with open(jf, encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            k = r["name"].strip().lower()
            ids = sorted(ids_of.get(k, ()))
            if r.get("link") != "EXACT" or k in unresolved or len(ids) != 1:       # none, several (a name that reaches two records) or unresolved: left alone
                continue
            if (r["name"], ids[0]) not in out.setdefault(r["item_id"], []):
                out[r["item_id"]].append((r["name"], ids[0]))
    return out


def compound_public_names(dr: Path) -> dict:
    """HE43 H5: item_id -> [{label, qid, chembl_id}] for the compounds of compound_view whose name a class-A source states: the identity link, the identity table's ChEMBL id and a Wikidata item that carries
    that id (property P592), never name similarity and never a qualified or proposed form. A compound without a Wikidata item stays unnamed, and so does one whose Wikidata label is not the table's bare name
    (a code name, a salt form or a misspelling is not shown). Absent files: an empty dict."""
    wd = Path(dr) / NAME_WD_FILE
    if not wd.exists():
        return {}
    label = {}
    with open(wd, encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if r["state"] == "LABEL":
                label[r["chembl_id"]] = r
    out = {}
    for item, pairs in _item_chembl_ids(dr).items():
        for name, cid in pairs:
            row = label.get(cid)
            if not row or _parent_key(row["label"]) != _parent_key(name) or _salt(row["label"]):
                continue
            entry = {"label": row["label"], "qid": row["qid"], "chembl_id": cid}
            if entry not in out.setdefault(item, []):
                out[item].append(entry)
    return out


def compound_public_links(dr: Path) -> dict:
    """HE44 H8: item_id -> sorted ChEMBL ids of its compounds, shown as links to the source record (an identifier, class C: no ChEMBL content is embedded). It is what stays when a name is not allowed."""
    return {item: sorted({cid for _, cid in pairs}) for item, pairs in _item_chembl_ids(dr).items()}


def compound_identity_states(dr: Path) -> dict:
    """IT42 P1: the identity join (Harness identity table read for the names of each item) reduced to a class label per item, so that a decision-facing page says whether the identity of the compounds
    behind an entry was checked: conflict (a registry label shared by two structures), unverified (a name without an identity row), partial, or checked. No name travels with it."""
    fp = Path(dr) / IDENTITY_JOIN_FILE
    if not fp.exists():
        return {}
    by = {}
    with open(fp, encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            by.setdefault(r["item_id"], []).append(r)
    out = {}
    for k, rs in by.items():
        if any(r["label_conflict"] == "yes" for r in rs): out[k] = "conflict"
        elif all(r["identity_state"] in NO_IDENTITY_STATES for r in rs): out[k] = "unverified"
        elif any(r["identity_state"] in NO_IDENTITY_STATES for r in rs): out[k] = "partial"
        else: out[k] = "checked"
    return out


def credit_name_source(cur: dict, cv: list, allow: dict) -> list:
    """HE43 H5: count the Wikidata labels a shareable compound view shows. build_payload adds the count to `emitted`, which is what puts the source's credit in the footer
    (an attribution is never left out because the licence asks for none). The footer is built after the ranking, so the count travels in `cur` until then."""
    n = sum(len(c.get("names_public") or []) for c in cv)
    if n and WD_SOURCE_KEY in (allow.get("name_sources") or {}):
        cur["wd_name_rows"] = cur.get("wd_name_rows", 0) + n
    return cv


def compound_view(dr: Path, full: bool) -> list:
    """IT41 P9: the short list of compounds and hypotheses to investigate, in research order (the order of the next investigation, not an efficacy order). The full edition carries the compound
    names and the registry-derived notes (ChEMBL: CC BY-SA 3.0; GtoPdb 2026.3.1: ODbL / CC BY-SA 4.0); the shareable edition carries only the own-text fields and the kind: names and registry
    values stay out, as the licence reading in catalog/README.md requires. Absent file: an empty list."""
    fp = Path(dr) / COMPOUND_FILE
    if not fp.exists():
        return []
    out = []
    ident = compound_identity_states(dr)
    pub = {} if full else compound_public_names(dr)
    links = {} if full else compound_public_links(dr)
    engine_roles: dict = {}
    for ef in sorted(Path(dr).glob("generation_it43_20261110/compound_decisions*.tsv")):
        with open(ef, encoding="utf-8", newline="") as eh:
            for er in csv.DictReader(eh, delimiter="\t"):
                engine_roles.setdefault(er["item_id"], []).append({"name": er["name"], "role": er["role_derived"], "tier": er["evidence_tier"],
                                                                      "unclassified": len([x for x in (er.get("unclassified_props") or "").split(",") if x]), "counter": len([x for x in (er.get("counter_props") or "").split(",") if x])})   # HE47: counts only, no names
    with open(fp, encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if r["kind"] not in COMPOUND_KINDS:
                raise SystemExit(f"compound_view: unknown kind {r['kind']!r} in {r['item_id']}")
            d = {"order": int(r["order"]), "item_id": r["item_id"], "inv_id": r["inv_id"], "kind": r["kind"]}
            d.update({k: r[k] for k in COMPOUND_TEXT})
            if r["where_done"] not in COMPOUND_WHERE:
                raise SystemExit(f"compound_view: unknown where_done {r['where_done']!r} in {r['item_id']}")
            d["where_done"] = r["where_done"]
            d["origin"] = r.get("origin", "")
            d["roles"] = [x if full else {"role": x["role"], "tier": x["tier"], "unclassified": x["unclassified"], "counter": x["counter"]} for x in engine_roles.get(r["item_id"], [])]     # the shareable payload carries no name      # IT44 P7: the engine's role per compound of this card, so a card never merges different roles silently
            if d["origin"] and d["origin"] not in COMPOUND_ORIGINS:
                raise SystemExit(f"compound_view: unknown origin {d['origin']!r} in {r['item_id']}")
            d["identity"] = ident.get(r["item_id"], "unverified")
            if full:
                d["name_full"] = r["name_full"]
                d["registry_note"] = r["registry_note"]
            else:
                d["names_public"] = pub.get(r["item_id"], [])      # HE43 H5: only names a class-A source states (Wikidata, CC0), each with its item number
                d["chembl_links"] = links.get(r["item_id"], [])    # HE44 H8: the identifier as a link to the source record, for compounds whose name is not shown
            out.append(d)
    return sorted(out, key=lambda x: x["order"])


INV_FIELDS = ("rank", "tie_group", "intervention", "question", "why_now", "evidence_available", "evidence_depth", "decisive_uncertainty", "next_test", "origin_class", "novelty_perimeter", "movement_reason")
INV_ORIGINS = ("known_in_wwox", "generated_by_legend", "external_transferred")
INV_MAX = 10
INV_OPTIONAL = ("inv_id", "origin_detail", "feasibility", "status", "status_label", "chembl_ids")   # IT21 P7: shown when present, never required (older payloads stay valid)
NEG_FIELDS_FULL = ("neg_id", "package", "subject_full", "subject_label", "ruled_out", "reason", "detail_full", "reopen", "chembl_ids")
NEG_FIELDS_SHARE = ("neg_id", "package", "subject_label", "ruled_out", "reason", "reopen", "chembl_ids")
UI_IT20B = {
    "iv_h": "Main investigations to pursue",
    "iv_lead": "Provisional and reasoned order, with possible ties: each row is a question about a compound or intervention, its action, the context and the benefit sought, with a next test. It is not a ranking of treatments nor a probability of benefit; the depth of the evidence is indicated separately.",
    "iv_purpose": "Order of the investigations to be funded: it assesses the value of the next discriminating test, not the efficacy of an intervention.",
    "iv_pending": "In preparation: the list is generated by an analysis in progress and is not yet in the data of this version. No entry is shown in its place.",
    "iv_pos": "Position", "iv_tie": "tie", "iv_int": "Compound or intervention", "iv_q": "Question", "iv_why": "Reason for the priority", "iv_ev": "Available evidence",
    "iv_depth": "Solidity of the evidence (depth of reading)", "iv_unc": "Decisive uncertainty", "iv_next": "Next test", "iv_nov": "Novelty, within the verified scope", "iv_move": "Reason for the move",
    "iv_more": "Scientific details of this row", "iv_glance_more": "Why it matters, what we know, next step", "ed_more": "Show the full text", "ed_less": "Show less", "iv_fs_h": "Kind of row", "iv_fc_h": "Comparators", "iv_fc_mech": "With a mechanism-separating comparator", "iv_fc_func": "Functional-outcome comparators only", "iv_fc_none": "No comparator in the files", "cv_moves": "What moves it up or down", "cv_where": "Where it can be done", "cv_nx_h": "Where to begin", "cv_nx_lead": "One row per kind of next step. Each row names the first item of the list, in research order, that meets the rule written in the note; it is not a ranking of treatments.", "cv_nx_col_kind": "Kind of next step", "cv_nx_col_first": "First item", "cv_nx_col_n": "Items of this kind", "cv_nx_col_how": "Where it is done", "cv_nx_hyp": "Hypothesis to explore", "cv_nx_tool": "Tool to qualify", "cv_nx_exp": "Priority experiment", "cv_nx_sil": "Question that can be settled in silico", "cv_nx_meas": "New measurement that cannot be skipped", "cv_nx_none": "no item", "cv_nx_rule": "Rule: hypothesis = an unresolved item or a known compound requalified; tool = a probe; experiment = an item that is neither a probe nor a control, needs a laboratory and has a written next test; in-silico question = an item that public sources can settle; new measurement = an item that needs a laboratory, controls excluded. An item may appear in more than one row.", "cv_nx_stable": "A priority stays where it is until a new result changes the deciding premise written on the card; the row \"What makes it rise or fall\" of each card says what would move it. None of the rows points to a preferable treatment.", "cv_wh_in_silico": "in silico or from public sources", "cv_wh_laboratory": "needs a laboratory", "cv_wh_both": "first in silico, then a laboratory", "cv_wh_in_silico_then_laboratory": "in silico for the source, then a laboratory", "cv_id_h": "State of the identity check of the compounds behind this entry", "cv_id_conflict": "identity: label conflict", "cv_id_unverified": "identity: not verified", "cv_id_partial": "identity: partly verified", "cv_id_checked": "identity: verified", "cv_h": "Compounds and hypotheses to investigate", "cv_lead": "A short list in research order: the number says which investigation is worth doing first to change a decision, not how effective a compound is. It is not a ranking of treatments and not a top five: it holds what the work produced.", "cv_order": "Research order", "cv_more": "Action, reason, open premise, counter-evidence and next test", "cv_act": "Action", "cv_rat": "Why this priority, and the evidence behind it", "cv_orig": "Where the hypothesis came from", "iv_cmpds": "Compounds or classes involved (research order)", "cv_roles_h": "Roles of the compounds on this card (derived from the comparison)", "cv_role_control": "reference or control", "cv_role_probe": "probe or comparator", "cv_role_unresolved": "unresolved (primary source not reached)", "cv_rel_unstated": "relation to the mechanism not stated for some counted propositions: not a qualified mechanism", "cv_counter_listed": "the comparison also lists counter-evidence", "cv_or_carded_lever": "A lever already on a card, requalified by the search", "cv_or_relation_search": "Born of a search guided by a biological relation", "cv_or_physiological_hypothesis": "Born of a conditional physiological hypothesis", "cv_or_comparison_package": "Born of a pharmacological comparison between tools", "cv_prem": "Open premise", "cv_cnt": "Counter-evidence and limits", "cv_next": "Next test and comparator", "cv_reg": "Registry notes (full edition only)", "cv_legend_h": "How to read the kinds of entry", "cv_lic": "This edition omits registry-derived values. Compound names appear only where an independent source states them (Wikidata labels, CC0, with the item number); for the others the ChEMBL identifier remains as a link to the record. ChEMBL (CC BY-SA 3.0) and Guide to Pharmacology 2026.3.1 (ODbL / CC BY-SA 4.0) set redistribution conditions on rows and values. The original text, the action and the kind of entry remain; the full edition carries names, values and sources.", "cv_kind_control": "control", "cv_kind_probe": "probe", "cv_kind_known_requalified": "known candidate, requalified", "cv_kind_emerged": "emerged from the search", "cv_kind_unresolved": "still unresolved", "cv_kind_weakened": "weakened or not to be transferred", "cv_kd_control": "reference against which the other arms are read", "cv_kd_probe": "experimental tool, not a candidate", "cv_kd_known_requalified": "compound already in the material, with an updated qualification", "cv_kd_emerged": "found by the action-and-context search; new to LEGEND or a new combination, not checked for novelty in the literature", "cv_kd_unresolved": "identity, mechanism or maximum effect is missing", "cv_kd_weakened": "an earlier reading or a registry row that does not hold; kept so it is not mistaken for evidence", "iv_ph_h": "Conditional physiological hypotheses", "iv_ph_sum": "{n} conditional hypotheses, with alternatives and what would strengthen or weaken them", "iv_ph_note": "These are questions stated with their conditions, not acquired data: no compound is proposed here and no gene-to-gene link is inferred. The absence of an experiment is not demonstrated harm.", "iv_ph_status": "exploratory hypothesis", "iv_ph_obs": "What is observed", "iv_ph_hyp": "What is hypothesised", "iv_ph_alt": "Alternatives that remain", "iv_ph_str": "What would strengthen it", "iv_ph_weak": "What would weaken it", "iv_cmp_h": "Comparators", "iv_cmp_sum": "{f} functional-outcome, {m} mechanism-separating", "iv_cmp_none": "No comparator in the files consulted for this investigation.", "iv_cmp_role_functional_outcome": "functional outcome", "iv_cmp_role_mechanism_separating": "separates the mechanism", "iv_cmp_limits": "selectivity limits", "iv_cmp_src": "source", "iv_cmp_names_hidden": "compound names are not in the shareable edition", "iv_class_note": "The categories 'new combination' and 'weakened or reopened' cannot be determined from the available fields and are not shown; a row states only its origin and its kind of row.", "iv_f_h": "Show", "iv_f_all": "All", "iv_legend_h": "How to read the origin of each row",
    "iv_ol_known_in_wwox": "starts from a result already observed in a WWOX system (WWOX literature or card)",
    "iv_ol_generated_by_legend": "produced by LEGEND's calculation: a generated hypothesis, without experimental confirmation",
    "iv_ol_external_transferred": "a precedent from another disease or system, transferred to the WWOX context: its relevance for WWOX remains to be verified",
    "iv_o_known_in_wwox": "thread already known in WWOX", "iv_o_generated_by_legend": "new hypothesis generated by LEGEND", "iv_o_external_transferred": "external proposal transferred to the WWOX context",
    "iv_withheld": "intervention class without a card (the compound name is not included in this version)",
    "iv_h_origin": "Origin of the proposal", "iv_h_solidity": "Solidity of the evidence", "iv_h_feas": "Development feasibility",
    "iv_h_chembl": "ChEMBL register of the compound",
    "iv_chembl_full": "ChEMBL identifiers (CC BY-SA 3.0, EMBL-EBI); the full register is in the separate ChEMBL file of the shareable package",
    "iv_chembl_share": "the name and the register of the compound are in the separate ChEMBL file (licence CC BY-SA 3.0, with its credit) distributed alongside this page, which does not embed ChEMBL content",
    "iv_st_carded_thread": "thread with a result already in a card", "iv_st_premise_measurement": "measurement of a premise, without a compound", "iv_st_conditional_hypothesis": "conditional hypothesis, never presented as qualified",
    "iv_axes_h": "Three different things, kept separate in every row",
    "iv_axes": "Solidity of the evidence (how much is already measured, and where); priority of the next investigation (how much the next discriminating test is worth); development feasibility (how realistic it is to take the intervention beyond a research probe). One does not imply the others: a row may have weak evidence and high priority.",
    "iv_curated_h": "How the positions are decided",
    "iv_curated": "The positions are judgements written by research agents and re-read row by row, not a predictive calculation. The code computes no position: it only checks that the fields are complete, that the vocabularies are closed, that the positions are consecutive, that the need and the unit cited exist, that no doses or claims of absolute absence appear and that a conditional hypothesis is never called qualified. Novelty gives no advantage: a new proposal rises only for the reasons written in its row. What is not known is not ineffective.",
    "iv_vs_h": "Compared with IT20", "iv_vs": "{u} unchanged, {m} moved, {n} new among the rows shown. The reason for each move is in the row.",
    "iv_below": "Below the ten-row limit (in the full table, with their question and their test):",
    "iv_funnel_h": "Where the new proposals come from",
    "iv_funnel": "The generator produced {g} conditional proposals, {h} handed to qualification; of these {a4} were qualified in depth in IT21 ({k4} kept conditional, {r4} rejected with an informative outcome, {i4} inconclusive). The compound-to-WWOX route produced {p} proposals: {k3} kept conditional, {r3} rejected with an informative outcome, {i3} inconclusive; {q3} were qualified in depth. Qualified hypotheses: {q}. A conditional proposal remains a research question until there is a measurement in a system with altered WWOX.",
    "iv_neg_h": "What the generator now excludes",
    "iv_neg_lead": "Informative negative outcomes: they are not investigations to be funded. They concern the chain as it was written and do not say that a compound is inactive or that the biology is absent: what is not known is not ineffective. Each one states what would reopen it.",
    "iv_neg_ruled": "Excluded", "iv_neg_reason": "Why", "iv_neg_reopen": "Reopens if", "iv_neg_pkg": "Package",
    "iv_text_en": "The scientific text of the rows is in English, as in the cards; the interface labels and explanations are in English.",
    "iv_p5_h": "Contribution of WWOX to the measurement",
    "iv_p5_done": "Retrospective measurement (IT21 P5, re-read in IT22): replacing the WWOX starting genes with randomly chosen genes of the same network size, the generator produces almost as many proposals (none of the 5 sets exceeds the 95th percentile of the closest comparisons). The conclusion holds only for the properties measured (number of proposals and membership of random sets): it is not the general conclusion that WWOX adds no value, because network interactions, cell-type-specific contrasts and premises about the role were not measured. It says nothing about prospective benefit, nor that the compounds listed are inactive. It reopens with a datum measured in the WWOX system that distinguishes the proposals.",
    "iv_p5_pending": "In preparation: the measurement of the contribution of WWOX to the generated proposals (IT21 P5 evaluation package) is not yet integrated in this version. Nothing is shown in its place.",
    "iv_it22_h": "What changes compared with IT21", "iv_it22_lead": "Changes in IT22 in the way the generator uses what the repository already contained, with the count that demonstrates them. None of these rows is a scientific result on benefit.",
    "iv_pb_h": "Partial benefit: dedicated selection", "iv_pb_lead": "Which function one would want to improve, why, with which possible opposite effects and with which discriminating experiment. A selection curated by the agent, not a score: no row is qualified and the order is not a ranking; novelty, solidity of the evidence, WWOX relevance and feasibility remain separate.",
    "iv_pb_fn": "Function to improve", "iv_pb_why": "Why", "iv_pb_cand": "Candidate class", "iv_pb_opp": "Possible opposite effects", "iv_pb_exp": "Discriminating experiment", "iv_pb_close": "Would close it", "iv_pb_nov": "Novelty", "iv_pb_ev": "Solidity of the evidence", "iv_pb_rel": "WWOX relevance", "iv_pb_feas": "Feasibility",
    "iv_fur_h": "Other open investigations, beyond the ten in the list",
    "iv_fur_lead": "The ten-row limit applies to the ordered list at the top, not to the queue of investigations: these stay open with their question, their position and their test. The position is a research priority, not the efficacy of an intervention, and being beyond the limit does not mean being less promising.",
    "iv_fur_pos": "beyond the list limit",
    "iv_idx_h": "All open investigations (index with permanent links)",
    "iv_idx_lead": "Each identifier stays the same when the order changes: the link points to the investigation, not to its position in the list.",
    "iv_idx_ord": "In the ordered list",
    "iv_idx_fur": "Beyond the list limit",
    "iv_idx_cond": "Conditional hypotheses",
    "iv_cond_h": "Conditional hypotheses generated (not in the ranking)",
    "iv_cond_lead": "Conditional proposals shown beside the ordered list, not within it: the ten-row limit keeps them out of the numbering, and no position is implied either by the order in which they appear or by their absence from the list. Each row is a research question with a probe, not a cure and not a qualified hypothesis: what is not known is not ineffective.",
    "iv_cond_id": "Reference",
    "iv_nov_note": "A novelty holds only within the declared search scope: absence from a card or from a search does not mean “never studied”.",
}
UI_IT.update(UI_IT20B)

UI_IT22ML = {
    "lang_label": "Language",
    "lang_note": "This page is shown in English. The passages marked EN (technical data, cards, register texts and any text without a verified translation) are available only in the original language, English: the translation covers the interface and the texts curated for the reader. Identifiers, sources, values and epistemic qualifications are the same in all languages.",
    "td_en_only": "This section (full matrix, filters, need cards, registries and technical data) is available only in the original language of the data, English: filters, links and identifiers work as in the other languages.",
    "card_word": "card",
    "card_file_note": "card {id} (repository file, not included in this package)",
    "orig_only_title": "Passage available only in the original language (English)",
    "lang_switch_title": "Change the page language",
}
UI_IT.update(UI_IT22ML)


def investigations_view(rows, cands: list, full: bool, allow: dict):
    """IT20 P6 projection of ranking.json["investigations"] (contract of the hypothesis branch). None when the key is absent. The order is the
    generator's; at most ten rows, no filler. Shareable edition: an intervention is shown by name only when it is a card's own name; otherwise a
    class label from the allowlist (investigations_shareable.class_labels, keyed by the intervention string) or a withheld note, and the name is
    removed from the row's other own-text fields. The audit stays the judge of what remains."""
    if rows is None:
        return None
    errs = []
    if not isinstance(rows, list) or len(rows) > INV_MAX:
        errs.append(f"investigations must be a list of at most {INV_MAX} rows")
        rows = []
    out = []
    for i, r in enumerate(rows):
        miss = [k for k in INV_FIELDS if k not in r]
        if miss:
            errs.append(f"row {i}: missing {', '.join(miss)}")
            continue
        if r["origin_class"] not in INV_ORIGINS:
            errs.append(f"row {i}: origin_class {r['origin_class']!r} not in {INV_ORIGINS}")
        if not isinstance(r["rank"], int) or r["rank"] < 1:
            errs.append(f"row {i}: rank must be a positive integer")
        # the page key is "position": the curated payload carries no "rank", "score" or "probability" key (Curated.test_positions_are_reasoned_and_unscored)
        out.append({("position" if k == "rank" else k): r[k] for k in INV_FIELDS} | {k: r[k] for k in INV_OPTIONAL if k in r})
    ranks = [r["position"] for r in out if isinstance(r["position"], int)]
    if ranks != sorted(ranks):
        errs.append("rows are not in rank order")
    for rk in set(ranks):
        tg = {str(r["tie_group"] or "") for r in out if r["position"] == rk}
        if ranks.count(rk) > 1 and (len(tg) != 1 or tg == {""}):
            errs.append(f"rank {rk} is shared by several rows without one common tie_group")
    if errs:
        raise SystemExit("ranking.json investigations are invalid:\n  " + "\n  ".join(errs))
    if full:
        return out
    own = {str(x).strip().lower() for c in cands for x in (c["short"], c["name"])}
    labels = ((allow.get("investigations_shareable") or {}).get("class_labels")) or {}
    res = []
    for r in out:
        name = str(r["intervention"]).strip()
        if name.lower() in own:
            res.append(r)
            continue
        lab = labels.get(name) or UI_IT["iv_withheld"]
        e = {k: (re.sub(re.escape(name), lab, v, flags=re.I) if isinstance(v, str) and name else v) for k, v in r.items()}
        e["intervention"] = lab
        res.append(e)
    return res


COND_FIELDS = ("inv_id", "intervention", "question", "why_now", "decisive_uncertainty", "next_test", "origin_class", "status")
COND_OPTIONAL = ("origin_detail", "feasibility", "evidence_available", "evidence_depth", "novelty_perimeter", "chembl_ids")
COND_BAD = ("is qualified", "was qualified", "now qualified", "qualified hypothesis")


def conditional_hypotheses_view(rows, cands: list, full: bool, allow: dict):
    """IT21 P7-fix projection of ranking.json["conditional_hypotheses"]: the conditional proposals the ten-row ceiling keeps out of the ordered list,
    shown beside it. No position is carried or accepted. Every row must be a conditional hypothesis that never calls itself qualified. The shareable
    edition uses the same class-label rule as the ordered rows. None when the key is absent."""
    if rows is None:
        return None
    errs = []
    if not isinstance(rows, list):
        raise SystemExit("ranking.json conditional_hypotheses must be a list")
    out = []
    for i, r in enumerate(rows):
        miss = [k for k in COND_FIELDS if k not in r]
        if miss:
            errs.append(f"row {i}: missing {', '.join(miss)}")
            continue
        if r["status"] != "conditional_hypothesis":
            errs.append(f"row {i}: status {r['status']!r} is not conditional_hypothesis")
        if r["origin_class"] not in INV_ORIGINS:
            errs.append(f"row {i}: origin_class {r['origin_class']!r} not in {INV_ORIGINS}")
        if any(k in r for k in ("rank", "position", "tie_group")):
            errs.append(f"row {i}: a conditional hypothesis carries no position")
        blob = json.dumps(r).lower()
        errs += [f"row {i}: claims to be qualified ({b!r})" for b in COND_BAD if b in blob]
        out.append({k: r[k] for k in COND_FIELDS} | {k: r[k] for k in COND_OPTIONAL if k in r})
    if errs:
        raise SystemExit("ranking.json conditional_hypotheses are invalid:\n  " + "\n  ".join(errs))
    if full:
        return out
    own = {str(x).strip().lower() for c in cands for x in (c["short"], c["name"])}
    labels = ((allow.get("investigations_shareable") or {}).get("class_labels")) or {}
    res = []
    for r in out:
        name = str(r["intervention"]).strip()
        if name.lower() in own:
            res.append(r)
            continue
        lab = labels.get(name) or UI_IT["iv_withheld"]
        e = {k: (re.sub(re.escape(name), lab, v, flags=re.I) if isinstance(v, str) and name else v) for k, v in r.items()}
        e["intervention"] = lab
        res.append(e)
    return res


FUR_FIELDS = ("inv_id", "rank", "intervention", "question", "why_now", "decisive_uncertainty", "next_test", "origin_class", "status")
FUR_OPTIONAL = ("origin_detail", "feasibility", "evidence_available", "evidence_depth", "novelty_perimeter", "chembl_ids")


def further_investigations_view(rows, cands: list, full: bool, allow: dict):
    """IT32 P6 projection of ranking.json["further_investigations"]: the open investigations the ten-row ceiling keeps out of the ordered list that are
    not conditional hypotheses. They are published whole, with their rank, beside the list; the ceiling limits the first screen, not the queue. The
    shareable edition uses the same class-label rule as the ordered rows. None when the key is absent."""
    if rows is None:
        return None
    if not isinstance(rows, list):
        raise SystemExit("ranking.json further_investigations must be a list")
    errs, out = [], []
    for i, r in enumerate(rows):
        miss = [k for k in FUR_FIELDS if k not in r]
        if miss:
            errs.append(f"row {i}: missing {', '.join(miss)}")
            continue
        if r["status"] not in ("carded_thread", "premise_measurement"):
            errs.append(f"row {i}: status {r['status']!r} belongs in the ordered list or in conditional_hypotheses")
        if r["origin_class"] not in INV_ORIGINS:
            errs.append(f"row {i}: origin_class {r['origin_class']!r} not in {INV_ORIGINS}")
        if not isinstance(r["rank"], int) or r["rank"] < 1:
            errs.append(f"row {i}: rank must be a positive integer")
        blob = json.dumps(r).lower()
        errs += [f"row {i}: claims to be qualified ({b!r})" for b in COND_BAD if b in blob]
        out.append({("position" if k == "rank" else k): r[k] for k in FUR_FIELDS} | {k: r[k] for k in FUR_OPTIONAL if k in r})
    if errs:
        raise SystemExit("ranking.json further_investigations are invalid:\n  " + "\n  ".join(errs))
    if full:
        return out
    own = {str(x).strip().lower() for c in cands for x in (c["short"], c["name"])}
    labels = ((allow.get("investigations_shareable") or {}).get("class_labels")) or {}
    res = []
    for r in out:
        name = str(r["intervention"]).strip()
        if name.lower() in own:
            res.append(r)
            continue
        lab = labels.get(name) or UI_IT["iv_withheld"]
        e = {k: (re.sub(re.escape(name), lab, v, flags=re.I) if isinstance(v, str) and name else v) for k, v in r.items()}
        e["intervention"] = lab
        res.append(e)
    return res


def investigations_context_view(ctx, full: bool):
    """IT21 P7 projection of ranking.json["investigations_context"]: how positions are made, the funnel, the movement against IT20, the
    informative negatives and the slot for the WWOX-contribution measurement. The shareable edition drops the compound name and the values
    graded from ChEMBL (subject_full, detail_full): the scientific class label stays, and the ChEMBL identifier points to the separate
    share-alike file. None when the key is absent."""
    if not ctx:
        return None
    keep = NEG_FIELDS_FULL if full else NEG_FIELDS_SHARE
    negs = [{k: n[k] for k in keep if k in n} for n in ctx.get("informative_negatives") or []]
    return {k: ctx[k] for k in ("schema", "as_of", "curation", "three_axes", "funnel", "wwox_contribution", "published_vs_it20", "below_the_line_vs_it20", "positions_are_curated_not_computed", "it22_changes", "partial_benefit") if k in ctx} | {"informative_negatives": negs}


def render_investigations(P: dict) -> str:
    """First-screen block. Absent data -> an explicit "in preparazione" state, never a placeholder row. IT21 P7: the order is declared curated (not
    computed), the three axes are separate, every row shows its origin, the movement against IT20 and (when present) the ChEMBL record that
    travels in the separate share-alike file; informative negatives and the slot for the WWOX-contribution measurement follow the list."""
    U = UI_IT
    rk = P["cur"].get("ranking") or {}
    rows = rk.get("investigations")
    ctx = rk.get("investigations_context") or {}
    full = P.get("source") == "full"
    cm = rk.get("investigation_comparators") or {}

    def cmp_state(iid):
        d = cm.get(iid)
        return "none" if not d else ("mech" if d["mechanism"] else "func")

    def cmp_dt(iid):
        """IT39 P10: the comparators of one investigation as a progressive detail: counts by role in the summary; in the full edition each comparator with its role, target and action, its
        selectivity limits (the qualification) and its source; in the shareable edition no compound name."""
        d = cm.get(iid)
        if not d:
            return f'<dt>{E(U["iv_cmp_h"])}</dt><dd>{E(U["iv_cmp_none"])}</dd>'
        summ = U["iv_cmp_sum"].format(f=d["functional"], m=d["mechanism"])
        if not full:
            return f'<dt>{E(U["iv_cmp_h"])}</dt><dd>{E(summ)} <span class="mini mut">({E(U["iv_cmp_names_hidden"])})</span></dd>'
        lis = "".join(f'<li><b>{lx(c["comparator"])}</b> <span class="cmp-role cmp-{E(c["role"])}">{E(U["iv_cmp_role_" + c["role"]])}</span> {lx(c["target_and_action"])} '
                      f'<span class="mini mut">{E(U["iv_cmp_limits"])}: {lx(c["selectivity_limits"])}; {E(U["iv_cmp_src"])}: {E(c["source_file_and_row"].split(";")[0].strip())}</span></li>' for c in d["items"])
        return f'<dt>{E(U["iv_cmp_h"])}</dt><dd><details class="inv-cmp"><summary>{E(summ)}</summary><ul class="inv-cmp-list">{lis}</ul></details></dd>'

    cv = rk.get("compound_view") or []

    def compound_section():
        """IT41 P9: 'Composti e ipotesi da indagare'. Each item is a closed card with the kind marked (emerged from the search, known candidate requalified, probe, control, weakened, unresolved), a research
        order number (not an efficacy order), and the action, rationale, open premise, counter-evidence and next test behind a detail. No top-five: the list has as many items as the work produced."""
        if not cv:
            return ""
        lis = []
        for c in cv:
            nm = f' <span class="cv-name">{E(c["name_full"])}</span>' if full and c.get("name_full") else ""
            if not full and c.get("names_public"):       # HE43 H5: class-A names, each with its Wikidata item (the credit is in the footer)
                nm = " " + " ".join(f'<span class="cv-name cv-name-wd" title="Wikidata {E(x["qid"])} (CC0)">{E(x["label"])}</span>' for x in c["names_public"])
            if not full and c.get("chembl_links"):       # HE44 H8: the identifier as a link to the source record, so an unnamed compound still has a way to its record
                nm += " " + " ".join(f'<a class="cv-chembl" href="https://www.ebi.ac.uk/chembl/compound_report_card/{E(x)}/">{E(x)}</a>' for x in c["chembl_links"])
            orig = f'<dt>{E(U["cv_orig"])}</dt><dd>{E(U["cv_or_" + c["origin"]])}</dd>' if c.get("origin") else ""
            rl = c.get("roles") or []
            rolesdt = ""
            if rl:
                grp = {}
                for x in rl: grp.setdefault("control" if x["role"] == "control" else "unresolved" if x["role"] == "unresolved" else "probe", []).append(x.get("name", ""))
                parts = [f'{len(v)} {E(U["cv_role_" + k])}' + (f' ({E(", ".join(v))})' if full else "") for k, v in grp.items()]
                # HE47: a role built on propositions whose relation to the mechanism nobody stated is not a qualified mechanism, and counter-evidence the comparison lists is not hidden by the role
                notes = [U[k] for k, on in (("cv_rel_unstated", any(x.get("unclassified") for x in rl if x["role"] not in ("control", "unresolved"))), ("cv_counter_listed", any(x.get("counter") for x in rl))) if on]
                rolesdt = f'<dt>{E(U["cv_roles_h"])}</dt><dd>{"; ".join(parts)}' + "".join(f' <span class="mini mut">({E(n)})</span>' for n in notes) + '</dd>'
            reg = f'<dt>{E(U["cv_reg"])}</dt><dd>{lx(c["registry_note"])}</dd>' if full and c.get("registry_note") else ""
            lis.append(f'<li class="cv-i cv-k-{E(c["kind"])}" data-kind="{E(c["kind"])}" id="cv-{E(c["item_id"])}"><div class="cv-h"><span class="inv-pos" aria-label="{E(U["cv_order"])} {c["order"]}">{c["order"]}</span> '
                       f'<span class="cv-kind">{E(U["cv_kind_" + c["kind"]])}</span> <span class="cv-id cv-id-{E(c["identity"])}" title="{E(U["cv_id_h"])}">{E(U["cv_id_" + c["identity"]])}</span> {lx(c["label"], "b")}{nm}</div>'
                       f'<details class="cv-more"><summary>{E(U["cv_more"])}</summary><dl class="qk-dl">'
                       f'{orig}{rolesdt}<dt>{E(U["cv_act"])}</dt><dd>{lx(c["action"])}</dd><dt>{E(U["cv_rat"])}</dt><dd>{lx(c["rationale"])}</dd><dt>{E(U["cv_prem"])}</dt><dd>{lx(c["open_premise"])}</dd>'
                       f'<dt>{E(U["cv_cnt"])}</dt><dd>{lx(c["counter"])}</dd><dt>{E(U["cv_next"])}</dt><dd>{lx(c["next_test"])}</dd>'
                       f'<dt>{E(U["cv_moves"])}</dt><dd>{lx(c["moves"])}</dd><dt>{E(U["cv_where"])}</dt><dd>{E(U["cv_wh_" + c["where_done"]])}</dd>{reg}</dl></details></li>')
        lic = "" if full else f'<p class="mini mut">{E(U["cv_lic"])}</p>'
        def nx_block():
            """IT46 P7: the first item, by research order, for each kind of next step the mandate names. Derived from the kind and where_done columns of the compound view (no new field, no new table);
            the rule is stated on the page and an item may appear in more than one row. It points where to begin; it is not an order of treatments."""
            rule = [("hyp", lambda c: c["kind"] in ("unresolved", "known_requalified")), ("tool", lambda c: c["kind"] == "probe"),
                    ("exp", lambda c: c["where_done"] in ("laboratory", "both") and c["kind"] not in ("control", "probe") and bool(c.get("next_test"))),
                    ("sil", lambda c: c["where_done"] in ("in_silico", "in_silico_then_laboratory")), ("meas", lambda c: c["where_done"] == "laboratory" and c["kind"] != "control")]
            body = []
            for k, pred in rule:
                hit = [c for c in sorted(cv, key=lambda c: c["order"]) if pred(c)]
                if hit:
                    c = hit[0]
                    first = f'<a href="#cv-{E(c["item_id"])}">{lx(c["label"], "b")}</a>'
                    how = E(U["cv_wh_" + c["where_done"]])
                else:
                    first, how = f'<span class="mut">{E(U["cv_nx_none"])}</span>', ""
                body.append(f'<tr><th scope="row">{E(U["cv_nx_" + k])}</th><td>{first}</td><td>{len(hit)}</td><td>{how}</td></tr>')
            return (f'<div class="cv-nx"><h4>{E(U["cv_nx_h"])}</h4><p class="mini mut">{E(U["cv_nx_lead"])}</p><div class="tw"><table class="qk-th"><thead><tr><th scope="col">{E(U["cv_nx_col_kind"])}</th>'
                    f'<th scope="col">{E(U["cv_nx_col_first"])}</th><th scope="col">{E(U["cv_nx_col_n"])}</th><th scope="col">{E(U["cv_nx_col_how"])}</th></tr></thead><tbody>{"".join(body)}</tbody></table></div>'
                    f'<p class="mini mut">{E(U["cv_nx_rule"])}</p><p class="mini mut">{E(U["cv_nx_stable"])}</p></div>')

        legend = "".join(f'<li><span class="cv-kind cv-kl-{k}">{E(U["cv_kind_" + k])}</span> {E(U["cv_kd_" + k])}</li>' for k in COMPOUND_KINDS)
        return (f'<section id="compound-view" class="cv" aria-labelledby="h-cv"><h3 id="h-cv">{E(U["cv_h"])}</h3><p class="note">{E(U["cv_lead"])}</p>{lic}'
                f'{nx_block()}<details class="cv-legend"><summary>{E(U["cv_legend_h"])}</summary><ul>{legend}</ul></details><ol class="cv-list">{"".join(lis)}</ol></section>')

    ph = rk.get("investigation_physiological") or {}

    def compound_analysis_links(iid):
        links = P.get("compound_analysis_links", {}).get(iid, ())
        if not links:
            return ""
        anchors = "".join(f'<a href="#analysis-{E(slug)}">{E(name)}</a>' for slug, name in links)
        return f'<p class="ca-investigation-links"><strong>Compound analyses</strong> {anchors}</p>'

    def phys_dt(iid):
        """IT40 P9: the conditional physiological hypotheses of one investigation as a progressive detail. Each is a condition-stated question with its observation, the hypothesis, the rivals that stay,
        and what would strengthen or weaken it; it is not an acquired datum, names no compound and draws no gene-to-gene link."""
        hs = ph.get(iid)
        if not hs:
            return ""
        lis = "".join(f'<li class="inv-phys-i"><b>{lx(h["label"])}</b> <span class="mini mut">({E(h["hyp_id"])}; {E(U["iv_ph_status"])})</span><dl class="qk-dl inv-phys-dl">'
                      f'<dt>{E(U["iv_ph_obs"])}</dt><dd>{lx(h["observed"])}</dd><dt>{E(U["iv_ph_hyp"])}</dt><dd>{lx(h["hypothesised"])}</dd><dt>{E(U["iv_ph_alt"])}</dt><dd>{lx(h["alternatives"])}</dd>'
                      f'<dt>{E(U["iv_ph_str"])}</dt><dd>{lx(h["strengthen"])}</dd><dt>{E(U["iv_ph_weak"])}</dt><dd>{lx(h["weaken"])}</dd></dl></li>' for h in hs)
        return f'<dt>{E(U["iv_ph_h"])}</dt><dd><details class="inv-phys"><summary>{E(U["iv_ph_sum"].format(n=len(hs)))}</summary><p class="mini mut">{E(U["iv_ph_note"])}</p><ul class="inv-phys-list">{lis}</ul></details></dd>'

    def card_dl(r, spec, tail_html=""):
        """The reading card of a row of the long tail: the question first, then why it matters, what is known, what is uncertain and the next test behind one opening, and the remaining fields behind the scientific details."""
        glance_keys = ("question", "why_now", "evidence_depth", "decisive_uncertainty", "next_test")
        lab = {f: k for k, f in spec}
        have = [f for f in glance_keys if f in lab and str(r.get(f) or "").strip()]
        q = f'<dt>{E(U[lab["question"]])}</dt><dd>{lx(r["question"])}</dd>' if "question" in have else ""
        rest = "".join(f'<dt>{E(U[lab[f]])}</dt><dd>{lx(r[f])}</dd>' for f in have if f != "question")
        more = "".join(f'<dt>{E(U[k])}</dt><dd>{lx(r[f])}</dd>' for k, f in spec if f not in glance_keys and str(r.get(f) or "").strip())
        return (f'<dl class="qk-dl inv-glance">{q}' + (f'<dt class="inv-gl-rest-dt"></dt><dd class="inv-gl-rest-dd"><details class="inv-gl-rest"><summary>{E(U["iv_glance_more"])}</summary><dl class="qk-dl">{rest}</dl></details></dd>' if rest else "") + '</dl>'
                + f'<details class="inv-more"><summary>{E(U["iv_more"])}</summary><dl class="qk-dl">{more}{tail_html}</dl></details>')

    head = f'<section id="investigations" class="inv" aria-labelledby="h-inv"><h2 id="h-inv">{E(U["iv_h"])}</h2>'
    if rows is None:
        return head + f'<p class="note" data-state="pending">{E(U["iv_pending"])}</p></section>'
    counts = Counter(r["position"] for r in rows)
    items = []
    for r in rows:
        tie = f' <span class="mini">({E(U["iv_tie"])})</span>' if counts[r["position"]] > 1 else ""
        en = lambda txt: lx(txt)
        spec = [("iv_q", "question"), ("iv_h_origin", "origin_detail"), ("iv_ev", "evidence_available"), ("iv_depth", "evidence_depth"),
                ("iv_why", "why_now"), ("iv_unc", "decisive_uncertainty"), ("iv_next", "next_test"), ("iv_h_feas", "feasibility"),
                ("iv_nov", "novelty_perimeter"), ("iv_move", "movement_reason")]
        glance = [("iv_q", "question"), ("iv_why", "why_now"), ("iv_depth", "evidence_depth"), ("iv_unc", "decisive_uncertainty"), ("iv_next", "next_test")]
        gk = {f for _, f in glance}
        gl = "".join(f'<dt>{E(U[k])}</dt><dd>{en(r[f])}</dd>' for k, f in glance if str(r.get(f) or "").strip())
        inv_cv = [c for c in cv if c.get("inv_id") and c.get("inv_id") == r.get("inv_id")]      # IT44 P7: the compounds and classes of this investigation, on the first screen, linked to their cards
        if inv_cv:
            gl += f'<dt>{E(U["iv_cmpds"])}</dt><dd><ul class="inv-cv-links">' + "".join(f'<li><a href="#cv-{E(c["item_id"])}"><span class="cv-kind cv-kl-{E(c["kind"])}">{E(U["cv_kind_" + c["kind"]])}</span> {lx(c["label"])}</a></li>' for c in inv_cv) + '</ul></dd>'
        dl = "".join(f'<dt>{E(U[k])}</dt><dd>{en(r[f])}</dd>' for k, f in spec if f not in gk and str(r.get(f) or "").strip())
        ids = [x for x in str(r.get("chembl_ids") or "").split(";") if x]
        if ids:
            note = U["iv_chembl_full"] if full else U["iv_chembl_share"]
            dl += f'<dt>{E(U["iv_h_chembl"])}</dt><dd><span class="mini">{E(", ".join(ids))}</span> <span class="mini mut">({E(note)})</span></dd>'
        dl += cmp_dt(r.get("inv_id")) + phys_dt(r.get("inv_id"))
        st = r.get("status")
        badge = f' <span class="stt stt-{E(st)}">{E(U["iv_st_" + st])}</span>' if st in ("carded_thread", "premise_measurement", "conditional_hypothesis") else ""
        n_row = len(items) + 1
        FIRST_OPEN = 5      # the first screen shows the first five rows in full; the others show their question and open on request (all stay in the list, with their anchors and filters)
        if n_row > FIRST_OPEN and gl:
            head_q, _, rest_gl = gl.partition("</dd>")
            gl = head_q + "</dd>" + (f'<dt class="inv-gl-rest-dt"></dt><dd class="inv-gl-rest-dd"><details class="inv-gl-rest"><summary>{E(U["iv_glance_more"])}</summary><dl class="qk-dl">{rest_gl}</dl></details></dd>' if rest_gl.strip() else "")
        items.append(f'<li class="inv-row' + (' inv-compact' if n_row > FIRST_OPEN else '') + f'" id="inv-{n_row}" data-rank="{E(str(r["position"]))}" data-origin="{E(r["origin_class"])}" data-cmp="{cmp_state(r.get("inv_id"))}"' + (f' data-status="{E(st)}"' if st else "") +
                     f'><div class="inv-h">' + (f'<a id="{E(r["inv_id"])}" class="inv-anchor" aria-hidden="true"></a>' if r.get("inv_id") else "") + f'<span class="inv-pos" aria-label="{E(U["iv_pos"])} {E(str(r["position"]))}">{E(str(r["position"]))}</span>{tie} '
                     f'{lx(r["intervention"], "b")} <span class="org org-{E(r["origin_class"])}">{E(U["iv_o_" + r["origin_class"]])}</span>{badge}<a class="plink" href="#inv-{n_row}" aria-label="{E(U["iv_link"])}" title="{E(U["iv_link"])}">#</a></div>'
                     f'{report_links(P, r.get("inv_id"))}{compound_analysis_links(r.get("inv_id"))}'
                     f'<dl class="qk-dl inv-glance">{gl}</dl><details class="inv-more"><summary>{E(U["iv_more"])}</summary><dl class="qk-dl">{dl}</dl></details></li>')
    out = head + f'<p class="lead inv-purpose">{E(U["iv_purpose"])} <span class="mini mut">{E(U["iv_lead"])}</span></p>'
    every = list(rows) + list(rk.get("further_investigations") or []) + list(rk.get("conditional_hypotheses") or [])      # IT35: the filters cover the whole queue
    present = [o for o in ("known_in_wwox", "generated_by_legend", "external_transferred") if any(r["origin_class"] == o for r in every)]
    present_st = [x for x in ("carded_thread", "premise_measurement", "conditional_hypothesis") if any(r.get("status") == x for r in every)]
    mv = ctx.get("published_vs_it20") or {}
    # the notes that explain the order and the labels are read once, behind one opening (they were five blocks before the first row)
    how = ((f'{E(U["iv_curated"])}<br><b>{E(U["iv_axes_h"])}.</b> {E(U["iv_axes"])}' if ctx else "")
           + (f'<p class="inv-vs"><b>{E(U["iv_vs_h"])}.</b> {E(U["iv_vs"].format(u=mv.get("unchanged", 0), m=mv.get("moved", 0), n=mv.get("new", 0)))}</p>' if ctx else "")
           + f'<ul class="inv-legend" aria-label="{E(U["iv_legend_h"])}">' + "".join(f'<li><span class="org org-{o}">{E(U["iv_o_" + o])}</span> {E(U["iv_ol_" + o])}</li>' for o in present) + '</ul>'
           + f'<p class="mini mut inv-class-note">{E(U["iv_class_note"])}</p><p class="mini mut">{E(U["iv_text_en"])}</p>')
    out += f'<details class="note inv-how"><summary>{E(U["iv_curated_h"])}</summary>{how}</details>'
    out += (f'<div class="inv-filter" hidden role="group" aria-label="{E(U["iv_f_h"])}"><span class="mini">{E(U["iv_f_h"])}:</span> <button type="button" data-f="" aria-pressed="true">{E(U["iv_f_all"])}</button>'
            + "".join(f'<button type="button" data-f="{o}" aria-pressed="false">{E(U["iv_o_" + o])}</button>' for o in present) + '</div>'
            f'<div class="inv-filter inv-filter-st" hidden role="group" aria-label="{E(U["iv_fs_h"])}"><span class="mini">{E(U["iv_fs_h"])}:</span> <button type="button" data-fs="" aria-pressed="true">{E(U["iv_f_all"])}</button>'
            + "".join(f'<button type="button" data-fs="{x}" aria-pressed="false">{E(U["iv_st_" + x])}</button>' for x in present_st) + '</div>'
            f'<div class="inv-filter inv-filter-cmp" hidden role="group" aria-label="{E(U["iv_fc_h"])}"><span class="mini">{E(U["iv_fc_h"])}:</span> <button type="button" data-fc="" aria-pressed="true">{E(U["iv_f_all"])}</button>'
            + "".join(f'<button type="button" data-fc="{x}" aria-pressed="false">{E(U["iv_fc_" + x])}</button>' for x in ("mech", "func", "none") if any(cmp_state(r.get("inv_id")) == x for r in every)) + '</div>')
    out += f'<ol class="inv-list">{"".join(items)}</ol>' + "__GRAPH__" + compound_section()      # the evidence chains follow the ordered list; the compound cards and the long tail come after them
    conds = rk.get("conditional_hypotheses") or []
    if conds:
        ci = []
        for r in conds:
            cspec = [("iv_cond_id", "inv_id"), ("iv_q", "question"), ("iv_h_origin", "origin_detail"), ("iv_why", "why_now"), ("iv_ev", "evidence_available"),
                     ("iv_depth", "evidence_depth"), ("iv_unc", "decisive_uncertainty"), ("iv_next", "next_test"), ("iv_h_feas", "feasibility"), ("iv_nov", "novelty_perimeter")]
            cdl = ""
            cids = [x for x in str(r.get("chembl_ids") or "").split(";") if x]
            if cids:
                cdl += f'<dt>{E(U["iv_h_chembl"])}</dt><dd><span class="mini">{E(", ".join(cids))}</span> <span class="mini mut">({E(U["iv_chembl_full"] if full else U["iv_chembl_share"])}).</span></dd>'
            tail_c = cdl + cmp_dt(r["inv_id"]) + phys_dt(r["inv_id"])
            ci.append(f'<li class="inv-row inv-cond" id="{E(r["inv_id"])}" data-inv="{E(r["inv_id"])}" data-origin="{E(r["origin_class"])}" data-cmp="{cmp_state(r["inv_id"])}" data-status="conditional_hypothesis"><div class="inv-h">'
                      f'{lx(r["intervention"], "b")} <span class="org org-{E(r["origin_class"])}">{E(U["iv_o_" + r["origin_class"]])}</span> '
                      f'<span class="stt stt-conditional_hypothesis">{E(U["iv_st_conditional_hypothesis"])}</span></div>{report_links(P, r["inv_id"])}{compound_analysis_links(r["inv_id"])}{card_dl(r, cspec, tail_c)}</li>')
        out += (f'<section id="inv-conditional" class="inl" aria-labelledby="h-inv-cond"><h3 id="h-inv-cond">{E(U["iv_cond_h"])} ({len(conds)})</h3>'
                f'<p class="note">{E(U["iv_cond_lead"])}</p><ul class="inv-list inv-cond-list">{"".join(ci)}</ul></section>')
    furs = rk.get("further_investigations") or []
    if furs:
        fi = []
        for r in furs:
            fspec = [("iv_cond_id", "inv_id"), ("iv_q", "question"), ("iv_h_origin", "origin_detail"), ("iv_why", "why_now"), ("iv_ev", "evidence_available"),
                     ("iv_depth", "evidence_depth"), ("iv_unc", "decisive_uncertainty"), ("iv_next", "next_test"), ("iv_h_feas", "feasibility"), ("iv_nov", "novelty_perimeter")]
            fdl = ""
            fids = [x for x in str(r.get("chembl_ids") or "").split(";") if x]
            if fids:
                fdl += f'<dt>{E(U["iv_h_chembl"])}</dt><dd><span class="mini">{E(", ".join(fids))}</span> <span class="mini mut">({E(U["iv_chembl_full"] if full else U["iv_chembl_share"])}).</span></dd>'
            tail_f = fdl + cmp_dt(r["inv_id"]) + phys_dt(r["inv_id"])
            st = r.get("status")
            fb = f' <span class="stt stt-{E(st)}">{E(U["iv_st_" + st])}</span>' if st in ("carded_thread", "premise_measurement") else ""
            fi.append(f'<li class="inv-row inv-further" id="{E(r["inv_id"])}" data-inv="{E(r["inv_id"])}" data-origin="{E(r["origin_class"])}" data-cmp="{cmp_state(r["inv_id"])}" data-status="{E(str(st))}"><div class="inv-h">'
                      f'<span class="inv-pos" aria-label="{E(U["iv_pos"])} {E(str(r["position"]))}">{E(str(r["position"]))}</span> <span class="mini">({E(U["iv_fur_pos"])})</span> '
                      f'{lx(r["intervention"], "b")} <span class="org org-{E(r["origin_class"])}">{E(U["iv_o_" + r["origin_class"]])}</span>{fb}</div>{report_links(P, r["inv_id"])}{compound_analysis_links(r["inv_id"])}{card_dl(r, fspec, tail_f)}</li>')
        out += (f'<section id="inv-further" class="inl" aria-labelledby="h-inv-fur"><h3 id="h-inv-fur">{E(U["iv_fur_h"])} ({len(furs)})</h3>'
                f'<p class="note">{E(U["iv_fur_lead"])}</p><ul class="inv-list inv-fur-list">{"".join(fi)}</ul></section>')
    if rows is not None:
        groups = [(U["iv_idx_ord"], [(r.get("inv_id"), r["intervention"]) for r in rows if r.get("inv_id")]),
                  (U["iv_idx_fur"], [(r["inv_id"], r["intervention"]) for r in furs]),
                  (U["iv_idx_cond"], [(r["inv_id"], r["intervention"]) for r in conds])]
        n_all = sum(len(g) for _, g in groups)
        out += (f'<details class="inl inv-index" id="inv-index"><summary>{E(U["iv_idx_h"])} ({n_all})</summary><p class="mini">{E(U["iv_idx_lead"])}</p>'
                + "".join(f'<p class="mini"><b>{E(h)}.</b> ' + "; ".join(f'<a href="#{E(i)}">{E(i)}</a>' for i, _ in g) + '</p>' for h, g in groups if g) + '</details>')
    chg = ctx.get("it22_changes") or []
    if chg:
        out += (f'<section id="inv-it22" class="inl" aria-labelledby="h-inv-it22"><h3 id="h-inv-it22">{E(U["iv_it22_h"])}</h3><p class="note">{E(U["iv_it22_lead"])}</p>'
                '<ul class="inv-it22-list">' + "".join(f'<li data-chg="{E(c["id"])}">{lx(c["text"])}</li>' for c in chg) + '</ul></section>')
    pbs = ctx.get("partial_benefit") or []
    if pbs:
        pf = [("iv_pb_fn", "function"), ("iv_pb_why", "why"), ("iv_pb_cand", "candidate_class"), ("iv_pb_opp", "opposing"), ("iv_pb_exp", "experiment"), ("iv_pb_close", "closes_if"),
              ("iv_pb_nov", "novelty"), ("iv_pb_ev", "evidence"), ("iv_pb_rel", "wwox_relevance"), ("iv_pb_feas", "feasibility")]
        pi = "".join(f'<li class="inv-row inv-pb" data-pb="{E(r["pb_id"])}"><dl class="qk-dl">' + "".join(f'<dt>{E(U[k])}</dt><dd>{lx(r[f])}</dd>' for k, f in pf if str(r.get(f) or "").strip()) + '</dl></li>' for r in pbs)
        out += (f'<section id="inv-partial" class="inl" aria-labelledby="h-inv-pb"><h3 id="h-inv-pb">{E(U["iv_pb_h"])} ({len(pbs)})</h3><p class="note">{E(U["iv_pb_lead"])}</p><ul class="inv-list inv-pb-list">{pi}</ul></section>')
    below = ctx.get("below_the_line_vs_it20") or []
    if below:
        out += f'<p class="mini mut">{E(U["iv_below"])} ' + E("; ".join(b["inv_id"] for b in below)) + "</p>"
    fn = ctx.get("funnel")
    if fn:
        p3, p4 = fn["path_b_proposals_p3b"], fn["qualified_in_p4a"]
        out += (f'<details class="inl" id="inv-funnel"><summary>{E(U["iv_funnel_h"])}</summary><p class="mini">' +
                E(U["iv_funnel"].format(g=fn["generator_conditional_rows"], h=fn["handed_on_to_qualification"], a4=p4["assigned"], k4=p4["kept_conditional"], r4=p4["rejected_informative"], i4=p4["inconclusive"],
                                        p=p3["generated"], k3=p3["kept_conditional"], r3=p3["rejected_informative"], i3=p3["inconclusive"], q3=p3["qualified"], q=fn["qualified_hypotheses"])) + '</p></details>')
    negs = ctx.get("informative_negatives") or []
    if negs:
        li = []
        for n in negs:
            sub = n["subject_full"] if full and n.get("subject_full") else n["subject_label"]
            dd = [("iv_neg_ruled", n["ruled_out"]), ("iv_neg_reason", n["reason"])] + ([("iv_neg_reason", n["detail_full"])] if full and n.get("detail_full") else []) + [("iv_neg_reopen", n["reopen"]), ("iv_neg_pkg", n["package"])]
            ids = [x for x in str(n.get("chembl_ids") or "").split(";") if x]
            li.append(f'<li class="inv-neg" data-neg="{E(n["neg_id"])}">{lx(sub, "b")}<dl class="qk-dl">' + "".join(f'<dt>{E(U[k])}</dt><dd>{lx(v, "span")}</dd>' for k, v in dd) +
                      (f'<dt>{E(U["iv_h_chembl"])}</dt><dd><span class="mini">{E(", ".join(ids))}</span></dd>' if ids else "") + '</dl></li>')
        out += f'<details class="inl" id="inv-negatives" open><summary>{E(U["iv_neg_h"])} ({len(negs)})</summary><p class="mini">{E(U["iv_neg_lead"])}</p><ul class="inv-negs">{"".join(li)}</ul></details>'
    p5 = ctx.get("wwox_contribution")
    if p5 is not None and p5.get("state") == "measured":
        out += f'<p class="note" data-state="measured" id="inv-p5"><b>{E(U["iv_p5_h"])}.</b> {E(U["iv_p5_done"])}</p>'
    elif p5 is not None and p5.get("state") == "pending":
        out += f'<p class="note" data-state="pending" id="inv-p5"><b>{E(U["iv_p5_h"])}.</b> {E(U["iv_p5_pending"])}</p>'
    return out + f'<p class="mini mut">{E(U["iv_nov_note"])}</p></section>'


def render_quick(P: dict) -> str:
    """IT20 P6 quick guide, server-rendered (reads without JavaScript): evidence classes, threads by what supports / weakens / is missing, and the
    links with a favourable WWOX-system result in plain words. Everything is read from positions and facts the view already computed."""
    cur = P["cur"]
    U = UI_IT
    from urllib.parse import quote
    legend = "".join(f'<li>{ev_chip(k)} <span class="mini">{E(U["ev_" + k + "_txt"])}</span></li>' for k in ("mis", "inf", "ipo", "unk"))
    rows = []
    for t in cur["threads"]:
        v = thread_view(cur, t)
        nm = THREAD_IT.get(t["id"], (t["name"], ""))[0]
        ev = Counter(link_evclass(l) for _, _, l in v["links"])
        nc = sum(1 for _, _, l in v["links"] if l["group"].startswith("C"))
        n_obs = sum(1 for n in v["needs"] if n["n_wwox_obs"] > 0)
        cell = lambda k: (ev_chip(k, ev[k]) if ev[k] else '<span class="mut">0</span>')
        rows.append(f'<tr data-thread="{E(t["id"])}"><th scope="row">{E(nm)}</th><td>{cell("mis")}</td><td>{cell("inf")}</td><td>{cell("ipo")}</td>'
                    '<td>' + (f'<span class="grp c1">C</span> ×{nc}' if nc else '<span class="mut">0</span>') + '</td>'
                    f'<td>{E(U["qk_cov_fmt"].format(a=n_obs, b=len(v["needs"])))}</td><td><a href="#c=thread:{quote(t["id"])}">{E(U["qk_go"])}</a></td></tr>')
    table = (f'<div class="tw"><table class="qk-th"><caption class="mini mut">{E(U["qk_th_note"])}</caption><thead><tr><th scope="col">{E(U["qk_c_thread"])}</th><th scope="col">{E(U["qk_c_mis"])}</th>'
             f'<th scope="col">{E(U["qk_c_inf"])}</th><th scope="col">{E(U["qk_c_ipo"])}</th><th scope="col">{E(U["qk_c_counter"])}</th><th scope="col">{E(U["qk_c_cov"])}</th><th scope="col">{E(U["qk_c_go"])}</th></tr></thead>'
             f'<tbody>{"".join(rows)}</tbody></table></div>')
    nmap = {n["id"]: n for n in cur["needs"]}
    items = []
    for g in ("F1", "F2"):
        sel = sorted(((c, nid, l) for c in cur["cands"] for nid, l in c["links"].items() if l["group"] == g), key=lambda x: (x[0]["short"].lower(), x[1]))
        for c, nid, l in sel:
            nctr = len(c.get("against") or [])
            ctr = U["qk_iv_ctr"].format(n=nctr, r=(l.get("n_null") or 0) + (l.get("n_harm") or 0)) if (nctr or l.get("n_null") or l.get("n_harm")) else U["qk_iv_none"]
            items.append(
                f'<li class="qk-iv" data-pos="{g}"><div class="qk-ivh"><a href="#x=cand:{quote(c["id"])}"><b>{E(c["short"])}</b></a> {pos_chip(g, long=True)} {ev_chip(link_evclass(l))}</div>'
                f'<dl class="qk-dl"><dt>{E(U["qk_iv_need"])}</dt><dd>{E(NEED_IT.get(nid, (nmap.get(nid) or {}).get("short", nid)))}</dd>'
                f'<dt>{E(U["qk_iv_why"])}</dt><dd>{E(POS_IT[g]["plain"])}</dd>'
                f'<dt>{E(U["qk_iv_against"])}</dt><dd>{E(ctr)}</dd>'
                f'<dt>{E(U["qk_iv_missing"])}</dt><dd>{E(clip(c.get("missing") or U["xp_unknown"], 220))}</dd>'
                f'<dt>{E(U["qk_iv_next"])}</dt><dd>{E(clip(c.get("next") or U["xp_unknown"], 220))}</dd></dl></li>')
    pos = Counter(l["group"][0] if l["group"] != "F3" else "F3" for c in cur["cands"] for l in c["links"].values())
    rest = U["qk_iv_rest"].format(f3=pos["F3"], c=pos["C"], p=pos["P"])
    return (f'<section id="start" class="qk" aria-labelledby="h-qk"><h2 id="h-qk">{E(U["qk_h"])}</h2><p class="lead">{E(U["qk_lead"])}</p>'
            f'<div class="qk-ev" role="group" aria-label="{E(U["qk_ev_h"])}"><h3>{E(U["qk_ev_h"])}</h3><ul class="evlist">{legend}</ul><p class="mini mut">{E(U["qk_rule"])}</p></div>'
            f'<h3 id="qk-threads">{E(U["qk_th_h"])}</h3>{table}'
            f'<h3 id="qk-interventions">{E(U["qk_iv_h"])}</h3><p class="mini mut">{E(U["qk_iv_note"])}</p><ul class="qk-ivs">{"".join(items)}</ul><p class="mini">{E(rest)}</p></section>')


def render_explore(P: dict) -> str:
    """IT20 P6 explorer shell; the page script fills it from D.cur (no new data field). Without JavaScript a note points to the server-rendered sections."""
    U = UI_IT
    return (f'<section id="explore" aria-labelledby="h-xp"><h2 id="h-xp">{E(U["xp_h"])}</h2><p class="mut">{E(U["xp_lead"])}</p>'
            f'<div class="fbar xp-bar"><label>{E(U["xp_need"])}<select id="xp-need"></select></label><label>{E(U["xp_cand"])}<select id="xp-cand"></select></label></div>'
            f'<noscript><p class="note">{E(U["xp_noscript"])}</p></noscript>'
            f'<div id="xp-out" aria-live="polite"></div><p class="mini mut">{E(U["xp_future"])}</p></section>')


def md_level_text(rec: dict) -> str:
    """Level of one source record in words, with the component count a reader needs to check the group guard."""
    U = UI_IT
    t = U.get("lvl_" + rec["target_level"], rec["target_level"].replace("_", " "))
    if rec.get("components"):
        t += f' ({rec.get("components_in_module_targets")} {U["md_of"]} {rec["components"]} {U["md_comp"]})'
    return t


def md_reason_text(p: dict) -> str:
    """Why a pair carries no direction, in words; a group abstention names its component counts."""
    U = UI_IT
    out = []
    for c in p["abstention_classes"]:
        if c == "group_record_mostly_outside_module_targets":
            g = next((r for r in p["records"] if r.get("components") and r["target_level"] not in ("single_protein", "protein_complex")), None)
            out.append(U["abst_group_counts"].format(i=g["components_in_module_targets"], n=g["components"]) if g else U["abst_" + c])
        else:
            out.append(U["abst_" + c])
    return "; ".join(out)


def shareable_matching_direction(md: dict) -> dict:
    """Shareable projection (IT19 P6): class labels, codes and counts only. No compound name, no ChEMBL action wording or record id, no
    reference locator and no free-text resolution note (third-party and catalogue wording stay in the full local edition)."""
    if not md:
        return {}
    keep = ("pair_id", "need", "need_direction", "target_levels", "label", "asserted_direction", "abstention_classes", "label_before_group_guard",
            "reference_label", "reference_state", "reference_status", "measure_kind", "independence", "agreement", "next_check")
    pairs = [{k: p[k] for k in keep} | {"records": [{"target_level": r["target_level"], "components": r["components"], "components_in_module_targets": r["components_in_module_targets"]} for r in p["records"]]}
             for p in md["pairs"]]
    return {"status": md["status"], "counts": md["counts"], "pairs": pairs,
            "by_need": [{k: b[k] for k in ("need", "need_direction", "pairs", "by_live_label", "by_reference_label")} for b in md["by_need"]],
            "module_by_need": md["module_by_need"], "compounds_withheld": len(md["by_compound"])}


def render_matching_direction(md: dict, full: bool, needs: list[dict]) -> str:
    """IT19 P6: matching direction, abstention and limits, server-rendered (reads without JavaScript). Both searches: need -> interventions
    (module-wide counts and the evaluated pairs ordered by need) and intervention -> needs (full edition; counts only in the shareable one)."""
    if not md:
        return ""
    U = UI_IT
    C = md["counts"]
    nm = {n["id"]: n for n in needs}
    nlab = lambda nid: NEED_IT.get(nid, (nm.get(nid) or {}).get("short", nid))
    dirw = lambda d: U.get("dir_" + d, d)
    lab = lambda p: U["md_lab_" + (p["asserted_direction"] or "abstained")]
    lims = [U["md_lim_1"].format(p=C["pairs"], c=C["compounds"], d=C["determinate"], f=C["determinate_functional"], k=C["determinate_class_level"]),
            U["md_lim_2"], U["md_lim_3"], U["md_lim_4"], U["md_lim_5"].format(i=C["determinate_independent"], d=C["determinate"])]
    bl, br, ba = C["by_live_label"], C["by_reference_label"], C["by_agreement"]
    ad = ba.get("asserted_and_agrees", 0) + ba.get("asserted_and_disagrees", 0)
    head = (f'<details class="inl" id="matching-direction"><summary>{E(U["md_h"])} <span class="mx-badge">{E(U["md_badge"])}</span></summary>'
            f'<p class="mini"><b>{E(U["md_badge"])}.</b> {E(U["md_lead"])}</p>'
            f'<div class="note"><b>{E(U["md_lim_h"])}.</b><ul class="mini">' + "".join(f'<li>{E(x)}</li>' for x in lims) + '</ul></div>'
            f'<p class="mini">{E(U["md_counts"].format(p=C["pairs"], a=bl.get("compatible", 0), o=bl.get("opposite", 0), x=bl.get("abstained", 0), rc=br.get("compatible", 0), ro=br.get("opposite", 0), ri=br.get("indeterminable", 0), ru=br.get("unknown", 0), ag=ba.get("asserted_and_agrees", 0), ad=ad, g=C["changed_by_group_guard"]))}</p>'
            f'<details class="inl"><summary>{E(U["md_how_h"])}</summary><ul class="mini"><li>{E(U["md_how_1"])}</li><li>{E(U["md_how_2"])}</li><li>{E(U["md_how_3"])}</li></ul></details>'
            f'<p class="mini"><b>{E(U["md_src_h"])}:</b> {E(U["md_src_need"])}; {E(U["md_src_label"])}; {E(U["md_src_ref"])}; {E(U["md_src_before"])}.'
            + (" " + E("; ".join(f"{k}: {v}" for k, v in md["sources"].items())) if full else "") + '</p>')
    # need -> interventions, module-wide
    rows = []
    for nid, m in md["module_by_need"].items():
        bylab = ", ".join(f'{E(U["md_lab_" + ("compatible" if k == "consistent" else "opposite" if k == "opposed" else "abstained")])} {v}' for k, v in m["by_label"].items())
        bylvl = "; ".join(f'{E(U.get("lvl_" + l, l))}: ' + ", ".join(f'{v} {E(U["md_lab_" + ("compatible" if k == "consistent" else "opposite" if k == "opposed" else "abstained")])}' for k, v in d.items()) for l, d in m["by_target_level"].items())
        ab = "; ".join(f'{E(U["abst_" + k])}: {v}' for k, v in m["abstained_by_class"].items())
        if m["group_records_held_back"]:
            ab += '<br><span class="mut">' + "; ".join(E(U["abst_group_counts"].format(i=i, n=n)) for n, i in m["group_records_held_back"]) + '</span>'
        rows.append(f'<tr><th scope="row" data-label="{E(U["md_c_need"])}">{E(nlab(nid))}<br><span class="mini">{E(dirw(m["need_direction"]))}</span></th>'
                    f'<td data-label="{E(U["md_c_rows"])}">{m["rows"]}</td><td data-label="{E(U["md_c_bylabel"])}">{bylab}</td><td data-label="{E(U["md_c_bylevel"])}" class="mini">{bylvl}</td><td data-label="{E(U["md_c_abst"])}" class="mini">{ab or E(U["md_none"])}</td></tr>')
    need_tab = (f'<h4>{E(U["md_need_h"])}</h4><p class="mini">{E(U["md_need_note"])}</p><div class="tblwrap"><table class="tbl stk"><thead><tr><th>{E(U["md_c_need"])}</th><th>{E(U["md_c_rows"])}</th>'
                f'<th>{E(U["md_c_bylabel"])}</th><th>{E(U["md_c_bylevel"])}</th><th>{E(U["md_c_abst"])}</th></tr></thead><tbody>' + "".join(rows) + '</tbody></table></div>')
    # evaluated pairs, ordered by need
    prow = []
    for p in sorted(md["pairs"], key=lambda p: (p["need"], p["pair_id"])):
        nd = nm.get(p["need"]) or {}
        dir_on = p.get("need_direction_on") or (nd.get("intervention_direction") or {}).get("on", "")
        if full:
            recs = ", ".join(r["chembl_target_id"] for r in p["records"])
            intv = f'<b>{E(p["compound"])}</b> ({E(p["parent_chembl_id"])})<br><span class="mini">{E(", ".join(p["actions"]))} · {E(", ".join(p["targets"]))} · {E(recs)}</span>'
        else:
            intv = f'<span class="mut">{E(U["md_withheld_int"])}</span>'
        lvl = "<br>".join(E(md_level_text(r)) for r in p["records"])
        rel = f'<b>{E(lab(p))}</b>' + (f' <span class="mini">({E(U["md_mixed"])})</span>' if p["label"].startswith("mixed:") else "")
        before = p.get("label_before_group_guard")
        if before and before != p["label"]:
            rel += f' <span class="mini">({E(U["md_before"])}: {E(U["md_lab_" + ("compatible" if before == "consistent" else "opposite" if before == "opposed" else "abstained")] if ":" not in before else before)})</span>'
        if p["abstention_classes"]:
            rel += f'<br><span class="mini">{E(U["md_why"])}: {E(md_reason_text(p))}</span>'
            if full:
                rel += f'<details class="inl"><summary class="mini">{E(U["md_raw_reason"])}</summary><p class="mini">' + E(" | ".join(p["abstention_reasons"])) + '</p></details>'
        ev = (f'<b>{E(U["md_ref_" + p["reference_label"]])}</b> · {E(U.get("md_rs_" + p["reference_status"], p["reference_status"]))}'
              f'<br><span class="mini">{E(U["md_mkind_" + p["measure_kind"]])}; {E(U["md_ind_" + p["independence"]])}</span>'
              f'<br><span class="mini">{E(U["md_agr_" + p["agreement"]])}</span>')
        if full:
            ev += f'<details class="inl"><summary class="mini">{E(U["md_locator"])}</summary><p class="mini">{E(p["measure_type"])}; {E(p["reference_locator"])}</p></details>'
        miss = E(p["missing_datum"]) if (full and p.get("missing_datum")) else (E(U.get("md_rs_" + p["reference_status"], "")) if p["reference_state"] != "determinate" else E(U["md_none"]))
        prow.append(f'<tr id="md-{E(p["pair_id"])}"><th scope="row" data-label="{E(U["md_c_pair"])}">{E(p["pair_id"])}</th>'
                    f'<td data-label="{E(U["md_c_need"])}">{E(nlab(p["need"]))}<br><span class="mini">{E(dirw(p["need_direction"]))}' + (f' · {E(dir_on)}' if full and dir_on else '') + '</span></td>'
                    f'<td data-label="{E(U["md_c_int"])}">{intv}</td><td data-label="{E(U["md_c_lvl"])}" class="mini">{lvl}</td><td data-label="{E(U["md_c_rel"])}">{rel}</td>'
                    f'<td data-label="{E(U["md_c_ev"])}">{ev}</td><td data-label="{E(U["md_c_miss"])}" class="mini">{miss}</td><td data-label="{E(U["md_c_next"])}" class="mini">{E(U["md_next_" + p["next_check"]])}</td></tr>')
    pair_tab = (f'<h4>{E(U["md_pairs_h"])}</h4><p class="mini">{E(U["md_pairs_note"])}</p><div class="tblwrap"><table class="tbl stk"><thead><tr><th>{E(U["md_c_pair"])}</th><th>{E(U["md_c_need"])}</th><th>{E(U["md_c_int"])}</th>'
                f'<th>{E(U["md_c_lvl"])}</th><th>{E(U["md_c_rel"])}</th><th>{E(U["md_c_ev"])}</th><th>{E(U["md_c_miss"])}</th><th>{E(U["md_c_next"])}</th></tr></thead><tbody>' + "".join(prow) + '</tbody></table></div>')
    # intervention -> needs
    if full:
        byp = {p["pair_id"]: p for p in md["pairs"]}
        items = "".join(f'<li><b>{E(c["compound"])}</b>: ' + "; ".join(f'<a href="#md-{E(x)}">{E(nlab(byp[x]["need"]))}</a> → {E(lab(byp[x]))}' for x in c["pairs"]) + '</li>' for c in md["by_compound"])
        cmp_ = f'<h4>{E(U["md_cmp_h"])}</h4><p class="mini">{E(U["md_cmp_note"])}</p><ul class="mini">{items}</ul>'
    else:
        cmp_ = f'<h4>{E(U["md_cmp_h"])}</h4><p class="mini">{E(U["md_cmp_withheld"])} ({md.get("compounds_withheld", 0)})</p>'
    return head + need_tab + pair_tab + cmp_ + '</details>'




def rk_badges(u: dict, origin: bool = True) -> str:
    U = UI_IT
    if not origin:
        return f'<span class="chip rk-type rk-type-{E(u["unit_type"])}" title="{E(U["rk_ty_h"])}">{E(U["rk_ty_" + u["unit_type"]])}</span>'
    return (f'<span class="chip rk-type rk-type-{E(u["unit_type"])}" title="{E(U["rk_ty_h"])}">{E(U["rk_ty_" + u["unit_type"]] if "rk_ty_" + u["unit_type"] in U else u["unit_type"])}</span> '
            f'<span class="chip rk-origin rk-or-{E(u["origin"])}" title="{E(U["rk_or_h"])}">{E(U["rk_or_" + u["origin"]])}</span>')


def rk_label(u: dict) -> str:
    return u["label"]


def rk_g(g: str, long: bool = False) -> str:
    U = UI_IT
    if g not in RK_GROUP_IDS:
        return E(str(g))
    return f'<span class="grp rg rg-{g}" title="{E(U["rk_gp_" + g])}">{E(U["rk_g_" + g] if long else g)}</span>'


def rk_units_by_id(R: dict) -> dict:
    return {u["id"]: u for u in R["units"]}


def rk_item(R: dict, view: str, uid: str, full: bool) -> str:
    U = UI_IT
    u = rk_units_by_id(R)[uid]
    sel = R["selections"][view]
    obj = sel["objective"][uid]
    va = u["views"][obj]
    other = "partial" if obj == "broad" else "broad"
    ov = u["views"][other]
    ev = va["evidence"]
    ls = va.get("lead_summary") or {}
    lead_need = va["lead_need"]
    pw = {p["need"]: p for p in u["pathways"]}
    sg = ", ".join(f"{n} {k}" for k, n in (ls.get("wwox_signs") or {}).items()) or "no signed WWOX-system assertion"
    ctx = (f'{ev["species"] or "—"}; {ev["genotype"] or "—"}; {ev["depth"] or "—"}' if ev["in_wwox"] else f'no WWOX-system result of the intervention; best signal outside WWOX ({ev["scope"] or "none"}; {ev["species"] or "—"})')
    reason = (f'{R["meta"]["groups_en"][va["group"]]["label"]}: lead position {va["lead"]} on {lead_need}. On that need: {sg}; outside WWOX {ls.get("outside_favourable", 0)} favourable and {ls.get("outside_null_or_harm", 0)} null or harm. '
              f'Mechanism: {u["comp"]["M"]["text"]}.')
    paths = "; ".join(f'{NEED_IT.get(p["need"], p["need"])} [{p["position"]}; {U["rk_le_" + p["link_evidence"]]}' + ("; azione opposta" if p["opposed_action"] else "") + "]" for p in u["pathways"])
    srcs = " ".join(f'<a href="https://pubmed.ncbi.nlm.nih.gov/{E(p)}/" rel="noopener noreferrer">PMID {E(p)}</a>' for p in u["pmids"]) or E(U["rk_none"])
    lim = va["main_limit"]
    ev_txt = (("carrier of the position, " if ev.get("carrier_of_position") else "") + f'{ev["id"]}: {ev["text"]}') + (f' (+{ev["other_favourable_wwox_assertions"]} other favourable WWOX-system assertion(s) on the unit)' if ev.get("other_favourable_wwox_assertions") else "")
    ctr = ", ".join(NEED_IT.get(n, n) for n in va["counter_needs"])
    oth = ""
    if ov.get("member"):
        oth = f'<dt>{E(U["rk_i_also"])}</dt><dd>{rk_g(ov["group"])} <span class="mini mut">{E(OBJ_IT[other])}: {E(U["rk_pos_on"])} {E(str(ov.get("lead")))}</span></dd>'
    nx = va["next"]
    return (f'<article class="rk-item" data-unit="{E(uid)}" data-view="{E(view)}"><h4>{E(str(sel["top"].index(uid) + 1))}. {E(rk_label(u))} {rk_badges(u)} {rk_g(va["group"])}</h4>'
            f'<dl class="rk-dl">'
            f'<dt>{E(U["rk_i_promise"])}</dt><dd>{rk_g(va["group"], True)}</dd>'
            f'<dt>{E(U["rk_i_depthf"])}</dt><dd>{E(u["depth"])} <span class="mini mut">{E(u["depth_text"])}</span></dd>'
            f'<dt>{E(U["rk_i_nx"])}</dt><dd><span class="chip rk-nx rk-nx-{va["next_priority"]["level"]}" title="{E(U["rk_nxp_" + va["next_priority"]["level"]])}">{E(U["rk_nx_" + va["next_priority"]["level"]])}</span> <span class="mini">{E(U["rk_i_stake"])}: {E(va["next_priority"]["stake"])}</span></dd>'
            f'<dt>{E(U["rk_i_feasf"])}</dt><dd>{E(", ".join(va["next_priority"]["feasibility_flags"]))} <span class="mini mut">{E(va["next_priority"]["feasibility_text"])}</span></dd>'
            f'<dt>{E(U["rk_i_evmol"])}</dt><dd>{E(u["evidence_level"]["of_molecule"])}</dd>'
            f'<dt>{E(U["rk_i_evmech"])}</dt><dd>{E(u["evidence_level"]["of_mechanism_or_class"])} <span class="mini mut">{E(u["evidence_level"]["attribution_rule"])}</span></dd>'
            f'<dt>{E(U["rk_i_obj"])}</dt><dd>{E(OBJ_IT[obj])}' + (f' <span class="mini">({E(va["objective_note"])})</span>' if va.get("objective_note") else "") + '</dd>'
            f'<dt>{E(U["rk_i_track"])}</dt><dd>{E(", ".join("Track " + t for t in u["tracks"]) or U["rk_unknown"])}</dd>'
            f'<dt>{E(U["rk_i_access"])}</dt><dd>{E(u["access"])}</dd>'
            f'<dt>{E(U["rk_i_context"])}</dt><dd>{E(ctx)}</dd>'
            f'<dt>{E(U["rk_i_reason"])}</dt><dd>{E(reason)}</dd>'
            f'<dt>{E(U["rk_i_evid"])}</dt><dd>{E(ev_txt)}</dd>'
            f'<dt>{E(U["rk_i_limit"])}</dt><dd>{E(lim)}</dd>'
            + (f'<dt>{E(U["rk_i_counter"])}</dt><dd>{E(ctr)}</dd>' if ctr else "")
            + (f'<dt>{E(U["rk_i_cstat"])}</dt><dd><ul class="mini">' + "".join(f"<li>{E(t)}</li>" for t in va["counter_statements"]) + "</ul></dd>" if va.get("counter_statements") else "")
            + (f'<dt>{E(U["rk_i_notes"])}</dt><dd>{E(" ".join(va["notes"]))}</dd>' if va.get("notes") else "")
            + oth
            + f'<dt>{E(U["rk_i_paths"])}</dt><dd>{E(paths)} <span class="mini mut">{E(U["rk_p_den"].format(n=len(u["pathways"]), m=R["meta"]["needs_total"]))}</span></dd>'
            f'<dt>{E(U["rk_i_next"])}</dt><dd>{E(nx["question"])} <span class="mini mut">[{E(U[KIND_KEY[nx["kind"]]] if nx.get("kind") in KIND_KEY else (nx.get("kind") or "—"))}]</span></dd>'
            f'<dt>{E(U["rk_i_feas"])}</dt><dd>{E(nx.get("feasibility") or "—")}</dd>'
            f'<dt>{E(U["rk_i_rise"])}</dt><dd>{E(va["triggers"]["rise"])}' + (f' <span class="mini">{E(nx["would_change"])}</span>' if nx.get("would_change") else "") + '</dd>'
            f'<dt>{E(U["rk_i_fall"])}</dt><dd>{E(va["triggers"]["fall"])}</dd>'
            f'<dt>{E(U["rk_i_leave"])}</dt><dd>{E(va["triggers"]["leave"])}</dd>'
            f'<dt>{E(U["rk_i_src"])}</dt><dd>{srcs}</dd>'
            f'<dt>{E(U["rk_i_date"])}</dt><dd>{E(R["meta"]["as_of"])} <span class="mini mut">{E(U["rk_i_depth"])}: {E(u["depth"])} {E(u["depth_text"])}</span></dd></dl></article>')


def rk_row_attrs(R: dict, u: dict) -> str:
    g = {v: (u["views"][v].get("group") if u["views"][v].get("member") else "") for v in ("broad", "partial")}
    gen = [x for x in (g["broad"], g["partial"]) if x]
    gen_g = min(gen, key=RK_GROUP_IDS.index) if gen else ("" if u["class"] == "EXCL" else "GU")
    evq = sorted({u["views"][v]["evq"] for v in ("broad", "partial") if u["views"][v].get("member") and u["views"][v].get("evq")})
    needs = sorted({p["need"] for p in u["pathways"]})
    return (f'data-unit="{E(u["id"])}" data-type="{E(u["unit_type"])}" data-origin="{E(u["origin"])}" data-nx="{E(" ".join(sorted({u["views"][v]["next_priority"]["level"] for v in ("broad", "partial") if u["views"][v].get("member") and u["views"][v].get("next_priority")})))}" data-class="{u["class"]}" data-g-general="{E(gen_g)}" data-g-broad="{E(g["broad"])}" data-g-partial="{E(g["partial"])}" data-track="{E(" ".join(u["tracks"]))}" '
            f'data-needs="{E(" ".join(needs))}" data-access="{E(" ".join(u["access_cats"] or ["none"]))}" data-evq="{E(" ".join(evq))}" '
            f'data-text="{E((u["label"] + " " + " ".join(u["cards"]) + " " + " ".join(NEED_IT.get(n, n) for n in needs)).lower())}"')


def rk_unit_detail(R: dict, u: dict, full: bool) -> str:
    U = UI_IT
    c = u["comp"]
    W, M, T, Pm, X, Un = c["W"], c["M"], c["T"], c["P"], c["X"], c["U"]
    pths = u["pathways"]
    shared = {}
    for o in R["units"]:
        if o["id"] == u["id"]:
            continue
        for p in o["pathways"]:
            shared.setdefault(p["need"], []).append(o["id"])
    prow = "".join(f'<tr><td data-label="{E(U["rk_p_need"])}">{E(NEED_IT.get(p["need"], p["need"]))}<div class="mut mini">{E(p["need"])}</div></td><td data-label="{E(U["rk_p_thread"])}">{E(THREAD_IT.get(p["thread"], (p["thread"],))[0])}</td>'
                   f'<td data-label="{E(U["rk_p_obj"])}">{E(OBJ_IT[p["objective"]])}</td><td data-label="{E(U["rk_p_pos"])}">{pos_chip(p["position"])}'
                   + (f' <span class="mini mut">{E(U["rk_p_conflict"])}: {E("; ".join(f"{k}={v}" for k, v in sorted(p["position_by_card"].items())))}</span>' if p["same_need_conflict"] else "") + '</td>'
                   f'<td data-label="{E(U["rk_p_link"])}">{E(U["rk_le_" + p["link_evidence"]])}</td><td data-label="{E(U["rk_p_opp"])}">{E(U["rk_yes"] if p["opposed_action"] else U["rk_no"])}</td>'
                   f'<td data-label="{E(U["rk_p_shared"])}">{E(", ".join(shared.get(p["need"], [])) or "—")}</td></tr>' for p in pths)
    members = ""
    if full and isinstance(u["members"], list) and u["members"]:
        members = f'<h5>{E(U["rk_c_mem"])}</h5><ul class="mini">' + "".join(f'<li>{E(m["name"])} <span class="mut">{E(m["family"])}; {E(", ".join(m["roles"]))}; {E(", ".join(m["status"] or []) or "—")}'
                                                                                       + (f'; name twins not merged: {E(", ".join(m["twins"]))}' if m["twins"] else "") + '</span></li>' for m in u["members"]) + "</ul>"
    elif not full:
        members = f'<p class="mini mut">{E(U["rk_c_members_n"])}: {numit("rk.members." + u["id"], u["members"])}</p>'
    qual = ""
    for q in Pm.get("qualification") or []:
        qual += f'<br><span class="mini"><b>{E(U["rk_c_qual"])} {E(q["case"])}:</b> {E(U["rk_c_qual_status"])}: {E(q["status"])}' + (f'; {E(q["new_decision"])}; {E(q["quantitative"])}; {E(U["rk_c_exp"])}: {E(q["human_exposure"])}; {E(U["rk_c_qual_nerv"])}: {E(q["nervous_system_data"])}; {E(U["rk_c_qual_ctr"])}: {E(q["contrary"])}; {E(U["rk_c_qual_unk"])}: {E(q["unknown"])}' if "quantitative" in q else "") + '</span>'
    pharm = f'<dd>{E(Pm["state"])}' + qual + (f'<br><span class="mini">{E(U["rk_c_pot"])}: {E(Pm["potency_with_assay_context"])}<br>{E(U["rk_c_exp"])}: {E(Pm["human_exposure"])}<br>{E(U["rk_c_brain"])}: {E(Pm["brain_penetration"])}</span>' if "potency_with_assay_context" in Pm else "") + "</dd>"
    return (f'<details class="inl rk-detail" data-unit="{E(u["id"])}"><summary>{E(U["rk_c_sum"])}</summary><dl class="rk-dl">'
            f'<dt>{E(U["rk_c_W"])}</dt><dd>{E(W["text"])} <span class="mini mut">{E(U["rk_c_rep"])}: {E(W["replication"])}; wild-type-only assertions {W["wild_type_only_assertions"]}</span></dd>'
            f'<dt>{E(U["rk_c_M"])}</dt><dd>{E(M["text"])}</dd>'
            f'<dt>{E(U["rk_c_T"])}</dt><dd>track {E(", ".join(T["track"]) or "UNKNOWN")}; species {E(", ".join(T["species_of_wwox_assertions"]))}' + (f'; {E(" ".join(T["transfer_limits"])[:420])}' if T["transfer_limits"] else "") + '</dd>'
            f'<dt>{E(U["rk_c_P"])}</dt>{pharm}'
            f'<dt>{E(U["rk_c_X"])}</dt><dd>{X["wwox_null_harm_mixed"]} {E(U["rk_x_w"])}; {X["outside_wwox_null_or_harm"]} {E(U["rk_x_o"])}; {X["need_level_counter_items"]} {E(U["rk_x_n"])}; {len(X["opposed_action_needs"])} {E(U["rk_x_opp"])}'
            + (f' <span class="mini mut">{E("; ".join(X["tags"][:4]))}</span>' if X["tags"] else "") + '</dd>'
            f'<dt>{E(U["rk_c_U"])}</dt><dd>{E(Un["text"])}; unknown: {E("; ".join(Un["unknown"]))}</dd>'
            + (f'<dt>{E(U["rk_c_merge"])}</dt><dd>{E(u["merge_reason"])}</dd>' if u["merge_reason"] else "")
            + (f'<dt>{E(U["rk_c_ex"])}</dt><dd>{E(", ".join(U["hyp_r_" + r] for r in u["model_exclusions"]))}</dd>' if u["model_exclusions"] else "")
            + f'</dl><h5>{E(U["rk_me_h"])}</h5><div class="scrollx"><table class="tbl stk"><thead><tr><th>{E(U["rk_me_member"])}</th><th>{E(U["rk_me_tested"])}</th><th>{E(U["rk_me_what"])}</th><th>{E(U["rk_me_src"])}</th><th>{E(U["rk_me_depth"])}</th></tr></thead><tbody>'
            + "".join(f'<tr><td data-label="{E(U["rk_me_member"])}">{E(m["member"])}<div class="mini mut">{E(U["rk_me_type_" + m["member_type"]])}</div></td><td data-label="{E(U["rk_me_tested"])}">{E(U["rk_yes"] if m["tested_in_wwox_system"] == "yes" else U["rk_no"])}'
                      + (f' <span class="mini">({m["wwox_assertions"]}: {E(", ".join(f"{n} {k}" for k, n in m["signs"].items()))})</span>' if m["wwox_assertions"] else "") + '</td>'
                      f'<td data-label="{E(U["rk_me_what"])}">{E(m["what"])}</td><td data-label="{E(U["rk_me_src"])}">{E(", ".join(m["source_pmids"]) or "—")}</td><td data-label="{E(U["rk_me_depth"])}">{E(m["depth"] or "—")}</td></tr>' for m in u["member_evidence"])
            + f'</tbody></table></div><h5>{E(U["rk_p_h"])}</h5><div class="scrollx"><table class="tbl stk"><thead><tr><th>{E(U["rk_p_need"])}</th><th>{E(U["rk_p_thread"])}</th><th>{E(U["rk_p_obj"])}</th><th>{E(U["rk_p_pos"])}</th><th>{E(U["rk_p_link"])}</th><th>{E(U["rk_p_opp"])}</th><th>{E(U["rk_p_shared"])}</th></tr></thead><tbody>'
            + (prow or f'<tr><td colspan="7" data-label="{E(U["rk_p_need"])}">{E(U["rk_none"])}</td></tr>') + f'</tbody></table></div><p class="mini mut">{E(U["rk_p_den"].format(n=len(pths), m=R["meta"]["needs_total"]))} {E(U["rk_p_comp"])}</p>' + members + '</details>')


OBJ_IT = {"broad": "Broad and lasting recovery", "partial": "Partial benefit or bridge"}


PILOT_COMPOUND_L10N = {"4-PBA / phenylbutyric acid": {"fr": "4-PBA / acide phénylbutyrique", "de": "4-PBA / Phenylbuttersäure", "es": "4-PBA / ácido fenilbutírico"}}


def render_matching_pilot(cases: list[dict]) -> str:
    U = UI_IT
    if not cases:
        return ""
    rows = []
    states = {"favorable": U["res_favourable"], "unfavorable": U["res_unfavourable"], "unknown": U["rk_unknown"]}
    for c in cases:
        ev = c["evidence_of_this_member"]
        direct = ", ".join(ev["assertion_ids"]) or U["pl_none"]
        requirements = "".join(f'<li><b>{E(states[r["state"]])}</b>: {lx(r["question"])} — {lx(r["reason"])}</li>' for r in c["development_requirements"])
        sources = "; ".join(c["source_pointers"])
        rows.append(f'<tr><th scope="row">{E(PILOT_COMPOUND_L10N.get(c["compound"], {}).get(CUR["lang"], c["compound"]))}<br><span class="mini">{lx(c["action"])}</span></th>'
                    f'<td>{lx(c["context"])}<br><b>{E(U["pl_benefit"])}</b> {lx(c["benefit_hypothesis"])}'
                    f'<br><span class="mini">{E(direct)}. {lx(c["evidence_limit"])}</span>'
                    f'<dl class="mini pilot-why"><dt>{E(U["pl_why"])}</dt><dd>{lx(c["generating_path"])}</dd>'
                    f'<dt>{E(U["pl_support"])}</dt><dd>{lx(c["supporting_evidence"])}</dd>'
                    f'<dt>{E(U["pl_refute"])}</dt><dd>{lx(c["refutation"])}</dd></dl>'
                    f'<details><summary>{E(U["pl_sources"])}</summary><p class="mini">{E(sources)}</p>'
                    f'<p class="mini">{E(", ".join(c["discovery_logic"]))}</p></details></td>'
                    f'<td>{lx(c["research_priority"])}<br>{lx(c["research_question"])}</td>'
                    f'<td>{lx(c["development_scope"])}<ul class="mini">{requirements}</ul>'
                    f'<p class="mini"><b>{E(U["pl_despite"])}</b> {lx(c["research_despite_requirements"])}</p></td></tr>')
    return ('<details class="inl" id="matching-v3"><summary>' + E(U["pl_sum"]) + '</summary>'
            '<p class="mini">' + E(U["pl_intro"]) + '</p>'
            + ('' if CUR["lang"] == "en" else '<p class="mini mut pilot-note">' + E(U["sec_en_src"]) + '</p>') +
            '<table class="tbl"><thead><tr><th>' + E(U["dc_h_cmp"]) + '</th><th>' + E(U["pl_h_ctx"]) + '</th>'
            '<th>' + E(U["pl_h_next"]) + '</th><th>' + E(U["pl_h_req"]) + '</th></tr></thead><tbody>' + "".join(rows) + '</tbody></table></details>')


DEEPENED_LEVEL_IT = {
    "catalogued": ("Catalogued", "○", "the compound is only in the catalogue, with no documented link to a need"),
    "linked": ("Linked", "◔", "documented action on a target linked to a need; no quantitative reading, or only non-quantitative clinical observations"),
    "deepened": ("Deepened", "◑", "identity, action and quantitative potency read and graded; no functional measurement in a relevant system"),
    "functional_measure": ("Functional measurement exists", "●", "a functional measurement exists in a relevant system, stated in the case; it may be non-specific or may not distinguish genotypes; it is not proof of benefit"),
    "hypothetical": ("Still hypothetical", "◇", "hypothesis without a measurement for the specific step"),
}


def render_deepened_cases(cases: list[dict], n_shareable: int = 0) -> str:
    """Deepened cases side by side (IT15 P7, shareable projection IT16 P7). The level is shown as text and a symbol, never by colour alone.
    A case without external_precedent is the shareable projection: those two columns are replaced by one note and no source path is printed."""
    U = UI_IT
    if not cases:
        if n_shareable:
            return (f'<details class="inl" id="deepened-cases"><summary>{E(U["dc_sum_short"])}</summary><p class="mini">{n_shareable} {E(U["dc_n_note"])}</p></details>')
        return ""
    short = all("external_precedent" not in c for c in cases)
    legend = "".join(f'<li><span class="lvl lvl-{k}">{v[1]} {E(v[0])}</span> {E(v[2])}</li>' for k, v in DEEPENED_LEVEL_IT.items())
    rows = []
    for c in cases:
        lab, sym, _ = DEEPENED_LEVEL_IT[c["level"]]
        head = f'<tr id="dc-{E(c["case_id"])}"><th scope="row"><span class="lvl lvl-{E(c["level"])}">{sym} {E(lab)}</span><br>{E(c["question"])}</th>'
        if short:
            rows.append(head + f'<td>{E(c["compound_action"])}</td><td>{E(c["system"])}</td><td>{E(c["wwox_evidence"])}</td><td>{E(c["counter_evidence"])}</td><td>{E(c["next_experiment"])}</td></tr>')
            continue
        src = "; ".join(c["sources"])
        rows.append(head + f'<td>{E(c["compound_action"])}</td><td>{E(c["system"])}</td><td>{E(c["wwox_evidence"])}</td><td>{E(c["external_precedent"])}</td>'
                    f'<td>{E(c["pharmacology"])}<br><span class="mini"><b>{E(U["dc_limits"])}</b> {E(c["pharmacology_limits"])}</span></td><td>{E(c["counter_evidence"])}</td>'
                    f'<td>{E(c["next_experiment"])}<details><summary class="mini">{E(U["rk_i_src"])}</summary><p class="mini">{E(src)}</p></details></td></tr>')
    if short:
        th = "".join(f"<th>{E(U[k])}</th>" for k in ("dc_h_q", "dc_h_cls", "tc_sys", "dc_h_ev", "rk_t_ctr", "hyp_next"))
        note = f'<p class="mini">{E(U["dc_note_short"])}</p>'
    else:
        th = "".join(f"<th>{E(U[k])}</th>" for k in ("dc_h_q", "dc_h_cmp", "tc_sys", "dc_h_ev", "bf_f4", "dc_h_pharm", "rk_t_ctr", "hyp_next"))
        note = ""
    return ('<details class="inl" id="deepened-cases"><summary>' + E(U["dc_sum"]) + '</summary>'
            '<p class="mini">' + E(U["dc_intro"]) + '</p>' + note
            + '<ul class="lvl-legend mini">' + legend + '</ul>'
            '<div class="tblwrap"><table class="tbl"><thead><tr>' + th + '</tr></thead><tbody>'
            + "".join(rows) + '</tbody></table></div></details>')


def render_ranking(P: dict) -> str:
    R = P["cur"].get("ranking")
    if not R:
        return ""
    U = UI_IT
    full = P["source"] == "full"
    units = R["units"]
    M = R["meta"]
    groups_legend = "".join(f'<li>{rk_g(g)} <b>{E(U["rk_g_" + g].split(" · ", 1)[1])}.</b> <span class="mini">{E(U["rk_gp_" + g])}</span></li>' for g in RK_GROUP_IDS)
    cl_rows = "".join(f'<tr><th scope="row">{E(U["rk_cl_" + k])}</th><td>{numit("rk.class." + k, M["by_class"][k])}</td><td class="mini">{E(U["rk_cl_" + k + "_t"])}</td></tr>' for k in RK_CLASSES)
    # top lists (all three rendered; the page script shows the chosen one)
    blocks = []
    for v in RK_VIEWS:
        s = R["selections"][v]
        items = "".join(rk_item(R, v, uid, full) for uid in s["top"]) or f'<p class="state-none">{E(U["rk_top_none"])}</p>'
        by = rk_units_by_id(R)
        apart = "".join(f'<li>{rk_g(a["group"])} {E(by[a["id"]]["label"])} <span class="mini mut">({E(OBJ_IT[a["objective"]])})</span></li>' for a in s["apart"])
        vn = next((R_u["views"]["broad"]["view_note"] for R_u in R["units"] if v == "broad" and R_u["views"]["broad"].get("view_note")), "")
        blocks.append(f'<div class="rk-view" data-view="{v}"><h3>{E(U["rk_top_h"])}: {E(U["rk_v_" + v])} ({numit("rk.top." + v, len(s["top"]))})</h3>' + (f'<p class="mini note">{E(U["rk_cov_note"])} <span class="mut">({E(vn)})</span></p>' if vn else "") + f'{items}'
                      f'<details class="inl"><summary>{E(U["rk_apart_h"])} ({numit("rk.apart." + v, len(s["apart"]))})</summary><p class="mini mut">{E(U["rk_apart_note"])}</p><ul class="mini rk-apart">{apart}</ul></details></div>')
    # filter controls
    needs = sorted({p["need"] for u in units for p in u["pathways"]})
    accs = sorted({a for u in units for a in (u["access_cats"] or ["none"])})
    opt = lambda vals, lab: f'<option value="">{E(U["rk_f_any"])}</option>' + "".join(f'<option value="{E(v)}">{E(lab(v))}</option>' for v in vals)
    controls = (f'<div id="rk-ctl" role="group" aria-label="{E(U["rk_ctl_view"])}"><div class="fbar">'
                f'<label>{E(U["rk_ctl_view"])}<select id="rk-view">' + "".join(f'<option value="{v}">{E(U["rk_v_" + v])}</option>' for v in RK_VIEWS) + '</select></label>'
                f'<label>{E(U["rk_f_type"])}<select id="rk-type">' + opt([v for v in RK_TYPES if not (P["source"] == "shareable" and v == "gene_therapy")], lambda v: U["rk_ty_" + v]) + '</select></label>'
                f'<label>{E(U["rk_f_origin"])}<select id="rk-origin">' + opt(RK_ORIGINS, lambda v: U["rk_or_" + v]) + '</select></label>'
                f'<label>{E(U["rk_f_nx"])}<select id="rk-nx">' + opt(RK_NX, lambda v: U["rk_nx_" + v]) + '</select></label>'
                f'<label>{E(U["rk_f_class"])}<select id="rk-class">' + opt(RK_CLASSES, lambda v: U["rk_cl_" + v]) + '</select></label>'
                f'<label>{E(U["rk_f_group"])}<select id="rk-group">' + opt(RK_GROUP_IDS, lambda v: U["rk_g_" + v]) + '</select></label>'
                f'<label>{E(U["rk_f_track"])}<select id="rk-track">' + opt(["A", "B"], lambda v: "Track " + v) + '</select></label>'
                f'<label>{E(U["rk_f_need"])}<select id="rk-need">' + opt(needs, lambda v: NEED_IT.get(v, v)) + '</select></label>'
                f'<label>{E(U["rk_f_access"])}<select id="rk-access">' + opt(accs, lambda v: U.get("acc_" + v, v)) + '</select></label>'
                f'<label>{E(U["rk_f_evq"])}<select id="rk-evq">' + opt(RK_EVQ, lambda v: U["rk_evq_" + v]) + '</select></label>'
                f'<label>{E(U["rk_f_q"])}<input type="search" id="rk-q" placeholder="{E(U["rk_f_q_ph"])}"></label></div>'
                f'<div class="bar-actions noprint"><button type="button" id="rk-reset">{E(U["rk_btn_reset"])}</button><button type="button" id="rk-tsv">{E(U["rk_btn_tsv"])}</button><button type="button" id="rk-json">{E(U["rk_btn_json"])}</button>'
                f'<a class="btnlink" href="#section=rankingprint">{E(U["rk_btn_print1"])}</a><a class="btnlink" href="#section=ranking">{E(U["rk_btn_printall"])}</a><span class="cnt" id="rk-count" aria-live="polite"></span></div></div>')
    # full table
    def grp_cell(u, v):
        va = u["views"][v]
        if not va.get("member"):
            return f'<span class="mut mini">{E(U["rk_not_member"])}</span>' if u["class"] != "EXCL" else "—"
        return rk_g(va["group"]) + (' <span class="mini" title="counter-evidence on another need of this objective">◆</span>' if va["contested"] else "")
    trs = []
    def best_group(x):
        return min([RK_GROUP_IDS.index(x["views"][v]["group"]) for v in ("broad", "partial") if x["views"][v].get("member")] or [99])
    for u in sorted(units, key=lambda x: (best_group(x), x["label"].lower())):
        gen = [u["views"][v]["group"] for v in ("broad", "partial") if u["views"][v].get("member")]
        gen_g = min(gen, key=RK_GROUP_IDS.index) if gen else ("—" if u["class"] == "EXCL" else "GU")
        lead = ", ".join(f'{v}: {u["views"][v]["lead"]}' for v in ("broad", "partial") if u["views"][v].get("member") and u["views"][v].get("lead")) or "—"
        evq = ", ".join(sorted({U["rk_evq_" + u["views"][v]["evq"]] for v in ("broad", "partial") if u["views"][v].get("member") and u["views"][v].get("evq")})) or "—"
        ctr = u["comp"]["X"]
        trs.append(f'<tr class="rk-row" {rk_row_attrs(R, u)}><th scope="row" data-label="{E(U["rk_t_unit"])}">{E(u["label"])}<div>{rk_badges(u)}</div><div class="mut mini">{E(u["id"])} · {E(" ".join(u["cards"]))}</div></th>'
                   f'<td data-label="{E(U["rk_t_class"])}"><span class="chip rk-cl rk-cl-{u["class"]}" title="{E(U["rk_cl_" + u["class"] + "_t"])}">{E(U["rk_cl_" + u["class"]])}</span></td>'
                   f'<td data-label="{E(U["rk_t_gen"])}">{rk_g(gen_g) if gen_g != "—" else "—"}</td><td data-label="{E(U["rk_t_broad"])}">{grp_cell(u, "broad")}</td><td data-label="{E(U["rk_t_part"])}">{grp_cell(u, "partial")}</td>'
                   f'<td data-label="{E(U["rk_t_lead"])}">{E(lead)}</td><td data-label="{E(U["rk_t_evq"])}">{E(evq)}</td>'
                   f'<td data-label="{E(U["rk_t_ctr"])}">{ctr["wwox_null_harm_mixed"]} / {ctr["outside_wwox_null_or_harm"]}</td><td data-label="{E(U["rk_t_track"])}">{E(", ".join(u["tracks"]) or "—")}</td>'
                   f'<td data-label="{E(U["rk_t_acc"])}">{E(", ".join(U.get("acc_" + a, a) for a in (u["access_cats"] or ["—"])))}</td><td data-label="{E(U["rk_t_depth"])}">{E(u["depth"])}</td>'
                   f'<td data-label="{E(U["rk_nx_h"])}">{E(", ".join(sorted({U["rk_nx_" + u["views"][v]["next_priority"]["level"]].split(" ")[0] for v in ("broad", "partial") if u["views"][v].get("member") and u["views"][v].get("next_priority")})) or "—")}</td></tr>'
                   f'<tr class="rk-row-detail" data-unit="{E(u["id"])}"><td colspan="12">{rk_unit_detail(R, u, full)}</td></tr>')
    table = (f'<div class="scrollx"><table class="tbl stk rk-table" id="rk-table"><thead><tr><th>{E(U["rk_t_unit"])}</th><th>{E(U["rk_t_class"])}</th><th>{E(U["rk_t_gen"])}</th><th>{E(U["rk_t_broad"])}</th><th>{E(U["rk_t_part"])}</th>'
             f'<th>{E(U["rk_t_lead"])}</th><th>{E(U["rk_t_evq"])}</th><th>{E(U["rk_t_ctr"])} <span class="mini">(WWOX / {E("fuori")})</span></th><th>{E(U["rk_t_track"])}</th><th>{E(U["rk_t_acc"])}</th><th>{E(U["rk_t_depth"])}</th><th>{E(U["rk_nx_h"])}</th></tr></thead><tbody>'
             + "".join(trs) + '</tbody></table></div>')
    # inventory
    I = R["inventory"]
    q_rows = "".join(f'<tr><th scope="row">{E(U["rk_q_" + k])}</th><td>{numit("rk.inv.q." + k, I["by_first_order"].get(k, 0))}</td><td class="mini">{E(U["rk_inv_of"])} {numit("rk.inv.families." + k, I["families"])} {E(U["sel_u_f"])}</td></tr>' for k in ("Q1", "Q2", "Q3", "Q4", "Q5", "UNIT"))
    acc_rows = ", ".join(f'{E(U.get("acc_" + k, k))} {numit("rk.inv.acc." + k, v)}' for k, v in sorted(I["need_linked_by_access_category"].items()))
    unc_rows = "".join(f'<tr><th scope="row" data-label="{E(U["rk_unc_c_i"])}">{E(r["item"])}<div class="mini mut">{E(r["item_id"])} · {E(r["kind"])}</div></th><td data-label="{E(U["rk_unc_c_c"])}"><span class="chip rk-cl rk-cl-{r["class"]}">{E(U["rk_cl_" + r["class"]])}</span></td>'
                       f'<td data-label="{E(U["rk_unc_c_d"])}">{E(r["evaluation_depth"])}</td><td data-label="{E(U["rk_unc_c_r"])}">{E(r["reason"])}' + (f' <span class="mini mut">{E(r["what_would_reopen"])}</span>' if r["what_would_reopen"] else "") + '</td>'
                       f'<td data-label="{E(U["rk_unc_c_u"])}">{E(r["related_unit"] or "—")}</td></tr>' for r in R.get("uncarded") or [])
    unc = (f'<h4>{E(U["rk_unc_h"])} ({numit("rk.unc.n", len(R.get("uncarded") or []))})</h4><p class="mini mut">{E(U["rk_unc_note"])}</p><div class="scrollx"><table class="tbl stk"><thead><tr><th>{E(U["rk_unc_c_i"])}</th><th>{E(U["rk_unc_c_c"])}</th><th>{E(U["rk_unc_c_d"])}</th><th>{E(U["rk_unc_c_r"])}</th><th>{E(U["rk_unc_c_u"])}</th></tr></thead><tbody>{unc_rows}</tbody></table></div>') if R.get("uncarded") else ""
    it9 = R.get("it9") or {}
    it9_html = ""
    if it9.get("summary"):
        sm = it9["summary"]
        st_rows = "".join(f'<tr><th scope="row">{E(U["rk_it9_s_" + k])}</th><td>{numit("rk.it9.state." + k, v)}</td></tr>' for k, v in sm["by_state"].items())
        org_rows = "".join(f'<li>{E(U["rk_or_" + k])}: {numit("rk.it9.origin." + k, v)}</li>' for k, v in sm["all_units_by_origin"].items())
        rec_rows = "".join(f'<tr><th scope="row" data-label="{E(U["rk_it9_c_id"])}">{E(r["cand_id"])}</th><td data-label="{E(U["rk_it9_c_c"])}">{E(r["compound"])}</td><td data-label="{E(U["rk_it9_state"])}">{E(U["rk_it9_s_" + r["state"]])}</td>'
                           f'<td data-label="{E(U["rk_it9_cls"])}">{E(U["rk_cl_" + r["class"]])}</td><td data-label="{E(U["rk_it9_c_u"])}">{E(r["unit_id"])}</td></tr>' for r in it9["records"])
        it9_html = (f'<h4>{E(U["rk_it9_h"])}</h4><p class="mini">{E(U["rk_it9_lead"])}</p><p class="mini">{E(U["rk_it9_n"].format(n=sm["records_qualified"], d=sm["distinct_compounds"]))}</p>'
                    f'<table class="tbl rk-plain"><thead><tr><th>{E(U["rk_it9_state"])}</th><th>{E(U["rk_it9_count"])}</th></tr></thead><tbody>{st_rows}</tbody></table>'
                    f'<p class="mini"><b>{E(U["rk_it9_org"])}:</b></p><ul class="mini">{org_rows}</ul>'
                    f'<details class="inl"><summary>{E(U["rk_it9_rec_h"])}</summary>' + ("" if full else f'<p class="mini mut">{E(U["rk_it9_rec_withheld"])}</p>')
                    + f'<div class="scrollx"><table class="tbl stk"><thead><tr><th>{E(U["rk_it9_c_id"])}</th><th>{E(U["rk_it9_c_c"])}</th><th>{E(U["rk_it9_state"])}</th><th>{E(U["rk_it9_cls"])}</th><th>{E(U["rk_it9_c_u"])}</th></tr></thead><tbody>{rec_rows}</tbody></table></div></details>')
    it10 = R.get("it10") or {}
    it10_html = ""
    if it10.get("records"):
        r10 = "".join(f'<tr><th scope="row" data-label="{E(U["rk_it9_c_id"])}">{E(r["cand_id"])}</th><td data-label="{E(U["rk_it9_c_c"])}">{E(r["compound"])}</td><td data-label="{E(U["rk_it9_state"])}">{E(U["rk_it9_s_" + r["state"]])}</td>'
                      f'<td data-label="{E(U["rk_it9_cls"])}">{E(U["rk_cl_" + r["class"]])}</td><td data-label="{E(U["rk_it9_c_u"])}">{E(r["unit_id"])}</td></tr>' for r in it10["records"])
        it10_html = (f'<h4>{E(U["rk_it10_h"])}</h4><p class="mini">{E(U["rk_it10_lead"])}</p><p class="mini">{E(U["rk_it10_n"].format(n=len(it10["records"]), d=len({r["unit_id"] for r in it10["records"]})))}</p>'
                     + ("" if full else f'<p class="mini mut">{E(U["rk_it9_rec_withheld"])}</p>')
                     + f'<div class="scrollx"><table class="tbl stk"><thead><tr><th>{E(U["rk_it9_c_id"])}</th><th>{E(U["rk_it9_c_c"])}</th><th>{E(U["rk_it9_state"])}</th><th>{E(U["rk_it9_cls"])}</th><th>{E(U["rk_it9_c_u"])}</th></tr></thead><tbody>{r10}</tbody></table></div>')
    inv = (f'<h3>{E(U["rk_inv_h"])}</h3><p class="mini">{E(U["rk_inv_lead"])}</p>'
           f'<table class="tbl rk-plain"><thead><tr><th>{E(U["rk_t_class"])}</th><th>{E(U["rk_inv_units"])}</th><th></th></tr></thead><tbody>{cl_rows}</tbody></table>'
           f'<p class="mini">{E(U["rk_inv_units_n"].format(u=len(units), r=M["units_ranked"], x=M["by_class"]["EXCL"], c=len(P["cur"]["cands"])))}</p>'
           f'<p class="mini"><b>{numit("rk.inv.records", I["records"])}</b> record · <b>{numit("rk.inv.families", I["families"])}</b> {E(U["sel_u_f"])}. {E(U["rk_inv_fam_note"])}</p>'
           f'<h4>{E(U["rk_inv_q"])}</h4><table class="tbl rk-plain"><tbody>{q_rows}</tbody></table>'
           f'<p class="mini">{E(U["rk_inv_names"].format(n=I["distinct_display_names_in_q1"]))}. {E(U["rk_inv_opp"])}: {numit("rk.inv.opp", I["q1_with_opposed_action_elsewhere"])}.</p>'
           f'<p class="mini"><b>{E(U["rk_inv_access"])}:</b> {acc_rows}.</p>'
           f'<p class="mini">{E(U["rk_inv_queue"].format(n=R["queue"]["compounds"]))}</p>'
           f'<p class="mini"><b>{E(U["rk_inv_depth_h"])}:</b> {E(U["rk_inv_depth"])}</p>' + unc + it9_html + it10_html)
    # evolution
    hist = R["history"]
    hrows = "".join(f'<li><code>{E(h["snapshot"])}</code> · {h["n"]} · ' + ", ".join(f'{E(U.get("rk_r_" + k, k))} {v}' for k, v in h["reasons"].items()) + '</li>' for h in hist) or f'<li class="mut">{E(U["rk_ev_none"])}</li>'
    trig = "".join(f'<tr><th scope="row" data-label="{E(U["rk_trg_c_t"])}"><code>{E(t["trigger"])}</code> {E(t["what"])}</th><td data-label="{E(U["rk_trg_c_d"])}">{E(t["detected_by"])}</td><td data-label="{E(U["rk_trg_c_r"])}">{E(t["re_evaluates"])}</td></tr>' for t in R["triggers"])
    evo = (f'<h3>{E(U["rk_ev_h"])}</h3><p class="mini">{E(U["rk_ev_lead"])}</p>'
           f'<p class="mini"><b>{E(U["rk_ev_asof"])}:</b> {E(M["as_of"])} · <b>{E(U["rk_ev_rules"])}:</b> {E(M["rules_version"])} · <b>{E(U["rk_ev_digest"])}:</b> <code>{E(M["order_digest"])}</code></p>'
           f'<p class="mini"><b>{E(U["rk_ev_snaps"])}:</b></p><ul class="mini">{hrows}</ul>'
           f'<p class="mini"><b>{E(U["rk_ev_reasons"])}:</b> ' + ", ".join(E(U["rk_r_" + k]) for k in M["reason_classes"]) + f'. <b>{E(U["rk_ev_non"])}:</b> ' + ", ".join(E(U["rk_r_" + k]) for k in M["non_assessment_changes"]) + '.</p>'
           f'<h4>{E(U["rk_trg_h"])}</h4><p class="mini">{E(U["rk_trg_note"])}</p><div class="scrollx"><table class="tbl stk"><thead><tr><th>{E(U["rk_trg_c_t"])}</th><th>{E(U["rk_trg_c_d"])}</th><th>{E(U["rk_trg_c_r"])}</th></tr></thead><tbody>{trig}</tbody></table></div>')
    return (f'<section id="ranking" aria-labelledby="h-rk8"><h2 id="h-rk8">{E(U["rk_h"])}</h2><p class="lead">{E(U["rk_lead"])}</p>'
            f'<div class="note"><b>{E(U["rk_not_h"])}.</b><ul class="mini"><li>{E(U["rk_not_1"])}</li><li>{E(U["rk_not_2"])}</li><li>{E(U["rk_not_3"])}</li><li>{E(U["rk_not_4"])}</li></ul></div>'
            f'<details class="inl howto" open><summary>{E(U["rk_how_h"])}</summary><ol class="mini"><li>{E(U["rk_how_1"])}</li><li>{E(U["rk_how_2"])}</li><li>{E(U["rk_how_3"])}</li><li>{E(U["rk_how_4"])}</li></ol><h4>{E(U["rk_three_h"])}</h4><ol class="mini"><li>{E(U["rk_three_1"])}</li><li>{E(U["rk_three_2"])}</li><li>{E(U["rk_three_3"])}</li></ol>'
            f'<h4>{E(U["rk_groups_h"])}</h4><ul class="poslist rk-groups">{groups_legend}</ul><p class="mini">{E(U["rk_sel_note"])}</p><p class="mini mut">{E(U["rk_p3"])}</p></details>'
            + render_matching_direction(R.get("matching_direction", {}), full, P["cur"]["needs"]) + render_matching_pilot(R.get("matching_pilot", [])) + render_deepened_cases(R.get("deepened_cases", []), R.get("deepened_cases_n", 0)) + controls + "".join(blocks) + f'<h3>{E(U["rk_t_h"])} (<span id="rk-n">{len(units)}</span>)</h3><p class="mini mut">{E(U["rk_t_note"])}</p>' + table + inv + evo
            + f'<p class="noprint"><a class="btnlink" href="#section=ranking">{E(U["sec_print"])}</a></p></section>')


def render_ranking_onepage(P: dict) -> str:
    R = P["cur"].get("ranking")
    if not R:
        return ""
    U = UI_IT
    by = rk_units_by_id(R)
    parts = []
    s = R["selections"]["general"]
    origins = {by[x]["origin"] for v_ in R["selections"].values() for x in v_["top"]}
    same_origin = len(origins) > 1
    if not same_origin:
        parts.append(f'<p class="mini"><b>{E(U["rk_or_h"])}:</b> {E(U["rk_or_" + next(iter(origins))])}</p>' if origins else "")
    rows = ""
    for uid in s["top"]:
        u = by[uid]
        obj = s["objective"][uid]
        va = u["views"][obj]
        ls = va.get("lead_summary") or {}
        sg = ", ".join(f"{n} {k}" for k, n in (ls.get("wwox_signs") or {}).items()) or "no signed WWOX-system assertion"
        why = f'{va["lead"]} on {NEED_IT.get(va["lead_need"], va["lead_need"])}; {sg}'
        rows += (f'<tr><th scope="row" data-label="{E(U["rk_one_c_i"])}">{E(u["label"])}<div>{rk_badges(u, same_origin)}</div><div class="mini mut">{E(OBJ_IT[obj])} · Track {E(",".join(u["tracks"]) or "?")}</div></th><td data-label="{E(U["rk_one_c_g"])}">{rk_g(va["group"])}<div class="mini">{E(U["rk_nx_" + va["next_priority"]["level"]].split(" ")[0])}</div></td>'
                 f'<td data-label="{E(U["rk_one_c_why"])}">{E(clip(why, 90))}</td><td data-label="{E(U["rk_one_c_lim"])}">{E(clip(va["main_limit"], 55))}</td><td data-label="{E(U["rk_one_c_chg"])}">{E(clip(va["triggers"]["rise"], 55))}</td></tr>')
    parts.append(f'<h3>{E(U["rk_v_general"])}</h3><table class="tbl stk rk-one"><colgroup><col style="width:24%"><col style="width:7%"><col style="width:27%"><col style="width:21%"><col style="width:21%"></colgroup><thead><tr><th>{E(U["rk_one_c_i"])}</th><th>{E(U["rk_one_c_g"])}</th><th>{E(U["rk_one_c_why"])}</th><th>{E(U["rk_one_c_lim"])}</th><th>{E(U["rk_one_c_chg"])}</th></tr></thead><tbody>{rows}</tbody></table>')
    for uid in s["top"]:
        cs_ = by[uid]["views"][s["objective"][uid]].get("counter_statements") or []
        if cs_:
            parts.append(f'<p class="mini"><b>{E(by[uid]["label"])} · {E(U["rk_i_cstat"])}:</b> ' + " ".join(E(clip(t, 60)) for t in cs_) + '</p>')
    for v in ("broad", "partial"):
        sv = R["selections"][v]
        parts.append(f'<p class="mini"><b>{E(U["rk_v_" + v])}:</b> ' + "; ".join(f'{E(by[x]["label"])} {rk_g(sv["groups"][x])}' for x in sv["top"]) + '</p>')
    return (f'<section id="rankingprint" aria-labelledby="h-rk1"><h2 id="h-rk1">{E(U["rk_one_h"])}</h2><p class="mini">{E(U["rk_lead"])}</p><p class="mini mut">{E(U["rk_one_note"])} {E(U["rk_ev_asof"])}: {E(R["meta"]["as_of"])}; {E(U["rk_ev_rules"])} {E(R["meta"]["rules_version"])}.</p>'
            + "".join(parts) + f'<p class="mini">{E(U["rk_sel_note"])}</p><p class="noprint"><a class="btnlink" href="#section=rankingprint">{E(U["sec_print"])}</a></p></section>')


def ui_payload() -> dict:
    """Italian orientation strings for the page script (D.ui): one dict, no logic."""
    plain = lambda tbl: {k: tbl[k] for k in tbl.keys()}          # read through the table so the page language applies (dict(tbl) would copy the Italian storage)
    ui = plain(UI_IT)
    ui.update({"pos": plain(POS_IT), "scopeL": plain(SCOPE_IT), "goalL": plain(GOALS_IT), "thread": {k: {"name": THREAD_IT[k][0], "text": THREAD_IT[k][1]} for k in THREAD_IT.keys()}, "need": plain(NEED_IT),
               "statusL": plain(STATUS_IT), "countryL": plain(COUNTRY_IT), "crit": plain(CRIT_IT)})
    return ui


TOKEN_RE = re.compile(r"\{\{(\w+)\}\}")


def fill_tokens(text: str) -> str:
    """Replace {{key}} tokens of an asset with the escaped Italian string; an unknown key is a build error, never a silent blank."""
    def one(m):
        if m.group(1) not in UI_IT:
            raise SystemExit(f"asset token {{{{{m.group(1)}}}}} has no Italian string in UI_IT")
        return E(UI_IT[m.group(1)])
    return TOKEN_RE.sub(one, text)


WORK_ORDER_TEXT_FIELDS = ("summary_it", "feasibility_it")  # Stable fields used by the dashboard script.


def localise_embedded_text(obj):
    if isinstance(obj, dict):
        result = {}
        catalogue = TRANS.get(CUR["lang"], {}).get("content", {})
        for key, value in obj.items():
            if key in WORK_ORDER_TEXT_FIELDS and isinstance(value, str):
                result[key] = catalogue.get(text_hash(value), value)
            elif key in ("predictive", "contexts"):
                result[key] = _map_strings(
                    value, lambda text: catalogue.get(text_hash(text), text)
                )
            else:
                result[key] = localise_embedded_text(value)
        return result
    if isinstance(obj, list):
        return [localise_embedded_text(x) for x in obj]
    return obj


def render(P: dict, dr: Path = DEFAULT_DR, *, compound_analyses: bool = False) -> str:
    st = render_static(P)
    P = dict(P, ui=ui_payload())
    if P["source"] == "shareable":
        _allow = load_allowlist(dr)
        P["ui"] = _map_strings(P["ui"], lambda x: scrub_file_tokens(x, _allow))
    data = json.dumps(P if CUR["lang"] == "it" else localise_embedded_text(P), ensure_ascii=False, sort_keys=True, separators=(",", ":")).replace("</", "<\\/").replace("<!--", "<\\!--")
    public = P["source"] == "shareable"
    analyses = ""
    if public:
        from repurposing_research_reports import entries
        report_index = {}
        report_slugs = set()
        for slug, report in entries(dr):
            report_index.setdefault(report["investigation"], []).append((slug, report["title"]))
            report_slugs.add(slug)
        P["pdf_reports"] = report_index
        if compound_analyses:
            from repurposing_compound_analyses import load_cards, public_slug, render as render_compound_analyses
            public_compounds = (P["cur"].get("ranking") or {}).get("compound_view") or []
            cards = load_cards(dr, public_compounds)
            by_investigation = {}
            for slug, card in cards.items():
                if iid := card.get("investigation"):
                    by_investigation.setdefault(iid, {})[slug] = card["name"]
            for item in public_compounds:
                if iid := item.get("inv_id"):
                    for entry in item.get("names_public") or ():
                        slug = public_slug(entry["label"])
                        if slug in cards:
                            by_investigation.setdefault(iid, {})[slug] = cards[slug]["name"]
            P["compound_analysis_links"] = {iid: tuple(links.items()) for iid, links in by_investigation.items()}
            analyses = render_compound_analyses(dr, report_slugs, cards)
    U = UI_IT
    page = TEMPLATE
    cur_html = fill_tokens(read_asset(dr, "curated.html"))
    cur_html = cur_html.replace("__OVERVIEW__", render_overview(P)).replace("__GRAPH__", render_evidence_graph(P)).replace("__WORKORDER__", render_work_order(P)).replace("__SELECTION__", render_selection(P)).replace("__HYPOTHESES__", render_hypotheses(P)).replace("__PREDICTIVE__", render_predictive(P)).replace("__CHARTS__", render_charts(P)).replace("__RANKING__", render_ranking(P)).replace("__EXPLORE__", render_explore(P)).replace("__FUNNEL20__", render_funnel18(P)).replace("__RANKPRINT__", render_ranking_onepage(P))
    analysis_css = read_asset(dr, "compound_analyses.css") if analyses else ""
    analysis_js = read_asset(dr, "compound_analyses.js") if analyses else ""
    page = page.replace("__CSS__", CSS + read_asset(dr, "curated.css") + read_asset(dr, "editorial.css") + analysis_css).replace("__JS__", JS).replace("__CJS__", read_asset(dr, "curated.js") + analysis_js)
    page = page.replace("__CURATED__", (render_gene_therapy() if public else "") + cur_html).replace("__FOOTER__", render_footer(P))
    if analyses:
        page = page.replace('<a href="#navigate">__NP_CMP__</a>', '<a href="#compound-analyses">Compound Analyses</a><a href="atlante/">LEGEND Atlas</a><a href="#navigate">__NP_CMP__</a>', 1)
        page = page.replace('<section id="ranking"', analyses + '<section id="ranking"', 1)
    for k, key in (("TITLE", "page_title"), ("SKIP", "skip"), ("H1", "h1"), ("SUB", "sub"), ("BRAND", "brand"), ("BRAND_CTX", "brand_ctx"), ("BRAND_STATE", "brand_state"), ("BRAND_STATE_T", "brand_state_title"), ("NP_PRI", "np_pri"), ("NP_BIO", "np_bio"), ("NP_CMP", "np_cmp"), ("NP_EVI", "np_evi"), ("NP_ALL", "np_all"), ("NAVLABEL", "nav_label"), ("N_OV", "nav_overview"), ("N_QK", "nav_start"), ("N_XP", "nav_explore"), ("N_FU", "nav_funnel"), ("N_RK", "nav_ranking"), ("N_TH", "nav_threads"), ("N_EG", "nav_chains"), ("N_CH", "nav_charts"), ("N_SE", "nav_selection"), ("N_HY", "nav_hyp"), ("N_PR2", "nav_pred"), ("N_NAV", "nav_navigate"),
                   ("N_CA", "nav_cards"), ("N_PR", "nav_priority"), ("N_CP", "nav_compare"), ("N_TD", "nav_tech"), ("TD_SUM", "td_sum"), ("TD_NOTE", "td_note"), ("SEC_FUNNEL", "sec_funnel"), ("SEC_ACCESS", "sec_access"), ("SEC_FILTERS", "sec_filters"), ("SEC_FILTERS_NOTE", "sec_filters_note"), ("SEC_NEEDS", "sec_needs"), ("SEC_MATRIX", "sec_matrix"), ("SEC_PRIO", "sec_prio"), ("SEC_LEADS", "sec_leads"), ("SEC_LIMITS", "sec_limits"), ("SEC_TECH", "sec_tech"), ("SEC_FOOTER", "sec_footer")):
        page = page.replace(f"__{k}__", E(U[key]))
    page = page.replace("__LEAD__", "An AI-curated research dashboard for WWOX-related disorders. Explore the evidence for possible bridge interventions and the questions that could test them." if public and CUR["lang"] == "en" else E(U["ov_lead"]))
    page = page.replace("__ENTRY__", "") if public else page.replace(
        "__ENTRY__", " ".join(f'<a href="#{a}">{E(U[k])}</a>' for a, k in
                             (("investigations", "np_pri"), ("chains", "nav_chains"), ("compound-view", "np_cmp"))))
    if public:
        page = page.replace('<p class="hero-go"></p>', render_pathway_nav(P["cur"]["threads"]))
    note = ("<b>AI-curated research. Not medical advice.</b> Research priorities describe what to study. "
            "For individual care, discuss the evidence with a qualified clinical team.")
    page = page.replace("__GENNOTE__", note if public and CUR["lang"] == "en" else f'<b>{E(U["warn_h"])}.</b> {E(U["warn_1"])} {E(U["warn_2"])}')
    page = page.replace("__BANNER__", render_banner(P))
    page = page.replace("__ROBOTS__", SHAREABLE_ROBOTS_META if P["source"] == "shareable" else "")
    page = page.replace("__LANG__", CUR["lang"])
    page = page.replace(" __EDITION__", ' data-edition="public"' if public else "")
    page = page.replace("__TDLANG__", f'<p class="mini mut technote"><span class="orig" lang="en">{E(UI_IT["td_en_only"])}</span></p>' if CUR["lang"] != "en" else "")
    page = page.replace("__LANGNOTE__", "")     # IT30: the translation note now follows the lead (render_overview), so it no longer pushes the F/C/P legend down on a phone
    st = dict(st)
    st.pop("BANNER", None)
    for k, v in st.items():
        page = page.replace(f"__{k}__", v)
    page = page.replace("__PAIRUNIT__", E(str(P["pair_unit"])))
    if P["source"] == "shareable":   # static text written in this builder may name repository files: describe them (the data object is scrubbed in build_payload)
        allow = load_allowlist(dr)
        parts = re.split(r"(<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>)", page, flags=re.S)
        page = "".join(scrub_file_tokens(x, allow) if x.startswith("<script") else (x if x.startswith("<style") else re.sub(r">([^<]+)<", lambda m: ">" + scrub_file_tokens(m.group(1), allow) + "<", x)) for x in parts)
    page = localize_authored_nodes(page)
    page = localize_english_scope(page)
    page = mark_english_sections(page)
    page = page.replace("__DATA__", data)  # last: the data may contain placeholder-like text
    return page


def build(dr: Path = DEFAULT_DR, source: str = "full", lang: str | None = None, *, compound_analyses: bool = False) -> str:
    lang = lang or "en"
    if lang not in LANGS:
        raise SystemExit(f"unknown language {lang!r}: one of {', '.join(LANGS)}")
    load_translations(dr)
    CUR["lang"] = lang
    try:
        out = render(build_payload(dr, source), dr, compound_analyses=compound_analyses)
    finally:
        CUR["lang"] = "it"
    n = len(out.encode("utf-8"))
    if n > MAX_BYTES:
        raise SystemExit(f"view is {n} bytes, above the {MAX_BYTES} budget: trim the projection")
    return out


# ------------------------------------------------------------------ real viewport emulation (Chromium DevTools Protocol, stdlib only)
VIEWPORTS = [(360, 780, True), (390, 844, True), (768, 1024, False), (1280, 900, False)]   # (width, height, mobile emulation)
# Installed launchers first: the Snap-internal executable bypasses the launcher's runtime and can abort on missing GLIBC (VPS, 2026-11-12).
CHROMIUM_CANDIDATES = ["/usr/bin/chromium-browser", "chromium", "chromium-browser", "google-chrome", "/snap/chromium/current/usr/lib/chromium-browser/chrome"]


def _browser_starts(binary: str) -> bool:
    import subprocess
    try:
        return subprocess.run([binary, "--version"], capture_output=True, timeout=30).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def find_chromium() -> str | None:
    import glob
    import os
    import shutil
    # Hosted Ubuntu supplies packaged Chrome with its AppArmor profile via CHROME_BIN.
    # A separately downloaded Chromium snapshot can exist but abort with "No usable sandbox".
    configured = os.environ.get("CHROME_BIN")
    if configured and shutil.which(configured):
        return configured
    # A candidate that exists but cannot start (a Snap revision needing a newer GLIBC) is skipped; older installed revisions come last.
    older = sorted(glob.glob("/snap/chromium/[0-9]*/usr/lib/chromium-browser/chrome"), key=lambda p: int(p.split("/")[3]), reverse=True)
    found = [b for b in [*CHROMIUM_CANDIDATES, *older] if shutil.which(b) or Path(b).exists()]
    chosen = next((b for b in found if _browser_starts(b)), found[0] if found else None)
    if chosen:
        prepare_browser_tmp(chosen)    # every browser path (suite, viewports, audit, preflight) passes here before it creates its temporary directory
    return chosen


class BrowserCannotReadLocalPages(RuntimeError):
    """The chosen browser starts but does not read a page written to the temporary directory the caller will use. Raised at once, never turned into a skip: a skipped browser class measured nothing."""


_BROWSER_READS: dict = {}   # (binary, temporary directory) -> True: one probe per process and pair


def prepare_browser_tmp(binary: str) -> str:
    """A snap-confined browser has its own private /tmp and cannot read a file:// page the caller writes under it (found twice: 2026-11-20 on a keyboard test, and 2026-11-21 when IT's battery of ADV-131 lost hours to
    browser classes that skipped or hung, although `snap_tmp_hint` and the scripts README already named the cure: TMPDIR on a non-hidden directory under the home). This applies the cure where every browser path
    passes (`find_chromium`): for a snap browser and a temporary directory under /tmp it points `tempfile` and `TMPDIR` at `$LEGEND_BROWSER_TMP` or `~/legend_browser_tmp` (created when missing; a dot-directory is
    refused, the snap cannot see it either), then PROVES the browser reads a page there with one `--dump-dom` of a tiny file carrying a unique title. When it cannot, it raises `BrowserCannotReadLocalPages` within
    seconds with the binary, the directory, the exit code and the browser's own stderr. A browser that is not snap-confined is left exactly as it was (no probe, no change). Returns the temporary directory in force."""
    import os
    import shutil
    import subprocess
    import tempfile
    import uuid
    try:
        version = subprocess.run([binary, "--version"], capture_output=True, text=True, timeout=30).stdout
    except (OSError, subprocess.SubprocessError):
        return tempfile.gettempdir()           # a browser that cannot report its version is reported by the caller's own start, not here
    if "snap" not in version.lower() and not binary.startswith("/snap/"):
        return tempfile.gettempdir()
    here = tempfile.gettempdir()
    if here == "/tmp" or here.startswith("/tmp/"):
        target = Path(os.environ.get("LEGEND_BROWSER_TMP") or (Path.home() / "legend_browser_tmp")).expanduser().resolve()
        home = Path.home().resolve()
        rel = target.relative_to(home).parts if target.is_relative_to(home) else ()
        if not target.is_relative_to(home) or any(part.startswith(".") for part in rel):
            raise BrowserCannotReadLocalPages(f"{binary} is snap-confined and the temporary directory {here} is under /tmp, but the directory chosen for it ({target}) is not a non-hidden directory under the home ({home}); "
                                              "set LEGEND_BROWSER_TMP to one (a dot-directory such as ~/.cache is invisible to the snap too)")
        target.mkdir(parents=True, exist_ok=True)
        os.environ["TMPDIR"] = str(target)
        tempfile.tempdir = str(target)
        here = str(target)
    if _BROWSER_READS.get((binary, here)):
        return here
    token = "legend-probe-" + uuid.uuid4().hex
    work = tempfile.mkdtemp(prefix="browser_probe_", dir=here)
    try:
        page = Path(work) / "probe.html"
        page.write_text(f"<!doctype html><html><head><meta charset=\"utf-8\"><title>{token}</title></head><body data-ready=\"1\">{token}</body></html>", encoding="utf-8")
        try:
            done = subprocess.run([binary, "--headless=new", "--disable-gpu", f"--user-data-dir={work}/p", "--virtual-time-budget=2000", "--dump-dom", f"file://{page}"], capture_output=True, text=True, timeout=45)
            out, err, code = done.stdout, done.stderr, done.returncode
        except subprocess.TimeoutExpired:
            out, err, code = "", "no answer within 45 s", "timeout"
        if token not in out:
            raise BrowserCannotReadLocalPages(f"{binary} (exit {code}) did not read a local page written under {here}: its own report was {(err or '(empty)').strip()[-300:]!r}. "
                                              + (snap_tmp_hint(version, here) or "Set LEGEND_BROWSER_TMP (or TMPDIR) to a non-hidden directory under the home and check the browser can open files there."))
    finally:
        shutil.rmtree(work, ignore_errors=True)
    _BROWSER_READS[(binary, here)] = True
    return here


def snap_tmp_hint(version_text: str, tmpdir: str) -> str | None:
    """A snap-packaged browser runs in a confinement with its own private /tmp, so a file:// page the suite writes under /tmp is not found by it ("Page load failed: ERR_FILE_NOT_FOUND" and a page that
    never becomes ready), although the browser itself starts. Measured 2026-11-20 on this host: with TMPDIR on a non-hidden directory under the home the keyboard test passed in 8 s and every browser class of
    test_repurposing_view passed. Returns the one-line instruction, or None when it does not apply (a non-snap browser, or a temporary directory outside /tmp)."""
    if "snap" not in (version_text or "").lower():
        return None
    if tmpdir != "/tmp" and not tmpdir.startswith("/tmp/"):
        return None
    return ("snap-confined browser and a temporary directory under /tmp: file:// pages written there are invisible to it. Run the suite with TMPDIR set to a non-hidden "
            "directory under the home (not a dot-directory such as ~/.cache: it is invisible to the snap too), for example `TMPDIR=$HOME/legend_browser_tmp python3 -B framework/scripts/test_repurposing_view.py <Class>`")


def browser_preflight(out=print) -> int:
    """One short, honest probe before a long browser-dependent run: five different facts, each stated apart, stopping at the first that fails.
    A pass here proves the browser only; no view has been measured. Run it in the shell that will run the suite (a launcher that works in one shell can fail in the desktop service's)."""
    import os
    import subprocess
    import tempfile
    import time
    import shutil
    out(f"1. CHROME_BIN: {os.environ.get('CHROME_BIN') or 'unset'}")
    try:
        binary = find_chromium()
    except BrowserCannotReadLocalPages as exc:
        out(f"2. executable present, but it cannot read a local page: {exc}")
        return 1
    if not binary:
        out("2. executable present: NO. No candidate exists; browser-dependent tests SKIP and measure nothing (a skip is not a verification)")
        return 1
    out(f"2. executable present: {binary}; temporary directory in force: {tempfile.gettempdir()}{' (set for the snap-confined browser; a local page was read there)' if os.environ.get('TMPDIR') == tempfile.gettempdir() and (binary, tempfile.gettempdir()) in _BROWSER_READS else ''}")
    for cand in [*CHROMIUM_CANDIDATES, *sorted(__import__("glob").glob("/snap/chromium/[0-9]*/usr/lib/chromium-browser/chrome"), reverse=True)]:
        if cand != binary and (shutil.which(cand) or Path(cand).exists()):
            try:
                done = subprocess.run([cand, "--version"], capture_output=True, text=True, timeout=30)
                note = "starts" if done.returncode == 0 else f"--version rc={done.returncode}: {(done.stderr or done.stdout).strip().splitlines()[-1][:110] if (done.stderr or done.stdout).strip() else ''}"
            except (OSError, subprocess.SubprocessError) as exc:
                note = f"--version error: {type(exc).__name__}"
            out(f"   other candidate {cand}: {note}")
    try:
        done = subprocess.run([binary, "--version"], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError) as exc:
        out(f"3. --version: FAILED ({type(exc).__name__}: {exc})")
        return 1
    if done.returncode != 0:
        out(f"3. --version: FAILED rc={done.returncode}: {(done.stderr or done.stdout).strip()[-200:]}")
        return 1
    out(f"3. --version: {done.stdout.strip()}")
    started = time.monotonic()
    with tempfile.TemporaryDirectory() as td:
        try:
            Cdp(binary, td, startup_timeout=30).close()
        except Exception as exc:  # the message already carries the binary, the exit code and the browser's own stderr
            out(f"4. headless start and DevTools endpoint: FAILED. {str(exc)[:400]}")
            return 1
    out(f"4. headless start and DevTools endpoint: OK ({time.monotonic() - started:.1f}s)")
    hint = snap_tmp_hint(done.stdout, tempfile.gettempdir())
    if hint:
        out("   WARNING: " + hint)
    out("5. dashboard tests: not run here. This proves the browser, not any view; the suite's own result is the evidence for a view.")
    return 0


_BROWSER_WATCH = """
import os, shutil, signal, sys, time
pgid, profile = int(sys.argv[1]), sys.argv[2]
if os.read(0, 1):          # a byte: the owner closed the browser itself
    sys.exit(0)
try:                       # end of file: the owner is gone, whatever ended it
    os.killpg(pgid, signal.SIGKILL)
except OSError:
    pass
for _ in range(100):       # a helper may still be writing for a moment
    try:
        shutil.rmtree(profile)
        break
    except FileNotFoundError:
        break
    except OSError:
        time.sleep(0.1)
"""


def _watch_browser(pgid: int, profile: str):
    """Start the process that stops a browser whose owner died (HE 2026-11-25). The browser runs in its own session so that close() can signal its whole group; the price was that nothing
    stopped it when this Python process was killed or timed out (24 orphan trees, about 290 processes on one host). Only this process holds the write end of the watcher's pipe, so end of
    file means it is gone: SIGKILL included, which runs no `finally`. The watcher has its own session, so a signal sent to the owner's group does not reach it."""
    import subprocess
    return subprocess.Popen([sys.executable, "-I", "-S", "-c", _BROWSER_WATCH, str(pgid), profile],
                            stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)


class Cdp:
    """A minimal websocket client (RFC 6455, text frames) for one Chromium page target. Launches the browser WITHOUT any sandbox-bypass flag.
    The window size is irrelevant: Emulation.setDeviceMetricsOverride sets the real layout viewport, which is then MEASURED, not assumed."""

    def __init__(self, binary: str, tmpdir: str, *, startup_timeout: float = 60.0):
        import os
        import socket
        import subprocess
        import time
        import urllib.request
        if startup_timeout <= 0:
            raise ValueError("startup_timeout must be positive")
        with socket.socket() as so:
            so.bind(("127.0.0.1", 0))
            self.port = so.getsockname()[1]
        self.profile = os.path.join(tmpdir, "profile")     # owned by this object: close() removes it before the caller removes tmpdir
        stderr_path = os.path.join(tmpdir, "chromium-stderr.log")
        deadline = time.monotonic() + startup_timeout
        with open(stderr_path, "wb") as stderr:
            self.proc = subprocess.Popen([binary, "--headless=new", "--disable-gpu", f"--remote-debugging-port={self.port}", f"--user-data-dir={self.profile}", "about:blank"],
                                         stdout=subprocess.DEVNULL, stderr=stderr, start_new_session=True)
        try:
            self.watch = _watch_browser(self.proc.pid, self.profile)
        except Exception:
            self.close()
            raise
        url = None
        last_error = "no page target returned"
        while time.monotonic() < deadline:
            if self.proc.poll() is not None:
                break
            try:
                remaining = deadline - time.monotonic()
                with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/json/list", timeout=min(2, remaining)) as response:
                    tabs = json.loads(response.read())
                url = next((t["webSocketDebuggerUrl"] for t in tabs if t.get("type") == "page"), None)
                if url:
                    break
            except Exception as exc:
                last_error = f"{type(exc).__name__}: {exc}"
            time.sleep(max(0, min(0.2, deadline - time.monotonic())))
        if not url:
            code = self.proc.poll()
            with open(stderr_path, "rb") as stderr:
                stderr.seek(0, os.SEEK_END)
                stderr.seek(max(0, stderr.tell() - 8192))
                detail = stderr.read().decode("utf-8", errors="replace").strip()
            message = (f"Chromium DevTools endpoint did not come up: binary={binary!r}, "
                       f"exit={code!r}, startup_timeout={startup_timeout:g}s; "
                       f"last endpoint error={last_error}; stderr={detail or '(empty)'}")
            try:
                self.close()
            except Exception as exc:
                message += f"; cleanup failed: {exc}"
            raise RuntimeError(message)
        try:
            self.sock = socket.create_connection(("127.0.0.1", self.port), timeout=60)
            self._handshake(url.split(f":{self.port}", 1)[1])
        except Exception:
            self.close()
            raise
        self.n = 0
        self.events: list = []

    def _handshake(self, path: str):
        import base64
        import os
        key = base64.b64encode(os.urandom(16)).decode()
        self.sock.sendall((f"GET {path} HTTP/1.1\r\nHost: 127.0.0.1:{self.port}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n").encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            buf += self.sock.recv(4096)
        if b" 101 " not in buf.split(b"\r\n", 1)[0]:
            raise RuntimeError("websocket upgrade refused: " + buf[:80].decode("latin1"))
        self.buf = buf.split(b"\r\n\r\n", 1)[1]

    def _read(self, n: int) -> bytes:
        while len(self.buf) < n:
            chunk = self.sock.recv(1 << 16)
            if not chunk:
                raise RuntimeError("websocket closed")
            self.buf += chunk
        out, self.buf = self.buf[:n], self.buf[n:]
        return out

    def _send(self, text: str):
        import os
        import struct
        data = text.encode()
        head = bytearray([0x81])
        if len(data) < 126:
            head.append(0x80 | len(data))
        elif len(data) < 65536:
            head += bytes([0x80 | 126]) + struct.pack(">H", len(data))
        else:
            head += bytes([0x80 | 127]) + struct.pack(">Q", len(data))
        mask = os.urandom(4)
        self.sock.sendall(bytes(head) + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))

    def _recv(self) -> dict:
        import struct
        msg = b""
        while True:
            b1, b2 = self._read(2)
            op, ln = b1 & 0x0F, b2 & 0x7F
            if ln == 126:
                ln = struct.unpack(">H", self._read(2))[0]
            elif ln == 127:
                ln = struct.unpack(">Q", self._read(8))[0]
            payload = self._read(ln)
            if op == 8:
                raise RuntimeError("websocket closed by the browser")
            if op in (1, 0):
                msg += payload
                if b1 & 0x80:
                    return json.loads(msg.decode())

    def call(self, method: str, **params):
        self.n += 1
        mid = self.n
        self._send(json.dumps({"id": mid, "method": method, "params": params}))
        while True:
            m = self._recv()
            if m.get("id") == mid:
                if "error" in m:
                    raise RuntimeError(f"{method}: {m['error']}")
                return m.get("result") or {}
            if "method" in m:
                self.events.append(m["method"])

    def wait_event(self, name: str, tries: int = 400):
        for _ in range(tries):
            if name in self.events:
                self.events.remove(name)
                return True
            m = self._recv()
            if "method" in m:
                self.events.append(m["method"])
        return False

    def evaluate(self, expr: str):
        r = self.call("Runtime.evaluate", expression=expr, returnByValue=True, awaitPromise=True)
        if "exceptionDetails" in r:
            raise RuntimeError("page script error: " + json.dumps(r["exceptionDetails"])[:300])
        return (r.get("result") or {}).get("value")

    def wait_for(self, expr: str, timeout: float = 90.0, interval: float = 0.1) -> bool:
        """Poll `expr` in the page until it is truthy or `timeout` seconds pass (IT8: a fixed sleep after the load event failed on a loaded host).
        Returns whether the condition held; the caller keeps going either way, so a timeout shows up as the same measurement it always gave."""
        deadline = time.monotonic() + timeout
        while True:
            try:
                if self.evaluate(expr):
                    return True
            except RuntimeError:
                pass
            if time.monotonic() >= deadline:
                return False
            time.sleep(interval)

    def settle(self) -> None:
        """Two animation frames: layout has been computed after the last script ran (replaces a fixed 350-500 ms sleep once the ready marker is polled)."""
        self.evaluate("new Promise(function(r){requestAnimationFrame(function(){requestAnimationFrame(function(){r(1)})})})")

    def close(self):
        """Close Chromium gracefully, with process-group cleanup if startup or shutdown fails."""
        import os
        import signal
        import subprocess
        import time

        closed_cleanly = False
        if hasattr(self, "events") and self.proc.poll() is None:
            try:
                self.sock.settimeout(3)
                self.call("Browser.close")
                closed_cleanly = self.proc.wait(timeout=8) == 0
            except (OSError, RuntimeError, subprocess.TimeoutExpired):
                pass
        try:
            self.sock.close()          # absent when the start failed before the connection
        except Exception:
            pass
        if not closed_cleanly:
            pgid = self.proc.pid                  # start_new_session=True makes the browser its own group leader
            for sig, grace in ((signal.SIGTERM, 8.0), (signal.SIGKILL, 5.0)):
                try:
                    os.killpg(pgid, sig)
                except ProcessLookupError:
                    break
                end = time.time() + grace
                while time.time() < end:
                    self.proc.poll()                # reap the leader before checking for live helpers
                    try:
                        os.killpg(pgid, 0)
                    except ProcessLookupError:
                        break
                    time.sleep(0.05)
                else:
                    continue
                break
        try:
            self.proc.wait(timeout=5)
        except Exception:
            pass
        # Helpers outside the group (a crash handler, a utility process) may still be writing into the profile for a moment after the browser is gone:
        # remove it here, retrying until they have stopped, and fail loudly if they never do (the caller's directory removal is then clean).
        import shutil
        end = time.time() + 20
        while True:
            try:
                shutil.rmtree(self.profile)
                break
            except FileNotFoundError:
                break
            except OSError:
                if time.time() > end:
                    raise
                time.sleep(0.1)
        watch, self.watch = getattr(self, "watch", None), None
        if watch is not None:              # last: if anything above raised, the watcher still acts when this process ends
            try:
                watch.communicate(b"x", timeout=10)
            except (OSError, subprocess.TimeoutExpired):
                pass


MEASURE_JS = r"""(function(){var iw=__REQ__,de=document.documentElement,off=[];
function scrolls(e){for(var p=e.parentElement;p&&p!==document.body;p=p.parentElement){var o=getComputedStyle(p).overflowX;if(o==='auto'||o==='scroll'||o==='hidden')return true}return false}
var all=document.body.getElementsByTagName('*');for(var i=0;i<all.length&&off.length<6;i++){var e=all[i],r=e.getBoundingClientRect();if(r.width&&r.right>iw+1&&getComputedStyle(e).position!=='fixed'&&!scrolls(e)&&e.offsetParent!==null)off.push(e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(e.className&&e.className.baseVal===undefined?'.'+String(e.className).split(' ')[0]:'')+' right='+Math.round(r.right))}
return {entryBottom:(function(){var e=document.querySelector('.pathway-jump,.hero-go');return e?Math.round(e.getBoundingClientRect().bottom+window.scrollY):null})(),noteTop:(function(){var e=document.querySelector('.gen-note');return e?Math.round(e.getBoundingClientRect().top+window.scrollY):null})(),innerWidth:window.innerWidth,scrollWidth:de.scrollWidth,bodyScrollWidth:document.body.scrollWidth,clientWidth:de.clientWidth,visualViewportWidth:window.visualViewport?Math.round(window.visualViewport.width):null,ready:document.body.getAttribute('data-cur-ready'),offenders:off}})()"""


def brief_chars(c: dict) -> int:
    b = c["brief"]
    return sum(len(str(b[k])) for k in ("wwox", "external", "counter", "missing", "next")) + sum(len(str(s.get("title") or "")) + 40 for s in b["sources"]) + len(c["name"])


def scenarios(P: dict) -> list[tuple[str, str]]:
    cur = P["cur"]
    ids = [c["id"] for c in cur["cands"]]
    th = next((t["id"] for t in cur["threads"] if t["id"] == "Network excitability"), cur["threads"][0]["id"])
    a, b = (ids + ids)[:2]
    from urllib.parse import quote
    longest = max(cur["cands"], key=lambda c: (brief_chars(c), c["id"]))["id"]   # the card whose one-page synthesis is the longest: the worst case for the page limit
    return [("first_screen", ""), ("filtered_thread", "#c=thread:" + quote(th)), ("comparison", f"#compare={a},{b}"), ("export_card", "#export=" + a), ("technical_open", "#tech-versions"),
            ("brief", "#brief=" + longest), ("evidence_graph", "#chains"), ("work_order", "#work-order"),
            ("selection", "#selection"), ("hypotheses", "#hypotheses"), ("predictive", "#predictive"), ("contexts", "#contexts"),
            ("section_selection", "#section=selection"), ("section_predictive", "#section=predictive"),
            ("ranking", "#ranking"), ("section_rankingprint", "#section=rankingprint"), ("deepened_cases", "#deepened-cases"),
            ("explore_cand", "#x=cand:" + quote(a)), ("explore_need", "#x=need:" + quote(cur["needs"][0]["id"])), ("funnel_it20", "#funnel-it20")]


CUR_READY_JS = "document.body.getAttribute('data-cur-ready')==='1'"   # set by assets/curated.js when the curated part has rendered


def measure_viewports(html_path: Path, shots: Path | None = None, widths: list | None = None) -> list[dict]:
    """For each viewport and scenario: the page's OWN innerWidth and documentElement.scrollWidth, read after Emulation.setDeviceMetricsOverride.
    Returns [] when no Chromium exists (the caller reports that, never a fake pass). Print layout is measured with print media emulation at A4 width."""
    import base64
    import tempfile
    binary = find_chromium()
    if not binary:
        return []
    P = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', html_path.read_text(encoding="utf-8"), re.S).group(1).replace("<\\/", "</").replace("<\\!--", "<!--"))
    out = []
    with tempfile.TemporaryDirectory() as td:
        cdp = Cdp(binary, td)
        try:
            cdp.call("Page.enable")
            runs = [(w, h, mo) for (w, h, mobile) in VIEWPORTS if not widths or w in widths for mo in ((True, False) if mobile else (False,))]
            for (w, h, mobile) in runs:
                cdp.call("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=1, mobile=mobile)
                for name, frag in scenarios(P):
                    cdp.call("Page.navigate", url="about:blank")
                    cdp.events.clear()
                    cdp.call("Page.navigate", url=f"file://{html_path}{frag}")
                    cdp.wait_event("Page.loadEventFired")
                    cdp.wait_for(CUR_READY_JS)
                    cdp.settle()
                    m = cdp.evaluate(MEASURE_JS.replace("__REQ__", str(w)))
                    m.update({"requested": w, "scenario": name, "mobile": mobile, "overflow": m["scrollWidth"] > w or m["innerWidth"] > w})
                    if shots and (mobile or w > 390):
                        shots.mkdir(parents=True, exist_ok=True)
                        anchor = {"comparison": "#compare", "filtered_thread": "#navigate", "technical_open": "#tech-versions", "export_card": "body", "evidence_graph": "#chains", "work_order": "#work-order", "selection": "#selection", "ranking": "#ranking", "section_rankingprint": "body", "hypotheses": "#hypotheses", "predictive": "#predictive", "contexts": "#contexts", "deepened_cases": "#deepened-cases", "explore_cand": "#explore", "explore_need": "#explore", "funnel_it20": "#funnel-it20"}.get(name, "body")
                        y = cdp.evaluate("(function(){var e=document.querySelector(%s);return e?Math.max(0,Math.round(e.getBoundingClientRect().top+scrollY)-8):0})()" % json.dumps(anchor))
                        lm = cdp.call("Page.getLayoutMetrics")["cssContentSize"]
                        tall = name in ("export_card", "comparison", "brief", "evidence_graph", "selection", "hypotheses", "predictive", "contexts", "ranking") and w <= 390
                        clip = {"x": 0, "y": y, "width": w, "height": min(int(lm["height"]) - y, 3000 if tall else h), "scale": 1}
                        shot = cdp.call("Page.captureScreenshot", format="png", clip=clip, captureBeyondViewport=True)
                        fp = shots / f"{name}_{m['innerWidth']}px.png"
                        fp.write_bytes(base64.b64decode(shot["data"]))
                        m["shot"] = fp.name
                    out.append(m)
            # print layout: A4 width (794 css px), print media emulated; the page must not overflow and the export view must paginate
            cdp.call("Emulation.setDeviceMetricsOverride", width=794, height=1123, deviceScaleFactor=1, mobile=False)
            cdp.call("Emulation.setEmulatedMedia", media="print")
            sc_by = dict(scenarios(P))
            for name, frag in (("print_first_screen", ""), ("print_export_card", sc_by["export_card"]), ("print_brief", sc_by["brief"]), ("print_brief_all", "#brief=" + ",".join(c["id"] for c in P["cur"]["cands"])),
                              ("print_section_selection", sc_by["section_selection"]), ("print_section_hypotheses", "#section=hypotheses"), ("print_section_predictive", sc_by["section_predictive"]),
                              ("print_section_rankingprint", sc_by["section_rankingprint"]), ("print_section_ranking", "#section=ranking")):
                cdp.call("Page.navigate", url="about:blank")
                cdp.events.clear()
                cdp.call("Page.navigate", url=f"file://{html_path}{frag}")
                cdp.wait_event("Page.loadEventFired")
                cdp.wait_for(CUR_READY_JS)
                cdp.settle()
                m = cdp.evaluate(MEASURE_JS.replace("__REQ__", "794"))
                pdf = cdp.call("Page.printToPDF", paperWidth=8.27, paperHeight=11.69, printBackground=True, preferCSSPageSize=True)
                raw = base64.b64decode(pdf["data"])
                m.update({"requested": 794, "scenario": name, "mobile": False, "overflow": m["scrollWidth"] > 794 or m["innerWidth"] > 794, "pdf_pages": len(re.findall(rb"/Type\s*/Page[^s]", raw)), "pdf_bytes": len(raw)})
                if shots and name in ("print_export_card", "print_brief", "print_section_selection", "print_section_hypotheses", "print_section_predictive", "print_section_rankingprint", "print_section_ranking"):
                    (shots / f"{name[6:]}_print.pdf").write_bytes(raw)
                out.append(m)
            cdp.call("Emulation.setEmulatedMedia", media="")
        finally:
            cdp.close()
    return out


for _n in ("UI_IT", "POS_IT", "SCOPE_IT", "GOALS_IT", "THREAD_IT", "NEED_IT", "STATUS_IT", "COUNTRY_IT", "CRIT_IT", "STATE_IT", "OBJ_IT", "DEEPENED_LEVEL_IT"):
    globals()[_n] = _Loc(_n, globals()[_n])       # from here on a lookup answers in the page language being rendered (CUR)
LOC_TABLES = ("UI_IT", "POS_IT", "SCOPE_IT", "GOALS_IT", "THREAD_IT", "NEED_IT", "STATUS_IT", "COUNTRY_IT", "CRIT_IT", "STATE_IT", "OBJ_IT", "DEEPENED_LEVEL_IT")


def i18n_collect(dr: Path) -> tuple[dict, dict]:
    """The two source inventories: every English interface text (including shareability-policy labels) and every authored passage that reaches a page and is not
    an interface text (hash -> {text, src}): curated English passages seen by `lx`, and Italian-authored passages found by a marked rendering (every interface text prefixed
    with a marker, so what is left unmarked and Italian is authored data). Written to view/i18n/ui_source.json and content_source.json."""
    ui = {k: v for t in LOC_TABLES for k, v in globals()[t].leaves()}
    ui.update(allow_leaves(jload(dr / "view/shareable_sources.json") if (dr / "view/shareable_sources.json").exists() else {}))
    load_translations(dr)
    AUTH_IT.clear()                                   # collect from scratch: the inventory being rebuilt must not filter itself
    AUTH_EN.clear()
    load_en_scope(dr)
    CUR["collect"] = {}
    try:
        build(dr, "shareable", "it")
        content = dict(CUR["collect"])
    finally:
        CUR["collect"] = None
    TRANS["zz"] = {"ui": {k: "\u00a7" + v for k, v in ui.items()}, "content": {}}
    CUR["lang"] = "zz"
    try:
        page = render(build_payload(dr, "shareable"), dr)
    finally:
        CUR["lang"] = "it"
        TRANS.pop("zz", None)
    body = re.sub(r"<script\b.*?</script>|<style\b.*?</style>", "", page, flags=re.S)
    body = re.sub(r"<(span|b|dd)\b[^>]*\blang=\"en\"[^>]*>.*?</\1>", "", body, flags=re.S)
    for raw in TEXT_NODE.findall(body):
        t = html.unescape(raw).strip()
        low = re.sub(r"\bil-\d+[a-z0-9-]*\b", " ", t.lower())
        if text_hash(t) in EN_SCOPE:                  # ADV-131: a listed English-authored raw node is inventoried as English source
            content.setdefault(text_hash(t), {"text": t, "src": "en"})
            continue
        if "\u00a7" in t or len(t) < 6 or len(EN_WORDS.findall(low)) >= (3 if len(t) >= 25 else 1):
            continue
        if not ((len(t) >= 25 and len(IT_WORDS.findall(low)) >= 2) or (len(t) < 25 and (IT_WORDS.findall(low) or re.search(r"[àèéìòù]", low) or re.search(r"\\b\\w+(zione|mente|ività|ità)\\b|\\b\\w{7,}(are|ere|ire)\\b|\\b(ruoli|dei|bersagli|risultato|catalogo|artefatti|statistiche|premessa|ipotesi|osservazione|contrasto|quantità)\\b", low)))):
            continue
        content.setdefault(text_hash(t), {"text": t, "src": "it"})
    load_authored_inventory(dr)
    return ui, content


I18N_TOKEN_RE = re.compile(r"\{[a-zA-Z_0-9]*\}|&[a-z]+;|<[^>]+>|(?<![A-Za-z])[A-Z]{2,}[A-Z0-9]*\d+[A-Z0-9]*(?![A-Za-z0-9])|(?<![A-Za-z0-9])\d[\d.,]*\d|(?<![A-Za-z0-9])\d")


def i18n_tokens(text: str) -> Counter:
    """Placeholders, markup, identifiers and numbers of a text; digit groups are compared without their separator (Italian 0,39 / English 0.39; a thousands separator 2,769 / 2769)."""
    return Counter(I18N_TOKEN_RE.findall(re.sub(r"(?<=\d)[.,](?=\d)", "", text)))



def i18n_check(dr: Path) -> int:
    """Check current English wording and source inventories. Archived locales are optional builds."""
    ui, content = i18n_collect(dr)
    load_translations(dr)
    rc = 0
    # The committed inventory (what the translators and the i18n suite read) must equal a fresh collection: this is the same assertion `test_the_inventory_is_current`
    # makes, stated where the actor already runs this command, with the fix. 2026-11-12: an edited passage passed `check` and this command and failed the suite only in the battery.
    for name, fresh in (("ui_source.json", ui), ("content_source.json", content)):
        path = dr / "view" / I18N_SUBDIR / name
        if not path.exists() or json.loads(path.read_text(encoding="utf-8")) != fresh:
            print(f"inventory STALE: view/{I18N_SUBDIR}/{name} differs from a fresh collection; run: python3 -B framework/scripts/repurposing_view.py i18n --what collect, then translate what is new")
            rc = 1
    for lang in PUBLIC_LANGS:
        t = TRANS.get(lang, {}).get("ui", {})
        miss = [k for k in ui if k not in t]
        extra = [k for k in t if k not in ui]
        bad = [k for k in ui if k in t and i18n_tokens(ui[k]) != i18n_tokens(t[k]) and not k.startswith("THREAD_IT.")]
        print(f"ui_{lang}: {len(ui) - len(miss)}/{len(ui)} present; {len(extra)} unused; {len(bad)} with changed placeholders, identifiers or numbers")
        for k in bad[:8]:
            print(f"   changed: {k}: {sorted(set(I18N_TOKEN_RE.findall(ui[k])) ^ set(I18N_TOKEN_RE.findall(t[k])))[:6]}")
        rc |= bool(miss or bad)
        for k in miss[:5]:
            print(f"   missing: {k}")
    for lang in PUBLIC_LANGS:
        t = TRANS.get(lang, {}).get("content", {})
        mine = {h: v for h, v in content.items() if v["src"] != lang}
        have = [h for h in mine if h in t]
        stale = [h for h in t if h not in mine]
        bad = [h for h in have if i18n_tokens(mine[h]["text"]) != i18n_tokens(t[h])]
        print(f"content_{lang}: {len(have)}/{len(mine)} passages translated; {len(mine) - len(have)} stay in the original language (marker); {len(stale)} stale; {len(bad)} with changed identifiers or numbers")
        rc |= bool(bad)
        if len(have) < len(mine):
            gone = [h for h in mine if h not in t]
            print(f"   untranslated for {lang}: {len(gone)} passage(s), e.g. {gone[0]} ({mine[gone[0]]['src']}, {len(mine[gone[0]]['text'])} chars); translate them into view/{I18N_SUBDIR}/content_{lang}.json, then rebuild the pages and the package")
            rc = 1
    return rc


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("audit-shareable", "package"):   # IT5 P13: the proof and the package live in their own small modules
        if argv[0] == "audit-shareable":
            import repurposing_shareable_audit as _m
            return _m.main(["audit"] + argv[1:])
        import repurposing_shareable_package as _m
        return _m.main(argv[1:])
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", nargs="?", choices=["run", "check", "positions", "titles", "viewports", "i18n", "browser"], help="(also: audit-shareable, package: see the module docstring) browser: one short probe of the Chromium this shell would use (present, --version, headless + DevTools), to run before a long browser-dependent suite; run: write the view; check: exit 1 if a maintained page is stale; positions: print one TSV line per card x need with the inputs and the position (for re-derivation); titles: report (or with --refresh, fill) the source-title cache; viewports: measure the page at 360/390/768/1280 px with a real device-metrics emulation")
    ap.add_argument("--dr", type=Path, default=DEFAULT_DR, help="drug_repurposing directory (default: the module)")
    ap.add_argument("--source", choices=list(SOURCES), default=None,
                    help="run: full (default) embeds every row, written to view/index.html; shareable embeds only allowlisted rows (view/shareable_sources.json), written to view/index_shareable.html. check: both unless given")
    ap.add_argument("--out", type=Path, default=None, help="output file (default: <dr>/view/index.html or index_shareable.html); with check and no --source, only valid for one source")
    ap.add_argument("--lang", choices=list(OUTPUT_LANGS) + ["all"], default=None, help="run: page language (English by default); i18n: collect or check the translation files")
    ap.add_argument("--what", choices=["collect", "check"], default="check", help="i18n: collect writes view/i18n/ui_source.json and content_source.json; check verifies the translation files")
    ap.add_argument("--refresh", action="store_true", help="titles: fetch the missing titles (NCBI esummary, keyless, one call per 100 ids, no e-mail or tool parameter) into view/source_titles.json")
    ap.add_argument("--refetch", action="store_true", help="titles --refresh: fetch every referenced PMID again, not only the missing ones")
    ap.add_argument("--shots", type=Path, default=None, help="viewports: directory for screenshots (omit for measurements only)")
    a = ap.parse_args(argv)
    if not a.command:
        ap.print_help()
        return 0
    if a.command == "browser":
        return browser_preflight()
    if a.command == "titles":
        ids = referenced_pmids(a.dr)
        if a.refresh:
            doc = refresh_titles(a.dr, ids, refetch=a.refetch)
            have = doc["titles"]
        else:
            have = (jload(a.dr / TITLES_NAME).get("titles") if (a.dr / TITLES_NAME).exists() else {}) or {}
        miss = [i for i in ids if i not in have]
        print(f"{len(ids)} referenced PMIDs; {len(ids) - len(miss)} titled in {TITLES_NAME}; {len(miss)} without a title" + (": " + ", ".join(miss) if miss else ""))
        return 0 if (not miss or not a.refresh) else 1
    if a.command == "viewports":
        src = a.source or "shareable"
        out = a.out or (a.dr / "view" / OUT_NAME[src])
        try:
            binary = find_chromium()
        except BrowserCannotReadLocalPages as exc:
            print(f"ERROR: {exc}")                 # not a SKIP: the browser exists and cannot read the page, so nothing was measured and the run is not clean
            return 2
        if not binary:
            print("SKIP: no Chromium binary found; no viewport was measured")
            return 0
        res = measure_viewports(out.resolve(), a.shots)
        print("requested\tmobile_emulation\tinnerWidth\tscrollWidth\tvisualViewport\toverflow\tscenario\tnote")
        print("# first screen: bottom of the start-here row and top of the general note (css px from the top) against the viewport height: " + ", ".join(f'{m["requested"]}x{h}: {m["entryBottom"]}/{m["noteTop"]}' for m in res for (w, h, _mob) in VIEWPORTS if m["scenario"] == "first_screen" and m["mobile"] and w == m["requested"] and m["requested"] <= 390))
        bad = 0
        for m in res:
            bad += bool(m["overflow"])
            print(f'{m["requested"]}\t{m["mobile"]}\t{m["innerWidth"]}\t{m["scrollWidth"]}\t{m["visualViewportWidth"]}\t{"OVERFLOW" if m["overflow"] else "ok"}\t{m["scenario"]}\t' + ("; ".join(m["offenders"]) or (f'pdf pages {m["pdf_pages"]}' if "pdf_pages" in m else "")))
        return 1 if bad else 0
    if a.command == "positions":
        cur = build_payload(a.dr, a.source or "full")["cur"]
        nm = {n["id"]: n for n in cur["needs"]}
        print("\t".join(["card", "need", "result_in_wwox", "depth_class", "position", "kind", "counter_in_rows", "criteria_not_met"]))
        for c in cur["cands"]:
            for nid, l in c["links"].items():
                print("\t".join([c["id"], nid, l["result"], l["depth_class"], l["group"], l["kind"], str(l["counter_in_rows"]), "; ".join(x["text"] for x in l["criteria"] if not x["met"])]))
            if not c["links"]:
                print("\t".join([c["id"], "(no linked need)", "", "", "", "", "", ""]))
        return 0
    if a.command == "i18n":
        if a.what == "collect":
            ui, content = i18n_collect(a.dr)
            d = a.dr / "view" / I18N_SUBDIR
            d.mkdir(parents=True, exist_ok=True)
            (d / "ui_source.json").write_text(json.dumps(ui, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
            (d / "content_source.json").write_text(json.dumps(content, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
            print(f"collected {len(ui)} interface texts and {len(content)} curated passages into {d}")
            return 0
        return i18n_check(a.dr)
    if a.command == "run":
        src = a.source or "full"
        langs = langs_for(src, a.lang)
        if a.out and len(langs) > 1:
            raise SystemExit("--out names one file: give one --lang with it")
        for lg in langs:
            out = a.out or (a.dr / "view" / out_name(src, lg))
            text = build(a.dr, src, lg)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(text, encoding="utf-8")
            print(f"wrote {out} ({len(text.encode('utf-8')):,} bytes, source {src}, language {lg})")
            if src == "full" and lg == "en" and not a.out:
                (out.parent / "index.en.html").write_text(text, encoding="utf-8")
        return 0
    rc = 0
    for src in ([a.source] if a.source else list(SOURCES)):
        check_langs = langs_for(src, a.lang) if a.out else check_langs_for(src, a.lang)       # --out names one file: it keeps the single default language
        for lg in check_langs:
            out = a.out if (a.out and a.source and len(check_langs) == 1) else (a.dr / "view" / out_name(src, lg))
            text = build(a.dr, src, lg)
            if not out.exists() or out.read_text(encoding="utf-8") != text:
                print(f"STALE: {out} differs from a fresh {src} build ({lg}); run: python3 -B framework/scripts/repurposing_view.py run" + (" --source shareable" if src == "shareable" else ""))
                rc = 1
            else:
                print(f"view is current ({src}, {lg})")
    return rc


if __name__ == "__main__":
    sys.exit(main())
