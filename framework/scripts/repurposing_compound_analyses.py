"""Render the public compound analysis index from the published decision registers."""

import csv
from html import escape
import math
from pathlib import Path
import re

REPOSITORY = "https://github.com/marinomassimo-dot/legend-development/blob/main/"
DATA_PATH = "disease-models/wwox/research/drug_repurposing/"
# A linked PDF that is older than its card says so in its own link label (ADV-484; remove an entry when the report is regenerated).
PDF_LABEL_NOTES = {"baricitinib": "earlier version of the report, 28 November 2026"}
LINK = re.compile(r"\[([^\]\n]+)\]\(([^)\s]+)\)")
DOSSIER = re.compile(r"(?:continuous_compounds/)?[a-z0-9_-]+/[a-zA-Z0-9_.-]+\.md")
# 2026-12-15 (HE, ADV request after Pages runs #755/#756): the "RNA in context" detail links one file two levels down. Exactly that shape is accepted by the shareable audit,
# apart from DOSSIER (which also decides which register paths become links): a dated screen folder, one `extensionNN` folder, README.md, nothing else.
RNA_CONTEXT_LINK = re.compile(r"arc_egr1_screen_[0-9]{8}/extension[0-9]+/README\.md")
RUNTIME_LABEL = re.compile(r"\b(?:(?:SCI(?:ENCE)?[ _-]+)?CODEX(?:[ _-]+STRATEGY)?|CLAUDE(?:[ _-]+CODE)?)\b", re.I)
# A kept research role: "retain as a ... probe", or a clause that begins with Retain or Keep, or "stays a ... comparator". A clause start excludes a result sentence such as "8/10 slices retained a response".
RETAINED_COMPARISON = re.compile(r"\bretain(?:ed)?\s+(?:as|for)\s+[^.!?]{0,65}\b(?:probe|comparator|comparison)\b"
                                 r"|(?:^|[.!?]\s+|\band\s+|;\s+)(?:retain|keep)\b|\bstays\s+an?\s+[^.!?]{0,40}\b(?:probe|comparator|comparison)\b", re.I)
# The checkpoint writes the base form too ("Park for pediatric WWOX trial priority").
PARKED_OR_DEFERRED = re.compile(r"\b(?:park(?:ed|ing)?|defer(?:red|ring)?)\b", re.I)
GROUPS = (
    ("Targeted comparison", "comparison"),
    ("Lower-priority follow-up", "lower"),
    ("In progress", "active"),
    ("Assessment available", "unranked"),
    ("Follow-up deferred", "deferred"),
    ("Analysis pending", "pending"),
)


# Working-log tags that mark who wrote a paragraph and when ("[IT45]", "[IT46 audit]", "[SCI49 update 3]") and the placeholder the shareable payload
# leaves where a private file was cited. Neither is public text (ADV-537); the full row stays on the page in the compound list.
INTERNAL_TAG = re.compile(r"\s*\[(?:IT|SCI|HE|ADV)[ _]?\d[^\]\n]*\](?!\()")
PRIVATE_RECORD = re.compile(r"\s*\(?\s*a repository record \(not included in this package\)\s*\)?", re.I)
SENTENCE_END = re.compile(r"(?<=[.!?])\s+(?=[A-Z])")
# ADV-546: working-log vocabulary inside a parenthesis ("(ADV-322; the clinical position above is unchanged)", "(internal decision note ADV-322)") printed on two live cards.
# An assignment or window identifier (ADV, SCI, IT, HE plus a number), "research slot", "portfolio reconciliation", SCI_CODEX, Codex or mandate marks a clause as internal.
INTERNAL_MARK = re.compile(r"\b(?:ADV|SCI|IT|HE)[ _-]?\d+\b|(?i:\bresearch slot\b|\bportfolio reconciliation\b|\bSCI[_ ]?CODEX\b|\bcodex\b|\bmandate\b)")
INNER_PARENTHESIS = re.compile(r"\s*\(([^()]*)\)")


def strip_internal_parentheses(value: str) -> str:
    """Drop an internal remark in parentheses. A parenthesis whose FIRST ';'-clause carries an internal marker is removed whole ("(ADV-322; ...)"); in any other parenthesis only the
    marked clauses go, so the scope of a negative that sits in the same parenthesis (a search date, a file count) is kept."""
    def keep(found):
        clauses = [c.strip() for c in found.group(1).split(";")]
        if not INTERNAL_MARK.search(found.group(1)):
            return found.group(0)
        if INTERNAL_MARK.search(clauses[0]):
            return ""
        kept = [c for c in clauses if not INTERNAL_MARK.search(c)]
        return f" ({'; '.join(kept)})"
    return INNER_PARENTHESIS.sub(keep, str(value or ""))


def text(markdown: str) -> str:
    plain = LINK.sub(r"\1", markdown).replace("**", "").replace("`", "")
    return " ".join(RUNTIME_LABEL.sub("", plain).split())


def public_text(value: str) -> str:
    """Row text for a public card: links reduced to their labels, working-log tags, private-record placeholders and internal parentheses removed."""
    plain = strip_internal_parentheses(PRIVATE_RECORD.sub("", INTERNAL_TAG.sub("", str(value or ""))))
    return re.sub(r"\s+([.;,:])", r"\1", text(plain)).strip()


# ADV-554: the Decision box was printed for "deferred" cards only, so a decision the register parks ("N-acetylcysteine parked for trial prioritization, retained as a mechanistic probe.")
# never reached a card that RETAINED_COMPARISON also matches (0 of 146 Targeted-comparison cards carried one). It is printed for any card whose register label states the decision;
# decision_phrase() still returns "" for a label with no parked/deferred verb, so a Targeted-comparison card whose label is not parked gets no box (no new claim).
DECISION_GROUPS = ("deferred", "comparison")

DECISION_VERB = re.compile(r"\s+((?:parked|deferred)\b.*)$", re.I | re.S)


def decision_phrase(label: str) -> str:
    """The decision a checkpoint line states in its bold lead, in the register's own words ("Racemic baclofen parked for pediatric WWOX trial priority." gives
    "Parked for pediatric WWOX trial priority."). The lead was used for the tag and the title only, so a card showed "Follow-up deferred" and lost what was decided and why
    (ADV-539). A bare verb ("X parked.") adds nothing to the tag and gives no phrase."""
    found = DECISION_VERB.search(public_text(label.split(": ", 1)[-1]))
    phrase = found.group(1).rstrip(". ") if found else ""
    return phrase[:1].upper() + phrase[1:] + "." if len(phrase.split()) > 1 else ""


# ADV-556 rule (a): a bare-verb label ("Sultiame parked.") has no phrase, and the decision sits in the lead's first sentence ("No unselected pediatric WWOX trial is proposed now,
# and it is retained as a mechanistic comparator."). For a card of the comparison group (its tag, "Targeted comparison", does not say the compound is parked; the tag of a deferred
# card already says "Follow-up deferred", which is why ADV-539 found a bare verb adds nothing there: 5 deferred cards also have a bare verb and their first sentence is a finding)
# the Decision box shows that first sentence when it itself states a trial decision. No new text: the sentence moves out of the found box (see render_card).
DECISION_SENTENCE = re.compile(r"\b(?:no|not)\b[^.!?]{0,80}\btrial\b[^.!?]{0,40}\b(?:proposed|assigned|planned|recommended)\b", re.I)


def is_bare_verb(label: str) -> bool:
    found = DECISION_VERB.search(public_text(label.split(": ", 1)[-1]))
    return bool(found) and len(found.group(1).rstrip(". ").split()) <= 1


def line_decision(label: str, lead: str, group: str) -> tuple[str, bool]:
    """The Decision a checkpoint line gives its card, and whether it is the lead's own first sentence (rule (a)). Only a card of DECISION_GROUPS has one; a label with a phrase
    keeps the phrase; a bare-verb label in the comparison group takes the lead's first sentence when that sentence states a trial decision."""
    if group not in DECISION_GROUPS:
        return "", False
    phrase = decision_phrase(label)
    if phrase:
        return phrase, False
    if group == "comparison" and is_bare_verb(label):
        sentence = first_sentence(lead)
        if DECISION_SENTENCE.search(sentence):
            return sentence, True
    return "", False


# ADV-543: the repository never defines "parked"; ADV decided this wording (each half is a repository statement; "means" is ADV's choice). Printed once, in the method paragraph, with typographic quotes like the rest of the page text.
PARKED_MEANING = ('In the deferred group, “parked” means the register assigns the compound no pediatric WWOX trial priority now; '
                  'a deferred intervention can still be an informative probe.')

NO_PRIORITY_NOW = re.compile(r"^No\b[^.!?]{0,60}\bpriorit(?:y|ization)\b[^.!?]{0,30}\bassigned now\.?$", re.I)


def decision_is_repeated(decision: str, found: str) -> bool:
    """The Decision box is not printed when the first sentence of the block under it already says the same: the identical words, or the register's bare restatement
    "No pediatric WWOX trial priority is assigned now." (ADV-540: 0 cards repeat the box word for word; ambroxol, caffeine citrate and stiripentol repeat it in that form).
    A longer first sentence that adds words of its own (fenfluramine) keeps the box."""
    first = SENTENCE_END.split(public_text(found), maxsplit=1)[0]
    squash = lambda s: re.sub(r"[^a-z0-9]+", " ", s.casefold()).strip()
    return bool(first) and (squash(first) == squash(decision) or bool(NO_PRIORITY_NOW.match(first)))


def first_sentence(value: str) -> str:
    return SENTENCE_END.split(public_text(value), maxsplit=1)[0]


def lead_sentence(body: str) -> str:
    """The register text before the first link. A line that opens with a link names a heading, not a sentence: the label is dropped, and the text after it is kept
    only when it holds a sentence (a line that is a list of links has no lead). The cut accepts a link with or without whitespace before it (ADV-537)."""
    opening = re.match(r"\[[^\]\n]+\]\([^)\s]+\)", body)
    rest = body[opening.end():] if opening else body
    lead = re.split(r"\s+\[|(?<!\s)\[(?=[^\]\n]+\]\()", rest, maxsplit=1)[0].replace(" · ", "").rstrip()
    if opening:
        lead = lead.lstrip(" ·,;:–-")
        if not (len(lead.split()) >= 3 and re.search(r"[.!?]", lead)):
            return ""
    return lead


def table(source: str, columns: int = 3):
    for line in source.splitlines():
        cells = [c.strip() for c in line.strip("|").split("|")]
        if line.startswith("|") and len(cells) == columns:
            yield cells


def read_register(dr: Path, relative: str) -> str:
    path = dr / relative
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def dossier_links(dr: Path, source: str, prefix: str = "") -> dict[str, str]:
    links = {}
    for label, target in LINK.findall(source):
        if not prefix and not target.startswith("../"):
            continue
        path = prefix + target.removeprefix("../")
        if DOSSIER.fullmatch(path) and not RUNTIME_LABEL.search(path) and (dr / path).is_file():
            links[path] = text(label)
    return links


def name_key(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", name.casefold().replace("β", "beta")).strip()


def programme_cards(dr: Path):
    register = read_register(dr, "continuous_compounds/README.md")
    programme, _, checkpoint = register.partition("## Current checkpoint")
    questions = {}
    for order, description, question in table(programme):
        if order.isdecimal():
            name, _, strand = description.partition(", ")
            questions[name_key(name)] = (name, strand, text(question))
    cards = {}
    for line in checkpoint.splitlines():
        summary = re.match(r"\*\*(.+?)\*\*\s*(.*)", line)
        if not summary:
            continue
        label, body = summary.groups()
        links = dossier_links(dr, body, "continuous_compounds/")
        if not links:
            continue
        slug = next(iter(links)).split("/")[1]
        if slug in cards:
            cards[slug]["links"].update(links)
            # ADV-556 rule (b): a slug with several checkpoint lines is built from the first (name, group, result); the first line that yields a decision phrase gives the Decision
            # (clemastine: the first line, "Completed targeted follow-up", states none and a later one says "parked for trial prioritization"). Only the box is taken: a later
            # line never changes the tag, the text or the group, and never supplies the lead's first sentence (rule (a) uses the lead of the line the card is built from).
            if not cards[slug]["decision"]:
                cards[slug]["decision"] = line_decision(label, "", cards[slug]["group"])[0]
            continue
        name = re.split(r"\s+(?:parked|deferred|retained)\b", label.split(": ", 1)[-1], maxsplit=1, flags=re.I)[0].rstrip(".")
        key = name_key(name)
        question = questions.get(key)
        if question is None:
            question = next((v for k, v in questions.items() if k.startswith(key + " ") or key.startswith(k + " ")), None)
        _, strand, question = question or (name, "", "")
        lead = lead_sentence(body)
        disposition = label + " " + lead
        group = "unranked"
        if label.startswith("Active compound:"):
            group = "active"
        elif RETAINED_COMPARISON.search(disposition):
            # The source may defer a trial and explicitly retain an experiment.
            group = "comparison"
        elif PARKED_OR_DEFERRED.search(disposition):
            group = "deferred"
        elif re.search(r"\b(?:high(?:est)? priority|priority follow-up)\b", disposition, re.I):
            group = "priority"
        elif re.search(r"\b(?:retained|prioritize|targeted comparison)\b", disposition, re.I):
            group = "comparison"
        dossier = f"continuous_compounds/{slug}/README.md"
        if (dr / dossier).is_file():
            links = {dossier: "Full dossier", **links}
        decision, from_lead = line_decision(label, lead, group)
        cards[slug] = dict(name=name[0].upper() + name[1:], strand=strand, question=question, result=public_text(lead), group=group, links=links,
                           decision=decision, decision_from_lead=from_lead)

    # A newly published README can appear before the next checkpoint update.
    for path in sorted((dr / "continuous_compounds").glob("*/README.md")):
        slug = path.parent.name
        if slug not in cards and re.fullmatch(r"[a-z0-9_-]+", slug):
            name, strand, question = questions.get(name_key(slug), (slug.replace("_", " ").capitalize(), "", ""))
            cards[slug] = dict(name=name, strand=strand, question=question, result="", group="unranked",
                               links={path.relative_to(dr).as_posix(): "Full dossier"})
    return cards


def cycle_cards(dr: Path):
    register = read_register(dr, "cycle_20261123/README.md")
    links = dossier_links(dr, register)
    cards = {}
    for name, result, question in table(register):
        slug = name_key(name).replace(" ", "_")
        sources = {path: label for path, label in links.items() if path.startswith(slug + "_")}
        if not sources:
            continue
        group = "unranked"
        if result.startswith("Highest priority "):
            group = "priority"
        elif result.startswith("Prioritize "):
            group = "comparison"
        elif result.startswith("Lower priority "):
            group = "lower"
        cards[slug] = dict(name=name, strand="Circuit excitability", question=text(LINK.sub("", question)).strip(" ·"),
                           result=text(result), group=group, links=sources)
    return cards


def render_card(slug: str, card: dict, label: str, pdf_reports: set[str]) -> str:
    title = escape(card["name"])
    links = "".join(f'<li><a href="{REPOSITORY}{DATA_PATH}{p}">{escape(t)}</a></li>' for p, t in card["links"].items())
    report_slug = slug if slug in pdf_reports else slug.replace("_", "-")
    pdf_note = f"; {escape(PDF_LABEL_NOTES[slug])}" if slug in PDF_LABEL_NOTES else ""
    pdf = f'<a href="reports/{report_slug}.pdf">Research report (PDF{pdf_note})</a>' if report_slug in pdf_reports else ""
    strand = f'<p class="ca-strand">{escape(card["strand"])}</p>' if card["strand"] else ""
    role = card.get("role")
    # A sentence that opens with "Reopen" is the reopening condition whatever word follows ("Reopen for|when|if|with|on|at|after|the ..."): it goes to the
    # forward block with the others (ADV-550; the first version recognised only for|when|if and left 11 cards with the condition inside the findings box).
    rationale, *reopen = re.split(r"(?<=[.!?])\s+(?=Reopen\s+\w)", card["result"], maxsplit=1, flags=re.I)
    next_step = card.get("next_step")
    if not next_step and reopen:
        next_step = re.split(r"(?<=[.!?])\s+(?=[A-Z])", reopen[0], maxsplit=1)[0]
    decision = card.get("decision")
    if decision and card.get("decision_from_lead") and not card.get("why"):
        # ADV-556: the Decision is the first sentence of this very text; it moves to its own box instead of printing twice.
        head, *tail = SENTENCE_END.split(rationale, maxsplit=1)
        if head == decision:
            rationale = tail[0] if tail else ""
    if decision and decision_is_repeated(decision, card.get("why") or rationale):
        decision = ""
    fields = [("Decision", decision),
              ("Why it matters" if card.get("why") else "What the analysis found", card.get("why") or rationale),
              ("What is still uncertain", card.get("limit")),
              ("What would move it forward", next_step or card["question"])]
    facts = "".join(f'<div><dt>{heading}</dt><dd>{escape(value)}</dd></div>' for heading, value in fields if value)
    pinned = f'<a class="ca-permalink" href="#analysis-{slug}" aria-label="Link to {title} analysis">Link to this analysis</a>'
    investigation = card.get("investigation")
    thread = f'<a href="#{investigation}">Related investigation</a>' if investigation else ""
    row = card.get("row")
    thread += f'<a href="#cv-{escape(row)}">Full investigation row</a>' if row else ""
    # The collapsed paragraph exists for text the boxes above do not show; when every sentence of the
    # register paragraph is already in a visible box (a rationale plus one reopen sentence) it is not repeated (ADV-515).
    shown = " ".join(value for _, value in fields if value)
    new_text = any(s not in shown for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])", card["result"]) if s)
    summary = card["result"] if (card.get("why") or reopen) and new_text else ""
    details = f'<p>{escape(summary)}</p>' if summary else ""
    if card.get("cortical_rna"):
        details += cortical_rna_detail(card["cortical_rna"])
    if observation := card.get("rna_context"):
        details += (f'<p><strong>RNA in context</strong> · {escape(observation["finding"])} '
                    f'<a href="{REPOSITORY}{DATA_PATH}{RNA_SCREEN}/extension13/README.md">Models, controls and limits</a></p>')
    if next_step and card["question"] and card["question"] != next_step:
        details += f'<p><strong>Research question</strong> {escape(card["question"])}</p>'
    if links:
        details += f'<ul>{links}</ul>'
    more = f'<details><summary>Evidence and scientific detail</summary>{details}</details>' if details else ""
    return (f'<article class="ca-card" id="analysis-{slug}"><span class="ca-tag">{label}</span>'
            f'<h4>{title}</h4>{strand}' + (f'<p class="ca-role">{escape(role)}</p>' if role else "")
            + (f'<dl class="ca-facts">{facts}</dl>' if facts else "")
            + f'<div class="ca-links">{pinned}{pdf}{thread}</div>{more}</article>')


def comparison_cards(dr: Path):
    """Summarise specific research uses from the existing public compound register."""
    _, _, source = read_register(dr, "continuous_compounds/README.md").partition("\n## Comparisons by research question\n")
    for slug, name, strand, investigation, role, why, limit, next_step, reference in table(source, 9):
        if not re.fullmatch(r"[a-z][a-z0-9_]*", slug) or (investigation and not re.fullmatch(r"INV-\d+", investigation)):
            continue
        if not name or not next_step:
            continue
        yield slug, dict(name=text(name), strand=text(strand), investigation=investigation, role=text(role),
                         why=text(why), limit=text(limit), next_step=text(next_step),
                         links=dossier_links(dr, reference))


def public_slug(label: str) -> str:
    key = name_key(label)
    return {"dichloroacetate": "sodium_dichloroacetate"}.get(key, key.replace(" ", "_"))


def pending_card(label: str, item: dict) -> dict:
    """A compound named in an investigation row with no analysis of its own. The card shows the row's own label, action, rationale and counter-reading, the first sentence of
    its next test, and a link to the full row on the same page; working-log tags and private-record placeholders never reach it (ADV-537). The row is a list entry,
    so it can name several compounds: the card says which one it is titled with."""
    name = label[:1].upper() + label[1:]
    row = public_text(item.get("label")).rstrip(".")
    rest = " ".join(s for s in (public_text(item.get("action")), public_text(item.get("rationale"))) if s)
    why = (f"{name} is named in the investigation row \u201c{row}\u201d. {rest}" if row else "").strip()
    next_step = first_sentence(item.get("next_test") or "") or "Establish what this compound can distinguish in the published comparison."
    return dict(name=label, strand="", role="Named in an investigation", result="", why=why, limit=public_text(item.get("counter")),
                next_step=next_step, question="", row=item.get("item_id") or "", group="pending", links={})


RNA_SCREEN = "arc_egr1_screen_20261214"
RNA_FIELDS = ("ARC", "EGR1", "NPTX2", "glycolysis", "respiration", "synapse", "other_IEG", "ISR", "heat")
# Reviewed form-to-card links only. Keep the actual tested form on each record.
RNA_FORMS = {"clemastine_fumarate": "clemastine", **{
    name + "_hcl": name for name in ("guanfacine", "memantine", "metformin", "pioglitazone", "riluzole", "terazosin", "verapamil")
}}


def cortical_rna_profiles(dr: Path) -> dict:
    """Measured perturbations in non-WWOX mouse cultures. No functional or ranking inference."""
    path = dr / RNA_SCREEN / "profiles.tsv"
    if not path.is_file():
        return {}
    profiles = {}
    seen = set()
    with path.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            form = public_slug(row["compound"])
            slug = RNA_FORMS.get(form, form)
            gsm = row["gsm"]
            changes = {name: float(row[name]) for name in RNA_FIELDS}
            dose = float(row["nominal_uM"])
            if (not slug or slug in profiles or gsm in seen or not re.fullmatch(r"GSM[0-9]+", gsm)
                    or not 0 < dose < math.inf or not all(map(math.isfinite, changes.values()))):
                raise ValueError(f"Check cortical RNA profile for {slug} at {gsm}")
            seen.add(gsm)
            profiles[slug] = dict(form=row["compound"], gsm=gsm, nominal_uM=dose, delta=changes,
                                  guarded=row["guarded"] == "1", selective=row["selective"] == "1",
                                  robust=row["robust_selective"] == "1", functional_recovery=None,
                                  robust_floor=row["robust_floor_selective"] == "1",
                                  omit_selective=int(row["omit_selective"]), flags=row["flags"])
    # Post-treatment neighbours can share real biology. They never replace vehicle estimates.
    followup = path.with_name("followup.tsv")
    if followup.is_file():
        by_gsm = {profile["gsm"]: profile for profile in profiles.values()}
        with followup.open(encoding="utf-8", newline="") as stream:
            for row in csv.DictReader(stream, delimiter="\t"):
                record = by_gsm[row["gsm"]]
                size = int(row["n"])
                contrasts = record.setdefault("active_comparisons", {})
                if (record["form"] != row["compound"] or size not in (3, 5, 10)
                        or size in contrasts or row["selective_floor"] not in ("0", "1")):
                    raise ValueError(f"Check cortical comparison at {record['gsm']}")
                contrasts[size] = row["selective_floor"] == "1"
    return profiles


def cortical_rna_detail(profile: dict) -> str:
    """Keep the result and its transfer limit together in the evidence drawer."""
    values = profile["delta"]
    changes = ", ".join(f"{key} {values[key]:+.2f}" for key in ("ARC", "EGR1", "NPTX2"))
    if profile["robust"]:
        status = "The RNA pattern survived the reference checks."
    elif profile["robust_floor"]:
        status = "Only the one-sided check held. NPTX2 could rise further."
    elif profile["selective"]:
        status = "The pattern depended on the reference. Its variation exceeded the NPTX2 stability band."
    elif profile["guarded"]:
        status = "The broad filter passed, but the selective RNA criterion failed."
    else:
        status = "The joint RNA criterion failed in this exposure."
    comparisons = profile.get("active_comparisons", {})
    if len(comparisons) == 3 and not any(comparisons.values()):
        status += " The selective pattern did not hold against other drugs with similar RNA profiles."
    # 2026-12-15 (ADV, concentration series): the screen's nominal concentration and exposure time are NOT printed on a card; they stay in the deposit tables of the screen folder.
    # The Codex-loop generator must not add them back: the shareable text carries no concentration of any drug (gate CONCENTRATION_FIGURE).
    return (f'<p><strong>Mouse cortical RNA</strong> · {escape(profile["form"])}. {changes} in log2(1 + CPM) versus the median of nine vehicles. '
            f'{status} One library in a culture without WWOX loss. Energy, firing and functional rescue were unmeasured. '
            f'<a href="https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={profile["gsm"]}">{profile["gsm"]}</a> · '
            f'<a href="{REPOSITORY}{DATA_PATH}{RNA_SCREEN}/README.md">RNA screen and limitations</a></p>')


def contextual_rna_notes(dr: Path) -> dict:
    """Keep distinct exposures and partial observations outside the cortical scoring fields."""
    path = dr / RNA_SCREEN / "extension13" / "notes.tsv"
    if not path.is_file():
        return {}
    notes = {}
    with path.open(encoding="utf-8", newline="") as stream:
        for record in csv.DictReader(stream, delimiter="\t"):
            key = record["slug"]
            if not key or key in notes or not record["coverage"] or not record["finding"]:
                raise ValueError(f"Check RNA context at {key}")
            notes[key] = record
    return notes


def load_cards(dr: Path, public_compounds=()) -> dict:
    cards = cycle_cards(dr)
    for slug, card in programme_cards(dr).items():
        if slug in cards:
            card["links"] = {**cards[slug]["links"], **card["links"]}
        cards[slug] = card
    for slug, comparison in comparison_cards(dr):
        card = cards.setdefault(slug, dict(result="", question="", group="comparison", links={}))
        cards[slug] = {**card, **comparison, "links": {**card["links"], **comparison["links"]}}
    for item in public_compounds:
        for name in item.get("names_public") or ():
            label = name["label"]
            slug = public_slug(label)
            if not slug or slug in cards:
                continue
            cards[slug] = pending_card(label, item)
    for slug, profile in cortical_rna_profiles(dr).items():
        if slug in cards:
            cards[slug]["cortical_rna"] = profile
    for slug, observation in contextual_rna_notes(dr).items():
        if slug in cards:
            cards[slug]["rna_context"] = observation
    return cards


def render_research_priorities(dr: Path, cards: dict) -> str:
    register = read_register(dr, "continuous_compounds/README.md")
    _, _, priorities = register.partition("\n## Research priorities by question\n")
    priorities, _, _ = priorities.partition("\n## ")
    entries = {}
    for slug, question, decision in table(priorities):
        card = cards.get(slug)
        if not card or not all(card.get(field) for field in ("why", "limit", "next_step", "links")):
            continue
        if not question or not decision or slug in entries:
            continue
        name = escape(card["name"])
        entries[slug] = (
            '<li class="ca-priority-question">'
            f'<h4>{escape(text(question))}</h4>'
            f'<p>{escape(text(decision))}</p>'
            f'<a href="#analysis-{slug}">{name} analysis</a></li>'
        )
    if not entries:
        return ""
    return ('<div class="ca-pathways" id="ca-priority" role="region" aria-labelledby="ca-pathways-title">'
            '<h3 id="ca-pathways-title">Priority follow-up</h3>'
            '<p>WWOX research priorities ordered by what the next comparison could resolve. '
            'Open each analysis for the evidence and limits.</p>'
            f'<ol class="ca-pathway-grid">{"".join(entries.values())}</ol></div>')


def render(dr: Path, pdf_reports: set[str], cards: dict | None = None) -> str:
    cards = load_cards(dr) if cards is None else cards
    if not cards:
        return ""

    sections = []
    for label, group in GROUPS:
        # A dossier's own priority describes its comparison. The public shortlist above
        # is the only section that orders priorities across research questions.
        source_groups = {"comparison", "priority"} if group == "comparison" else {group}
        rows = sorted(((slug, c) for slug, c in cards.items() if c["group"] in source_groups),
                      key=lambda row: row[1]["name"].casefold())
        if not rows:
            continue
        rendered = "".join(render_card(slug, card, label, pdf_reports) for slug, card in rows)
        heading = f'<h3>{label} <span>{len(rows)}</span></h3>'
        grid = f'<div class="ca-grid">{rendered}</div>'
        if group == "deferred":
            sections.append(f'<details class="ca-section ca-archive" id="ca-{group}"><summary>{label} <span>{len(rows)}</span></summary>{grid}</details>')
        else:
            sections.append(f'<div class="ca-section" id="ca-{group}">{heading}{grid}</div>')
    return (f'<section id="compound-analyses" class="compound-analyses" aria-labelledby="ca-title"><header class="ca-hero">'
            f'<h2 id="ca-title">Compound Analyses</h2><p>Find the evidence, the biggest uncertainty and the next useful comparison for each WWOX research lead.</p>'
            f'<div class="ca-metrics"><span>{len(cards)} compounds</span><a href="#ca-browse">Browse all analyses</a></div></header>'
            + render_research_priorities(dr, cards) +
            '<h3 class="ca-browse-title" id="ca-browse">All compound analyses</h3>'
            '<p class="ca-method">Groups reflect the individual dossier records. Names within each group are alphabetical. ' + escape(PARKED_MEANING, quote=False) + ' Research use only. Not medical advice.</p>'
            '<div class="ca-search" hidden><label for="ca-query">Find a compound</label>'
            '<input id="ca-query" type="search" placeholder="Search by name or mechanism"><span role="status"></span></div>'
            + "".join(sections) + "</section>")
