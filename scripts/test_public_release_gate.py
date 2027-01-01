#!/usr/bin/env python3
"""Regression tests for public_release_gate.py."""

from __future__ import annotations

import html
import importlib.util
import json
import time
import os
import shutil
import subprocess
import re
import sys
import tempfile
import unittest
from pathlib import Path


GATE_PATH = Path(__file__).with_name("public_release_gate.py")
SPEC = importlib.util.spec_from_file_location("public_release_gate", GATE_PATH)
assert SPEC and SPEC.loader
GATE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = GATE
SPEC.loader.exec_module(GATE)


def planted_cases():
    """(file name, text, finding code): one positive for EVERY alternative of every search the privacy scan guards with a
    literal, and the forms a guard special-cases. A guard that forgets an alternative loses the finding silently; this
    list is what makes that loss visible, so a new alternative in a pattern gets a new line here with its literal there.
    """
    a, b = "Q230P", "c.1057-2A>G"
    word = "".join(map(chr, (66, 105, 109, 98, 97)))
    homonym = GateTests.homonym()
    cases = [("id.md", "note " + word + " here\n", "DIRECT_IDENTIFIER"),
             ("registries/corpus_seed_pubmed_20260101.jsonl", '{"fore_name": "' + word + '"}\n', "PUBLIC_BIBLIOGRAPHIC_AUTHOR")]
    for root in ("/Users/", "/home/", "/var/folders/", "~/", "C:\\Users\\"):
        cases.append(("path.md", "see " + root + homonym + "\n", "DIRECT_IDENTIFIER"))
    cases.append(("mail.md", "write to someone@institute.org today\n", "EMAIL_ADDRESS"))
    for text in ("report NG12345", "referto ID NG-12345", "REPORT id NG123456"):
        cases.append(("r.md", text + "\n", "REPORT_IDENTIFIER"))
    for kind in ("", "RSA ", "EC ", "OPENSSH "):
        cases.append(("k.md", "-----BEGIN " + kind + "PRIVATE KEY-----\n", "PRIVATE_KEY"))
    for text in ("source_scope: PRIVATE", "provenance: MIXED", "PROVENANCE : private", "Source_Scope: mixed"):
        cases.append(("t.md", text + "\n", "NON_PUBLIC_PROVENANCE"))
    key = "a1B2" * 8
    cases += [("s.md", "sk-" + key + "\n", "OPENAI_KEY"), ("s.md", "ghp_" + key + "\n", "GITHUB_TOKEN"),
              ("s.md", "github_pat_" + key + "\n", "GITHUB_TOKEN"), ("s.md", "AKIA" + "ABCDEFGH23456789" + "\n", "AWS_KEY")]
    for text in ("password: abcdefgh12", "PASSWD=abcdefgh12", "pwd : abcdefgh12"):
        cases.append(("s.md", text + "\n", "PASSWORD_ASSIGNMENT"))
    for form in ("Q230P", "Q 230 P", "p.Gln230Pro", "p.(Gln230Pro)", "Gln 230 Pro"):
        cases.append(("v.md", form + " and " + b + " occur in trans.\n", "REIDENTIFYING_VARIANT_COMBINATION"))
    for form in ("c.1057-2A>G", "c.1057\u22122A>G", "c.1057\u20132A>G", "C. 1057 - 2 a > g"):
        cases.append(("v.md", a + " and " + form + " are biallelic.\n", "REIDENTIFYING_VARIANT_COMBINATION"))
    for closing in ("These two variants are in trans.", "Together they are biallelic alleles.",
                    "The alleles together are in trans.", "Combining both variants gives a compound genotype."):
        cases.append(("x.md", "First " + a + ".\n\nThen " + b + ".\n\n" + closing + "\n", "REIDENTIFYING_VARIANT_COMBINATION"))
    maternal = ("maternal", "maternally", "mother", "mothers", "mother's", "materno", "materna", "madre")
    paternal = ("paternal", "paternally", "father", "fathers", "father's", "paterno", "paterna", "padre")
    for side, other in [(m, "paternal") for m in maternal] + [("maternal", p) for p in paternal]:
        cases.append(("p.md", "A " + side + " change and a " + other + " change.\n", "PARENT_OF_ORIGIN_PAIRING"))
    cases.append(("p.md", "PMID 12345678: a MATERNAL change and a FATHER change.\n", "PARENT_OF_ORIGIN_ATTRIBUTED"))
    cases.append(("p.jsonl", '{"n": "the mother and the father"}\n', "PARENT_OF_ORIGIN_PAIRING"))
    cases.append(("p.html", "x " * 900 + "the madre and the padre " + "y " * 900 + "\n", "PARENT_OF_ORIGIN_PAIRING"))
    for side in maternal + paternal + ("parent-of-origin", "parent of origin"):
        cases.append(("l.md", "The " + side + " " + a + " call.\n", "PARENT_OF_ORIGIN_VARIANT_LINKAGE"))
    cases.append(("l.md", "The maternal " + b + " call.\n", "PARENT_OF_ORIGIN_VARIANT_LINKAGE"))
    for reference in ("reference genotype", "genotipo di riferimento", "worked example alleles", "worked-example allele"):
        cases.append(("g.md", "A maternal part of the " + reference + " here.\n", "PARENT_OF_ORIGIN_REFERENCE_GENOTYPE"))
    nouns = ("the proband", "The\nproband", "proband", "index patient", "patient-specific", "patient-derived",
             "individual patient", "index case", "case subject", "affected child", "affected individual", "study participant")
    for noun in nouns:
        cases.append(("c.md", "Data of " + noun + " at 5 mg/kg.\n", "CLINICAL_CASE_LINKAGE"))
    for term in ("folinate", "folinato", "lamotrigine", "levetiracetam", "ketogenic diet", "AED titration",
                 "clinical record", "clinical regimen", "patient cell", "patient cells", "cellule del proband",
                 "cellule di proband", "cellule the proband"):
        cases.append(("c.md", "A proband and " + term + " appear.\n", "CLINICAL_CASE_LINKAGE"))
    for country in ("Italy", "Italia", "Italian"):
        cases.append(("c.md", "A proband seen in " + country + ".\n", "GEOGRAPHIC_CASE_LINKAGE"))
    cases.append(("c.md", "THE PROBAND SEEN IN ITALY.\n", "GEOGRAPHIC_CASE_LINKAGE"))
    cases.append(("c.md", "The proband has " + a + ".\n\nAlso " + b + ".\n", "REIDENTIFYING_VARIANT_COMBINATION"))
    cases.append(("c.md", "The proband carries a maternal " + a + ".\n", "PARENT_OF_ORIGIN_LINKAGE"))
    cases.append(("c.js", "/* the affected child, " + a + ", father side */\n", "PARENT_OF_ORIGIN_LINKAGE"))
    for link in ("nello stesso caso", "nello stesso individuo", "nello stesso paziente", "nella stessa persona",
                 "nel medesimo soggetto", "nella medesima bambina", "in un eterozigote composto", "in eterozigoti composti",
                 "in varianti bialleliche", "in soggetti biallelici", "di chi porta entrambe", "dove portano entrambi",
                 "in un portatore di entrambi", "in una portatrice di entrambe", "in combinazione allelica", "nel genotipo composto",
                 "come alleli appaiati", "come alleli accoppiati", "nel genotipo a due varianti", "in co-occorrenza", "che cooccorrono"):
        cases.append(("it.md", a + " e " + b + " " + link + ".\n", "REIDENTIFYING_VARIANT_COMBINATION"))
    for noun in ("il probando", "il paziente indice", "il caso indice", "il soggetto indice", "il bambino affetto",
                 "la bambina affetta", "l'individuo affetto", "un dato specifico del paziente", "linee derivate dal paziente",
                 "cellule derivate da paziente", "un singolo paziente", "un partecipante allo studio"):
        cases.append(("it.md", "Dati: " + noun + ", 5 mg/kg.\n", "CLINICAL_CASE_LINKAGE"))
    for closing in ("Queste due varianti sono in trans.", "Le due varianti sono in trans.", "Insieme gli alleli sono in trans.",
                    "Gli alleli, insieme, sono in trans.", "Combinando le varianti si ha un genotipo composto."):
        cases.append(("it.md", "Prima " + a + ".\n\nPoi " + b + ".\n\n" + closing + "\n", "REIDENTIFYING_VARIANT_COMBINATION"))
    for word in ("genotype", "phenotype", "diagnosis", "known"):          # each contains "no": none of them is a negation
        cases.append(("n.md", "The proband " + word + ": " + a + " and " + b + ".\n", "REIDENTIFYING_VARIANT_COMBINATION"))
        cases.append(("n.md", "The proband " + word + ": a maternal " + a + ".\n", "PARENT_OF_ORIGIN_LINKAGE"))
    # non-ASCII letters that (?i) reads as i, s or k: lowercasing does not (except the Kelvin sign), so the guards must not rely on it
    cases += [("u.md", "A \u017ftudy participant at 5 mg/kg.\n", "CLINICAL_CASE_LINKAGE"),
              ("u.md", "PAT\u0130ENT-DERIVED line, ketogenic diet.\n", "CLINICAL_CASE_LINKAGE"),
              ("u.md", "The affected ch\u0131ld, folinate.\n", "CLINICAL_CASE_LINKAGE"),
              ("u.md", "A proband on a \u212aetogenic diet.\n", "CLINICAL_CASE_LINKAGE"),
              ("u.md", "A proband on lamotr\u0131g\u0131ne.\n", "CLINICAL_CASE_LINKAGE"),
              ("u.md", "A proband seen in \u0130taly.\n", "GEOGRAPHIC_CASE_LINKAGE"),
              ("u.md", "pa\u017f\u017fword: abcdefgh12\n", "PASSWORD_ASSIGNMENT"),
              ("u.md", "\u017fource_scope: PRIVATE\n", "NON_PUBLIC_PROVENANCE")]
    return cases

# one planted example per Spanish, German and French form (privacy stage 4.2)
OTHER_LANGUAGE_FORMS = (
    ('maternal', 'madres'),
    ('maternal', 'maternos'),
    ('maternal', 'maternas'),
    ('maternal', 'maternel'),
    ('maternal', 'maternelle'),
    ('maternal', 'maternelles'),
    ('maternal', 'mamá'),
    ('maternal', 'mamás'),
    ('maternal', 'Mutter'),
    ('maternal', 'Mütter'),
    ('maternal', 'mütterlich'),
    ('maternal', 'mütterlichen'),
    ('maternal', 'mütterlicherseits'),
    ('maternal', 'maman'),
    ('maternal', 'mère'),
    ('maternal', 'mères'),
    ('paternal', 'padres'),
    ('paternal', 'paternos'),
    ('paternal', 'paternas'),
    ('paternal', 'paternel'),
    ('paternal', 'paternelle'),
    ('paternal', 'papá'),
    ('paternal', 'papás'),
    ('paternal', 'papa'),
    ('paternal', 'Vater'),
    ('paternal', 'Vaters'),
    ('paternal', 'Väter'),
    ('paternal', 'väterlich'),
    ('paternal', 'väterliche'),
    ('paternal', 'väterlicherseits'),
    ('paternal', 'père'),
    ('paternal', 'pères'),
    ('origin', 'origen parental'),
    ('origin', 'origine parentale'),
    ('origin', 'elterliche Herkunft'),
    ('origin', 'elterlichen Ursprungs'),
    ('person', 'probandos'),
    ('person', 'probanda'),
    ('person', 'Probanden'),
    ('person', 'Probandin'),
    ('person', 'paciente índice'),
    ('person', 'casos índice'),
    ('person', 'niña afectada'),
    ('person', 'paciente afectado'),
    ('person', 'individuos afectados'),
    ('person', 'nuestro paciente'),
    ('person', 'nuestra niña'),
    ('person', 'participante del estudio'),
    ('person', 'participantes en el estudio'),
    ('person', 'derivadas del paciente'),
    ('person', 'específico del paciente'),
    ('person', 'paciente individual'),
    ('person', 'Indexpatient'),
    ('person', 'Indexpatientin'),
    ('person', 'Indexfall'),
    ('person', 'betroffene Kind'),
    ('person', 'betroffenen Patienten'),
    ('person', 'betroffene Person'),
    ('person', 'unser Patient'),
    ('person', 'unsere Patientin'),
    ('person', 'unser Kind'),
    ('person', 'Studienteilnehmer'),
    ('person', 'Studienteilnehmerin'),
    ('person', 'patienteneigene'),
    ('person', 'patientenspezifische'),
    ('person', 'cas index'),
    ('person', 'patient index'),
    ('person', 'patiente index'),
    ('person', 'propositus'),
    ('person', 'le proposant'),
    ('person', 'la proposante'),
    ('person', 'enfant atteint'),
    ('person', 'patiente atteinte'),
    ('person', 'notre patient'),
    ('person', 'notre enfant'),
    ('person', "participant à l'étude"),
    ('person', 'dérivées du patient'),
    ('clinical', 'ácido folínico'),
    ('clinical', 'dieta cetogénica'),
    ('clinical', 'historia clínica'),
    ('clinical', 'régimen clínico'),
    ('clinical', 'células del paciente'),
    ('clinical', 'mg por kg'),
    ('clinical', 'Folinsäure'),
    ('clinical', 'ketogene Diät'),
    ('clinical', 'ketogenen Diät'),
    ('clinical', 'Lamotrigin'),
    ('clinical', 'Krankenakte'),
    ('clinical', 'Patientenakte'),
    ('clinical', 'Patientenzellen'),
    ('clinical', 'Fibroblasten des Patienten'),
    ('clinical', 'mg pro kg'),
    ('clinical', 'acide folinique'),
    ('clinical', 'régime cétogène'),
    ('clinical', 'dossier médical'),
    ('clinical', 'cellules du patient'),
    ('clinical', 'mg par kg'),
    ('geography', 'Italien'),
    ('geography', 'italienne'),
    ('geography', 'italienische'),
    ('geography', 'Italienerin'),
    ('geography', 'Italie'),
    ('linkage', 'heterocigoto compuesto'),
    ('linkage', 'heterocigosis compuesta'),
    ('linkage', 'doble heterocigosis'),
    ('linkage', 'bialélico'),
    ('linkage', 'bialélica'),
    ('linkage', 'en trans'),
    ('linkage', 'combinación alélica'),
    ('linkage', 'genotipo compuesto'),
    ('linkage', 'mismo paciente'),
    ('linkage', 'misma persona'),
    ('linkage', 'ambas variantes'),
    ('linkage', 'portadora de ambas'),
    ('linkage', 'coexisten'),
    ('linkage', 'coexistencia'),
    ('linkage', 'kombiniert heterozygot'),
    ('linkage', 'doppelt heterozygote'),
    ('linkage', 'compound-heterozygoten'),
    ('linkage', 'biallelische'),
    ('linkage', 'beide Varianten'),
    ('linkage', 'trägt beide'),
    ('linkage', 'derselbe Patient'),
    ('linkage', 'dieselbe Person'),
    ('linkage', 'Allelkombination'),
    ('linkage', 'hétérozygote composite'),
    ('linkage', 'hétérozygotie composite'),
    ('linkage', 'double hétérozygote'),
    ('linkage', 'biallélique'),
    ('linkage', 'combinaison allélique'),
    ('linkage', 'génotype composite'),
    ('linkage', 'les deux variants'),
    ('linkage', 'porte les deux'),
    ('linkage', 'le même patient'),
    ('linkage', 'la même personne'),
    ('linkage', 'porteur des deux'),
    ('linkage', 'porteuse des deux'),
)


def accepted_strings(pattern: str) -> set:
    """The strings a word pattern accepts: every branch and option; a repeat is taken at its least and once more."""
    try:
        parser = re._parser                                  # Python 3.11+
    except AttributeError:
        import sre_parse as parser

    def expand(items) -> set:
        out = {""}
        for op, value in items:
            name = str(op)
            if name == "LITERAL":
                part = {chr(value)}
            elif name == "IN":
                part = set()
                for kind, item in value:
                    if str(kind) == "LITERAL":
                        part.add(chr(item))
                    elif str(kind) == "RANGE":
                        part.add(chr(item[0]))
                    else:
                        part.add("1" if str(item).endswith("DIGIT") else "x")
            elif name == "BRANCH":
                part = set().union(*(expand(branch) for branch in value[1]))
            elif name == "SUBPATTERN":
                part = expand(value[-1])
            elif name in ("MAX_REPEAT", "MIN_REPEAT"):
                low, high, inner = value
                once = expand(inner)
                part = set()
                for count in {low, min(low + 1, high)}:
                    grown = {""}
                    for _ in range(count):
                        grown = {head + tail for head in grown for tail in once}
                    part |= grown
            elif name in ("CATEGORY", "ANY"):
                part = {"1" if str(value).endswith("DIGIT") else "x"}
            elif name in ("AT", "ASSERT", "ASSERT_NOT"):
                part = {""}
            else:
                raise AssertionError(f"pattern part not expanded: {name}")
            out = {head + tail for head in out for tail in part}
        return out

    return expand(parser.parse(pattern))


class GateTests(unittest.TestCase):
    def make_repo(self) -> Path:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        (root / "README.md").write_text("# Public project\n", encoding="utf-8")
        return root


    # The lowercase form of one private token is also an ordinary Italian word. The
    # scanner must block it inside a machine path and stay silent everywhere else; the
    # cases below are the ones a separator-anchored rule got wrong (Mirror F-1/F-2, 2026-08-26).
    def scan_text(self, name: str, text: str) -> set[str]:
        root = self.make_repo()
        (root / name).write_text(text, encoding="utf-8")
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        return {item.code for item in findings if item.severity == "BLOCK"}

    @staticmethod
    def homonym() -> str:
        return "".join(map(chr, (77, 97, 115, 115, 105, 109, 111))).lower()

    def test_a_case_linkage_block_names_the_person_word_and_never_the_term_it_was_paired_with(self) -> None:
        """ADV-695: the block names the person word (so a search word list can be trimmed by one noun, not by guesswork) and never the clinical or place term, which can be a dose or a country from a real sentence."""
        for text, person, forbidden in (("A proband and lamotrigine appear.\n", "proband", ("lamotrigine",)),
                                        ("A proband on 5 mg/kg.\n", "proband", ("5 mg",)),
                                        ("The index patient seen in Italy.\n", "patient", ("Italy",))):
            root = self.make_repo()
            (root / "c.md").write_text(text, encoding="utf-8")
            findings: list = []
            GATE.scan_privacy_and_secrets(root, findings)
            messages = [f.message for f in findings if f.severity == "BLOCK" and f.code in ("CLINICAL_CASE_LINKAGE", "GEOGRAPHIC_CASE_LINKAGE")]
            self.assertTrue(messages, text)
            for message in messages:
                tail = message.lower().partition("person word:")[2]
                self.assertIn(person, tail, message)
                for term in forbidden:
                    self.assertNotIn(term.lower(), message.lower())

    def test_search_guards_are_in_force(self) -> None:
        """A changed scan is searched in full, so a stale digest costs minutes and loses nothing. This says so."""
        self.assertEqual(
            GATE.scan_source_digest(), GATE.GUARDS_WRITTEN_FOR,
            "The privacy scan or its patterns changed, so its search guards are OFF (correct, slower). Re-read every "
            "guard against the changed pattern or finding, add a planted case, then set GUARDS_WRITTEN_FOR to the "
            "first value above.")

    def test_a_changed_scan_is_searched_in_full(self) -> None:
        """An alternative added to a pattern, with no literal in its guard, must still be found."""
        source = GATE_PATH.read_text(encoding="utf-8")
        needle = 'private_key = re.compile(r"-----BEGIN'
        self.assertEqual(source.count(needle), 1)
        root = self.make_repo()
        mutant = root.parent / (root.name + "_mutant.py")
        self.addCleanup(mutant.unlink, missing_ok=True)
        mutant.write_text(source.replace(needle, 'private_key = re.compile(r"QXZ-TEST-MARKER|-----BEGIN'), encoding="utf-8")
        spec = importlib.util.spec_from_file_location("public_release_gate_mutant", mutant)
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        self.addCleanup(sys.modules.pop, spec.name, None)
        spec.loader.exec_module(module)
        (root / "marker.md").write_text("contains QXZ-TEST-MARKER here\n", encoding="utf-8")
        findings = []
        module.scan_privacy_and_secrets(root, findings)
        self.assertIn("PRIVATE_KEY", {item.code for item in findings})

    def test_a_whole_word_negation_still_removes_the_person(self) -> None:
        a, b = "Q230P", "c.1057-2A>G"
        for text in ("No proband is described; " + a + " and " + b + " are worked examples.",
                     "The patient was removed; " + a + " and " + b + " are worked examples."):
            self.assertNotIn("REIDENTIFYING_VARIANT_COMBINATION", self.scan_text("w.md", text + "\n"), text)

    def test_known_limit_an_unrelated_negation_still_silences_the_variant_rule(self) -> None:
        """Records the limit, does not endorse it: whoever binds the negation to the person word turns this into assertIn."""
        a, b = "Q230P", "c.1057-2A>G"
        text = "The proband has " + a + " and " + b + "; no seizures that week.\n"
        self.assertNotIn("REIDENTIFYING_VARIANT_COMBINATION", self.scan_text("k.md", text))

    # Privacy stage 3. "Known" holds the letters of a negation: the old reading silenced the whole sentence.
    def severities(self, text: str, name: str = "s.md") -> set[tuple[str, str]]:
        root = self.make_repo()
        (root / name).write_text(text + "\n", encoding="utf-8")
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        return {(item.severity, item.code) for item in findings if "_CASE_" in item.code}

    def test_a_surfaced_cell_system_sentence_is_listed_for_review(self) -> None:
        for text in ("Known patient-derived lines were exposed to a ketogenic diet.",
                     "Known: patient-derived organoids, engineered knockout, KO and null controls, 5 mg/kg.",
                     "Known individual lines derivate dal paziente, 5 mg/kg."):
            self.assertEqual(self.severities(text), {("REVIEW", "CLINICAL_CASE_CELL_SYSTEM")}, text)
        self.assertEqual(self.severities("Known patient-derived lines from Italy."), {("REVIEW", "GEOGRAPHIC_CASE_CELL_SYSTEM")})

    def test_a_surfaced_cell_system_sentence_with_a_variant_or_a_person_still_blocks(self) -> None:
        details = ["c.140C>G", "p.Pro47Arg", "P47R", "Gln230Pro", "exons 6 to 8 deletion", "a biallelic loss", "a missense change",
                   "one allele", "the genotype", "a variant", "a mutation", "Q230P", "the reference genotype",
                   "a mutant line", "a mutated copy", "a carrier", "una linea mutante", "un portatore",
                   "a 3-year-old", "aged 4", "female", "a boy", "the family", "the mother", "the proband", "his line", "her line"]
        for detail in details:
            text = "Known patient-derived lines, " + detail + ", 5 mg/kg."
            self.assertIn(("BLOCK", "CLINICAL_CASE_LINKAGE"), self.severities(text), detail)
            self.assertNotIn(("REVIEW", "CLINICAL_CASE_CELL_SYSTEM"), self.severities(text), detail)

    def test_a_surfaced_sentence_is_review_when_a_study_is_named_and_block_when_not(self) -> None:
        text = "Known: the proband received 5 mg/kg."
        self.assertEqual(self.severities(text), {("BLOCK", "CLINICAL_CASE_LINKAGE")})
        self.assertEqual(self.severities("## PMID 12345678\n\n" + text), {("REVIEW", "CLINICAL_CASE_ATTRIBUTED")})
        self.assertEqual(self.severities("## PMID 12345678\n\n## Another section\n\n" + text), {("BLOCK", "CLINICAL_CASE_LINKAGE")})
        self.assertIn(("BLOCK", "CLINICAL_CASE_LINKAGE"), self.severities("## PMID 12345678\n\nQ230P.\n\n" + text))

    def test_stage_three_weakens_nothing_the_old_reading_already_blocked(self) -> None:
        for text in ("The patient-derived lines received 5 mg/kg.", "## PMID 12345678\n\nThe proband received 5 mg/kg."):
            self.assertEqual(self.severities(text), {("BLOCK", "CLINICAL_CASE_LINKAGE")}, text)
        self.assertEqual(self.severities("Linee note derivate dal paziente, 5 mg/kg."), {("BLOCK", "CLINICAL_CASE_LINKAGE")})
        self.assertEqual(self.severities("No proband is described; 5 mg/kg is a mouse dose."), set())

    # New word forms (ADV approval 2026-12-07). Every form is planted once; none of them raised anything before.
    def found(self, text: str, name: str = "f.md") -> set[tuple[str, str]]:
        root = self.make_repo()
        (root / name).write_text(text + "\n", encoding="utf-8")
        findings: list = []
        GATE.scan_privacy_and_secrets(root, findings)
        return {(item.severity, item.code) for item in findings}

    def each_form_blocks(self, forms: tuple, template: str, code: str) -> None:
        for form in forms:
            with self.subTest(form=form):
                self.assertIn(("BLOCK", code), self.found(template.format(form)))

    def test_added_person_forms_are_read(self) -> None:
        self.each_form_blocks(
            ("probands", "index patients", "individual patients", "index cases", "case subjects", "affected children",
             "affected individuals", "study participants", "i probandi", "i pazienti indice", "i casi indice", "i soggetti indice",
             "i bambini affetti", "le bambine affette", "gli individui affetti", "i soggetti affetti", "i pazienti affetti",
             "i partecipanti allo studio", "il nostro paziente", "la nostra bambina", "il piccolo paziente", "la piccola paziente"),
            "Data: {}, 5 mg/kg.", "CLINICAL_CASE_LINKAGE")

    def test_added_clinical_forms_are_read(self) -> None:
        self.each_form_blocks(
            ("folinic acid", "acido folinico", "lamotrigina", "dieta chetogenica", "ketogenic diets", "antiseizure titration",
             "anti-seizure titration", "titolazione", "medical record", "medical records", "clinical records", "cartella clinica",
             "regime clinico", "patient's cell", "patient's cells", "cellule del paziente", "fibroblasti del paziente", "10 mg per kg"),
            "A proband and {} appear.", "CLINICAL_CASE_LINKAGE")

    def test_added_geography_forms_are_read(self) -> None:
        self.each_form_blocks(("Italians", "italiano", "italiana", "italiani", "italiane"),
                              "A proband, {}.", "GEOGRAPHIC_CASE_LINKAGE")

    def test_added_parental_forms_are_read(self) -> None:
        maternal = ("materni", "materne", "madri", "mamma", "mum", "mums", "mum's", "mom", "moms", "mom's")
        paternal = ("paterni", "paterne", "padri", "papà", "dad", "dads", "dad's")
        self.each_form_blocks(maternal + paternal, "The {} Q230P call.", "PARENT_OF_ORIGIN_VARIANT_LINKAGE")
        self.each_form_blocks(maternal, "A {} change and a paternal change.", "PARENT_OF_ORIGIN_PAIRING")
        self.each_form_blocks(paternal, "A maternal change and a {} change.", "PARENT_OF_ORIGIN_PAIRING")

    def test_added_linkage_forms_are_read(self) -> None:
        self.each_form_blocks(
            ("in the same cases", "in the same individuals", "in the same patients", "in the same persons", "in a compound heterozygote",
             "in compound-heterozygotes", "as both variants", "which co-occur", "which cooccurs", "in lines carrying both",
             "as double heterozygous", "as double heterozygotes", "negli stessi casi", "negli stessi individui", "nelle stesse persone",
             "nei medesimi pazienti", "negli stessi soggetti", "nelle stesse bambine", "in doppia eterozigosi", "entrambe le varianti",
             "che coesistono", "portando entrambe"),
            "Q230P and c.1057-2A>G {}.", "REIDENTIFYING_VARIANT_COMBINATION")

    def test_a_report_identifier_written_with_a_separator_is_read(self) -> None:
        self.each_form_blocks(
            ("report n. NG-1234567", "referto n. NG-1234567", "Report no. NG-1234567", "referto numero NG-1234567",
             "report number NG-1234567", "codice referto: NG-1234567", "report #NG-1234567", "report ID: NG-1234567"),
            "{}", "REPORT_IDENTIFIER")

    def test_a_finding_from_an_added_form_is_review_only_with_a_study_and_no_reference_allele(self) -> None:
        study = "## PMID 12345678\n\n"
        for text, code, review in (
            ("A proband and folinic acid appear.", "CLINICAL_CASE_LINKAGE", "CLINICAL_CASE_ATTRIBUTED"),
            ("The probands received 5 mg/kg.", "CLINICAL_CASE_LINKAGE", "CLINICAL_CASE_ATTRIBUTED"),
            ("The proband, italiana.", "GEOGRAPHIC_CASE_LINKAGE", "GEOGRAPHIC_CASE_ATTRIBUTED"),
            ("A mum change and a dad change.", "PARENT_OF_ORIGIN_PAIRING", "PARENT_OF_ORIGIN_ATTRIBUTED"),
            ("Il referto n. NG-1234567.", "REPORT_IDENTIFIER", "REPORT_IDENTIFIER_ATTRIBUTED"),
        ):
            with self.subTest(text=text):
                self.assertEqual(self.found(text), {("BLOCK", code)})
                self.assertEqual(self.found(study + text), {("REVIEW", review)})
                self.assertIn(("BLOCK", code), self.found(study + text + "\n\nQ230P was typed."))
        # a cell system is not a way out for an added form: no study, so it blocks
        self.assertEqual(self.found("Known patient-derived lines, folinic acid."), {("BLOCK", "CLINICAL_CASE_LINKAGE")})

    def test_an_added_form_beside_a_variant_blocks_even_with_a_study(self) -> None:
        study = "## PMID 12345678\n\n"
        far = "\n\n" + "Another paragraph about the method. " * 40
        sentence = "The probands received 5 mg/kg."
        self.assertIn(("BLOCK", "CLINICAL_CASE_LINKAGE"), self.found(study + "Q230P." + far + "\n\n" + sentence))
        self.assertIn(("BLOCK", "CLINICAL_CASE_LINKAGE"), self.found(study + sentence + " The reference genotype class differs."))
        self.assertEqual(self.found(study + "The reference genotype class." + far + "\n\n" + sentence),
                         {("REVIEW", "CLINICAL_CASE_ATTRIBUTED")})
        self.assertIn(("BLOCK", "PARENT_OF_ORIGIN_VARIANT_LINKAGE"), self.found(study + "The dad Q230P call."))
        self.assertIn(("BLOCK", "REIDENTIFYING_VARIANT_COMBINATION"), self.found(study + "Q230P and c.1057-2A>G in the same patients."))

    def test_in_a_generated_page_the_study_and_the_allele_are_asked_locally(self) -> None:
        far, sentence = "<p>" + "a line about the method " * 60 + "</p>\n", "<p>The probands received 5 mg/kg.</p>\n"
        self.assertEqual(self.found("<p>PMID 12345678</p>\n" + sentence, "p.html"), {("REVIEW", "CLINICAL_CASE_ATTRIBUTED")})
        self.assertEqual(self.found("<p>PMID 12345678</p>\n" + far + sentence, "p.html"), {("BLOCK", "CLINICAL_CASE_LINKAGE")})
        self.assertEqual(self.found("<p>Q230P</p>\n" + far + "<p>PMID 12345678</p>\n" + sentence, "p.html"),
                         {("REVIEW", "CLINICAL_CASE_ATTRIBUTED")})
        self.assertIn(("BLOCK", "CLINICAL_CASE_LINKAGE"), self.found("<p>PMID 12345678 Q230P</p>\n" + sentence, "p.html"))

    def test_an_added_form_cannot_remove_or_soften_what_blocked_before(self) -> None:
        # the added word is a subject of the negation only in the widened pass, so it cannot silence the older one
        self.assertIn(("BLOCK", "PARENT_OF_ORIGIN_VARIANT_LINKAGE"),
                      self.found("The maternal Q230P call stands in the notebook from last spring. The dad was removed."))
        self.assertIn(("BLOCK", "CLINICAL_CASE_LINKAGE"),
                      self.found("## PMID 12345678\n\nThe proband and the probands received 5 mg/kg."))

    def rows(self, text: str, name: str = "note.md") -> list[tuple[str, str, int]]:
        root = self.make_repo()
        (root / name).write_text(text, encoding="utf-8")
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        return sorted((item.severity, item.code, item.line) for item in findings)

    def test_an_encoded_allele_is_read(self) -> None:
        combination = ("BLOCK", "REIDENTIFYING_VARIANT_COMBINATION")
        splice = "c.1057-2A>G"
        forms = [html.escape(splice), "c.1057-2A&#62;G", "c.1057-2A&#x3E;G", r"c.1057-2A\u003eG", r"c.1057-2A\>G",
                 "c.1057\u20112A>G", "c.1057\u00ad-2A>G", "c.\u00a01057-2A>G", r"c.1057\u20112A\u003eG",
                 html.escape(r"c.1057-2A\>G")]
        for form in forms:
            for name in ("note.md", "page.html", "data.json"):
                with self.subTest(form=form, name=name):
                    self.assertIn(combination, self.found(f"Q230P and {form} are in trans.", name))

    def test_a_phrase_broken_over_lines_or_by_a_hard_space_is_read(self) -> None:
        combination = ("BLOCK", "REIDENTIFYING_VARIANT_COMBINATION")
        for gap in ("\n", "  \n   ", "\n> ", "&nbsp;", "\u00a0", r"\n"):
            with self.subTest(gap=repr(gap)):
                self.assertIn(combination, self.found(f"Q230P and c.1057-2A>G sit in{gap}trans."))
                self.assertIn(("BLOCK", "CLINICAL_CASE_LINKAGE"), self.found(f"The index{gap}case received 5 mg/kg."))

    def test_the_second_reading_reports_the_line_of_the_file_and_adds_no_copy(self) -> None:
        text = "Intro.\n\nSecond paragraph\nQ230P and c.1057-2A&gt;G are\nin trans.\n"
        self.assertEqual([("BLOCK", "REIDENTIFYING_VARIANT_COMBINATION", 5)], self.rows(text))
        plain = "Q230P and c.1057-2A>G are in trans.\n"
        self.assertEqual([("BLOCK", "REIDENTIFYING_VARIANT_COMBINATION", 1)], self.rows(plain))
        self.assertEqual([("BLOCK", "REIDENTIFYING_VARIANT_COMBINATION", 1)], self.rows(plain.replace(" are ", "  are\u00a0")))

    def test_the_second_reading_keeps_records_paragraphs_and_headings_apart(self) -> None:
        record = '{"t": "The maternal side."}\n{"t": "Q230P was assayed."}\n'
        self.assertEqual([], self.rows(record, "ledger.jsonl"))
        self.assertEqual([], self.rows("A maternal factor.\n\nA paternal factor.\n"))
        self.assertEqual([], self.rows("A maternal factor.\n  \nA paternal factor.\n"))
        headed = "## PMID 12345678\n\nOne.\n## Another entry\n\nThe maternal and the\npaternal side.\n"
        self.assertIn("PARENT_OF_ORIGIN_PAIRING", {code for _, code, _ in self.rows(headed)})

    def test_what_only_the_second_reading_shows_is_review_with_a_study_and_no_reference_allele(self) -> None:
        wrapped = "## PMID 12345678\n\nThe index\ncase received 5 mg/kg.\n"
        self.assertEqual([("REVIEW", "CLINICAL_CASE_ATTRIBUTED", 3)], self.rows(wrapped))
        self.assertEqual([("BLOCK", "CLINICAL_CASE_LINKAGE", 3)], self.rows(wrapped.replace("PMID 12345678", "Notes")))
        self.assertIn(("BLOCK", "CLINICAL_CASE_LINKAGE", 3), self.rows(wrapped.replace("mg/kg.", "mg/kg and had Q230P.")))

    def test_spanish_german_and_french_forms_are_read(self) -> None:
        sentences = {
            "maternal": ("The {} change and the paternal change.", "PARENT_OF_ORIGIN_PAIRING"),
            "paternal": ("The maternal change and the {} change.", "PARENT_OF_ORIGIN_PAIRING"),
            "origin": ("Q230P, {}.", "PARENT_OF_ORIGIN_VARIANT_LINKAGE"),
            "person": ("{} received 5 mg/kg.", "CLINICAL_CASE_LINKAGE"),
            "clinical": ("The proband: {}.", "CLINICAL_CASE_LINKAGE"),
            "geography": ("The proband, {}.", "GEOGRAPHIC_CASE_LINKAGE"),
            "linkage": ("Q230P c.1057-2A>G {}.", "REIDENTIFYING_VARIANT_COMBINATION"),
        }
        self.assertEqual({group for group, _ in OTHER_LANGUAGE_FORMS}, set(sentences))
        for group, form in OTHER_LANGUAGE_FORMS:
            sentence, code = sentences[group]
            with self.subTest(group=group, form=form):
                self.assertIn(("BLOCK", code), self.found(sentence.format(form)))
                self.assertIn(("BLOCK", code), self.found(sentence.format(form.upper())))

    def test_spanish_german_and_french_report_reassembly_and_reference_phrases(self) -> None:
        for text in ("informe NG12345", "Befund Nr. NG12345", "Bericht NG-12345", "rapport n° NG12345", "compte rendu NG12345"):
            with self.subTest(text=text):
                self.assertIn(("BLOCK", "REPORT_IDENTIFIER"), self.found(text))
        for closing in ("Estas dos variantes estan en trans.", "Diese beiden Varianten liegen in trans.",
                        "Ces deux variants sont en trans.", "Zusammen sind die Allele biallelisch."):
            with self.subTest(closing=closing):
                self.assertIn(("BLOCK", "REIDENTIFYING_VARIANT_COMBINATION"),
                              self.found("First Q230P.\n\nThen c.1057-2A>G.\n\n" + closing))
        for phrase in ("genotipo de referencia", "Referenzgenotyp", "génotype de référence"):
            with self.subTest(phrase=phrase):
                self.assertIn(("BLOCK", "PARENT_OF_ORIGIN_REFERENCE_GENOTYPE"), self.found("The maternal side of the " + phrase + "."))

    def listed(self, text: str, name: str = "note.md") -> set:
        return {(severity, code) for severity, code, _ in self.rows(text, name) if code.startswith("DESCRIBED_INDIVIDUAL")}

    def test_a_described_individual_beside_a_reference_allele_is_listed(self) -> None:
        review = {("REVIEW", "DESCRIBED_INDIVIDUAL_NEAR_ALLELE")}
        words = ("son", "daughter", "sister", "siblings", "twins", "boy", "girl", "baby", "toddler", "newborn", "child",
                 "figlia", "fratello", "bambina", "hija", "hermano", "niño", "Tochter", "Bruder", "Kind", "KIND", "fille", "frère",
                 "enfant", "she", "his", "Her", "3-year-old", "two-year-old", "18 months old", "aged 4", "di 3 anni", "de 5 años")
        for word in words:
            with self.subTest(word=word):
                self.assertEqual(review, self.listed(f"Then {word} and Q230P."))
                self.assertEqual(review, self.listed(f"Then {word} and c.1057-2A&gt;G.", "page.html"))

    def test_the_described_individual_list_stays_quiet_on_models_groups_and_distance(self) -> None:
        for text in ("Q230P in 8-week-old mice.", "A kind of Q230P assay.", "Children in published cohorts and Q230P.",
                     "The His residue near Q230P.", "HE reviewed the Q230P record.", "A girl, with no variant named.",
                     "A girl." + " x" * 200 + " Q230P."):
            with self.subTest(text=text[:40]):
                self.assertEqual(set(), self.listed(text))
        self.assertEqual(set(), self.listed('{"t": "A girl."}\n{"t": "Q230P."}\n', "ledger.jsonl"))

    def test_the_described_individual_list_is_one_line_per_file_and_never_blocks(self) -> None:
        text = "## PMID 12345678\n\nA girl with Q230P.\n\nHer brother, Q230P.\n"
        self.assertEqual([("REVIEW", "DESCRIBED_INDIVIDUAL_ATTRIBUTED", 3)],
                         [row for row in self.rows(text) if row[1].startswith("DESCRIBED")])
        mixed = "A girl with Q230P." + "\n\n" + "x " * 600 + "\n\nPMID 12345678: a boy with Q230P.\n"
        self.assertEqual({("REVIEW", "DESCRIBED_INDIVIDUAL_NEAR_ALLELE"), ("REVIEW", "DESCRIBED_INDIVIDUAL_ATTRIBUTED")},
                         self.listed(mixed))

    def test_every_string_an_added_pattern_accepts_holds_a_guard_string(self) -> None:
        """A guard string missing for one inflection silences it without a sound (2026-12-07: a German form was lost so)."""
        missing = []
        for group, literals, pattern in GATE.OTHER_LANGUAGES:
            wanted = literals.split("|")
            missing += [(group, word) for word in accepted_strings(pattern) if not any(item in word.lower() for item in wanted)]
        for name in ("NEW_PERSON_FORMS", "NEW_CLINICAL_FORMS", "NEW_GEOGRAPHY_FORMS", "NEW_MATERNAL_FORMS",
                     "NEW_PATERNAL_FORMS", "NEW_LINKAGE_FORMS"):
            missing += [(name, word) for word in accepted_strings(getattr(GATE, name))
                        if not any(item in word.lower() for item in GATE.NEW_FORM_LITERALS)]
        self.assertEqual([], sorted(missing))

    def test_the_cdna_name_of_the_missense_allele_is_the_allele(self) -> None:
        splice = "c.1057-2A>G"
        for name in ("c.689A>C", "C. 689 a > c", "c.689A&gt;C"):
            with self.subTest(name=name):
                self.assertIn(("BLOCK", "REIDENTIFYING_VARIANT_COMBINATION"), self.found(f"{name} and {splice} are in trans."))
                self.assertIn(("BLOCK", "REIDENTIFYING_VARIANT_COMBINATION"),
                              self.found(f"First {name}.\n\nThen {splice}.\n\nThese two variants are in trans."))
                self.assertIn(("BLOCK", "REIDENTIFYING_VARIANT_COMBINATION"), self.found(f"The proband: {name}, {splice}."))
                self.assertIn(("BLOCK", "PARENT_OF_ORIGIN_VARIANT_LINKAGE"), self.found(f"The maternal {name}."))
                self.assertIn(("REVIEW", "DESCRIBED_INDIVIDUAL_NEAR_ALLELE"), self.found(f"A girl with {name}."))
        for other in ("c.689A>G", "c.1689A>C", "c.689C>A", "689 samples"):
            with self.subTest(other=other):
                self.assertEqual(set(), self.found(f"The maternal {other}."))

    def test_the_first_character_check_changes_no_match(self) -> None:
        """Speed only (2026-12-07): each quick pattern must find, in every string it accepts, what it finds without the check."""
        check = re.compile(r"\(\?=\[(?:\\.|[^\]\\])*\]\)")
        patterns = [part for words in (GATE.OLDER, GATE.WIDENED) for part in words if isinstance(part, re.Pattern)]
        patterns += [GATE.ANY_NEW_FORM, GATE.CROSS_PARAGRAPH_PAIRING, GATE.REFERENCE_GENOTYPE, GATE.DESCRIBED_INDIVIDUAL]
        for pattern in patterns:
            self.assertRegex(pattern.pattern, check, "a big search runs without its check")
            plain = re.compile(check.sub("", pattern.pattern, count=1))
            for word in accepted_strings(plain.pattern):
                for text in (f" {word} ", word.upper(), f"({word.capitalize()}) and {word}"):
                    with self.subTest(text=text):
                        self.assertEqual([m.span() for m in plain.finditer(text)], [m.span() for m in pattern.finditer(text)])

    def test_the_privacy_shares_hold_every_file_once_and_are_balanced_by_size(self) -> None:
        root = self.make_repo()
        for number, size in enumerate((9000, 10, 10, 8000, 10, 10, 7000, 10)):
            (root / f"f{number}.md").write_text("x" * size, encoding="utf-8")
        files = list(GATE.iter_privacy_files(root))
        shares = GATE.privacy_shares(files, 3)
        self.assertEqual(sorted(files), sorted(path for share in shares for path in share))
        big = [sum(path.stat().st_size >= 7000 for path in share) for share in shares]
        self.assertEqual([1, 1, 1], big)

    def test_the_described_individual_line_names_every_allele_and_word_line(self) -> None:
        def message(text: str) -> str:
            root = self.make_repo()
            (root / "note.md").write_text(text, encoding="utf-8")
            findings = []
            GATE.scan_privacy_and_secrets(root, findings)
            return next(f.message for f in findings if f.code.startswith("DESCRIBED_INDIVIDUAL"))

        self.assertIn("Also line(s) 3.", message("Q230P was assayed.\n\nA girl came.\n"))
        many = "".join(f"A girl, Q230P ({n}).\n\n" for n in range(12))
        self.assertIn("Also line(s) " + ", ".join(str(1 + 2 * n) for n in range(1, 12)) + ".", message(many))

    def test_person_words_and_ages_in_four_more_languages(self) -> None:
        review = ("REVIEW", "DESCRIBED_INDIVIDUAL_NEAR_ALLELE")
        listed = ("La ragazza", "Il bimbo", "La nostra piccola", "Ha venti mesi", "Ha 7 anni", "Di tre anni",
                  "El muchacho", "La pequeña", "Tiene quince meses", "De cuatro años",
                  "Ein Kleinkind", "Der Schüler", "DIE SCHÜLERIN", "DER JUNGE", "Der Jugendliche", "Neun Monate alt", "6 Jahre alt",
                  "Ein dreijähriges", "La gamine", "L'écolier", "Une tout-petite", "De 5 ans", "A onze mois")
        for words in listed:
            with self.subTest(words=words):
                self.assertIn(review, self.found(f"{words}: Q230P."))
        for words in ("Un piccolo studio", "Das junge Gewebe", "5 Wochen alte Mäuse", "La petite molécule", "Pochi anni fa",
                      "Zwei Jahre später"):
            with self.subTest(words=words):
                self.assertEqual(set(), self.found(f"{words}: Q230P."))

    def test_both_alleles_beside_a_described_individual_block(self) -> None:
        block = ("BLOCK", "ALLELE_PAIR_BESIDE_DESCRIBED_INDIVIDUAL")
        pair = "The panel lists Q230P. It also lists c.1057-2A>G."
        for words in ("A girl was seen.", "Her scan was normal.", "A 4-year-old was assessed.", "Una bambina fu vista.",
                      "Un muchacho fue visto.", "Ein Kleinkind kam.", "Une écolière est venue."):
            with self.subTest(words=words):
                self.assertIn(block, self.found(f"{words} {pair}"))
                self.assertIn(block, self.found(f"{pair} {words}"))
        for words in ("Sister clones were made.", "Newborn mice were used.", "Daughter cells were counted.",
                      "Con un seguimiento de 2 años.", "Eine zweijährige Studie.", "Baby hamster cells were used.",
                      "A published group was counted."):
            with self.subTest(words=words):
                self.assertNotIn(block, self.found(f"{words} {pair}"))
        for words in ("Her son was tested.", "They have a son.", "They have a son with seizures.", "The couple's son came.",
                      "He was seen."):
            with self.subTest(words=words):
                self.assertIn(block, self.found(f"{words} {pair}"))
        for words in ("Estas variantes son raras.", "No son frecuentes.", "Chaque allele a son identifiant.",
                      "The splicing factor SON was not tested.", "The SON protein was measured.", "He contado las filas."):
            with self.subTest(words=words):
                self.assertNotIn(block, self.found(f"{words} {pair}"))
        self.assertNotIn(block, self.found("A girl was seen. The panel lists Q230P."))
        self.assertNotIn(block, self.found(f"A girl was seen. {'Filler words. ' * 40}{pair}"))
        for name, text, expected in (("one.tsv", f"A girl.\t{pair}\n", True), ("two.tsv", "A girl, Q230P.\nc.1057-2A>G\n", False)):
            with self.subTest(file=name):
                root = self.make_repo()
                (root / name).write_text(text, encoding="utf-8")
                findings = []
                GATE.scan_privacy_and_secrets(root, findings)
                self.assertEqual(expected, block in {(f.severity, f.code) for f in findings})

    def test_cell_and_animal_wording_does_not_block_in_five_languages(self) -> None:
        block = ("BLOCK", "ALLELE_PAIR_BESIDE_DESCRIBED_INDIVIDUAL")
        pair = "Q230P, c.1057-2A>G."
        for words in ("Le linee sorelle:", "Cellule figlie:", "Due colture gemelle:", "Las líneas hermanas:", "Células hijas:",
                      "Les lignées sœurs:", "Les cellules filles:", "Neugeborene Ratten:", "Schwester-Klone:", "Sister lines:"):
            with self.subTest(words=words):
                self.assertNotIn(block, self.found(f"{words} {pair}"))
        for words in ("La sorella fu vista:", "Su hermano llegó:", "Les deux sœurs:", "Ein Neugeborenes kam:",
                      "Le cellule della bambina:"):
            with self.subTest(words=words):
                self.assertIn(block, self.found(f"{words} {pair}"))

    def test_a_quoted_child_word_is_a_word_not_a_parent(self) -> None:
        block, review = ("BLOCK", "PARENT_OF_ORIGIN_VARIANT_LINKAGE"), ("REVIEW", "QUOTED_PARENT_WORD_NEAR_ALLELE")
        for text in ('The word list holds "mum"; variant Q230P.', "Elenco delle parole: «mamma». Variante Q230P.",
                     "Mot relevé : « maman ». Variant Q230P.", "Palabra anotada: “mamá”. Variante Q230P.",
                     "Erstes Wort: „Mama“. Variante Q230P."):
            with self.subTest(text=text):
                found = self.found(text)
                self.assertNotIn(block, found)
                self.assertIn(review, found)
        for text in ('The "mum" carries Q230P.', "Mum said the word: Q230P.", 'A word from mum: "yes". Q230P.'):
            with self.subTest(text=text):
                self.assertIn(block, self.found(text))

    def test_a_single_patient_beside_an_allele_is_listed_and_never_blocks(self) -> None:
        listed = ("REVIEW", "SINGLE_PATIENT_NEAR_ALLELE")
        for words in ("One patient had", "La paziente aveva", "Un paciente tenía", "Eine Patientin hatte", "La patiente avait"):
            with self.subTest(words=words):
                self.assertIn(listed, self.found(f"{words} Q230P."))
        for words in ("Six patients had", "Patient-derived lines had", "The patient fibroblasts had", "The patient registry lists",
                      "No patient had", "Patient 5 had", "The patient allele is"):
            with self.subTest(words=words):
                self.assertNotIn(listed, self.found(f"{words} Q230P."))
        self.assertNotIn(listed, self.found(f"One patient. {'Filler words. ' * 40}Q230P."))
        self.assertEqual({"REVIEW"}, {severity for severity, code in self.found("One patient had Q230P.") if code == listed[1]})

    def test_a_number_with_an_age_unit_beside_an_allele_is_listed(self) -> None:
        listed = ("REVIEW", "AGE_NEAR_ALLELE")
        for words in ("Diciotto mesi,", "Con 4 años,", "5 ans,", "Von 9 Monaten,", "Sieben Jahre,"):
            with self.subTest(words=words):
                self.assertIn(listed, self.found(f"{words} Q230P."))
        for words in ("Two years,", "Molti anni fa,", "Nach Jahren,", "5 Wochen,"):
            with self.subTest(words=words):
                self.assertNotIn(listed, self.found(f"{words} Q230P."))

    def test_more_person_words_beside_an_allele_are_listed_only(self) -> None:
        listed = ("REVIEW", "PERSON_WORD_NEAR_ALLELE")
        for words in ("The little one", "Ce gosse", "La demoiselle", "Le petit,", "El chaval", "Der Kleine,", "Ein Bube",
                      "Die Jungen", "Seine Mama", "Pt. 3,"):
            with self.subTest(words=words):
                self.assertIn(listed, self.found(f"{words} Q230P."))
        for words in ("La petite molécule", "Eine kleine Gruppe", "A little more,", "The junge form"):
            with self.subTest(words=words):
                self.assertNotIn(listed, self.found(f"{words} Q230P."))

    def test_the_combination_block_says_how_to_reword(self) -> None:
        pair = "Q230P and c.1057-2A>G"
        for text in (f"Patient-derived organoids with {pair} were studied.", f"{pair} are in trans.",
                     "First Q230P.\n\nThen c.1057-2A>G.\n\nThese two variants are in trans."):
            with self.subTest(text=text):
                root = self.make_repo()
                (root / "note.md").write_text(text, encoding="utf-8")
                findings = []
                GATE.scan_privacy_and_secrets(root, findings)
                messages = [f.message for f in findings if f.code == "REIDENTIFYING_VARIANT_COMBINATION"]
                self.assertTrue(messages and all("patient-derived cell models of the genotype class" in m for m in messages), messages)
        self.assertEqual(set(), self.found("Patient-derived cell models of the genotype class were studied."))

    def test_every_alternative_behind_a_search_guard_is_still_reached(self) -> None:
        """The privacy scan skips a search when a file holds none of the literals a match needs (speed, 2026-11-25).
        One planted positive per alternative: a guard that forgets one would lose its finding without a sound."""
        for name, text, code in planted_cases():
            with self.subTest(name=name, text=text[:80], code=code):
                root = self.make_repo()
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_text(text, encoding="utf-8")
                findings = []
                GATE.scan_privacy_and_secrets(root, findings)
                self.assertIn(code, {item.code for item in findings})

    def test_jsonl_is_scanned_like_json(self) -> None:
        """`.jsonl` was absent from TEXT_SUFFIXES while `.json` was present, so every
        line-oriented ledger in the tree was never opened and could raise no finding."""
        token = "".join(map(chr, (66, 105, 109, 98, 97)))
        self.assertIn("DIRECT_IDENTIFIER",
                      self.scan_text("ledger.jsonl", '{"note": "' + token + '"}\n'))

    def test_lowercase_identifier_in_tracked_path_blocks(self) -> None:
        self.assertIn("DIRECT_IDENTIFIER", self.scan_text(
            "note.md", "| Worktree | `/Users/" + self.homonym() + "/Desktop/legend-public` |\n"))

    def test_lowercase_identifier_in_path_inside_jsonl_blocks(self) -> None:
        self.assertIn("DIRECT_IDENTIFIER", self.scan_text(
            "state.jsonl", '{"path": "/Users/' + self.homonym() + '/Desktop/x"}\n'))

    def test_lowercase_homonym_still_does_not_block_in_jsonl(self) -> None:
        self.assertNotIn("DIRECT_IDENTIFIER", self.scan_text(
            "ledger.jsonl", '{"note": "al ' + self.homonym() + ' Tier 3"}\n'))

    def test_italian_slash_pair_is_not_a_path(self) -> None:
        """F-1: `minimo/<token>` is a superlative pair, not a path segment. It has no path
        root, so the root-anchored rule never reads it — no special case is written."""
        self.assertNotIn("DIRECT_IDENTIFIER", self.scan_text(
            "prose.md", "Il valore minimo/" + self.homonym() + " del parametro.\n"))
        self.assertNotIn("DIRECT_IDENTIFIER", self.scan_text(
            "prose.jsonl", '{"nota": "range minimo/' + self.homonym() + ' ammesso"}\n'))

    def test_path_ending_a_line_mid_file_blocks(self) -> None:
        """F-2: this scanner reads whole files; a path that ends a LINE is the commonest
        emission form and must count, not only a path at the end of the file."""
        self.assertIn("DIRECT_IDENTIFIER", self.scan_text(
            "log.md", "The home directory is /Users/" + self.homonym() + "\nnext line\n"))

    def test_path_terminated_by_prose_punctuation_blocks(self) -> None:
        """F-3: sentence period, markdown bold, colon and angle bracket all end a path
        run, because the run ends at whitespace or a quote rather than at a listed character."""
        for text in (
            "It lives under /Users/" + self.homonym() + ".\n",
            "Root is **/Users/" + self.homonym() + "**\n",
            "/Users/" + self.homonym() + ": permission denied\n",
            "<file:///Users/" + self.homonym() + ">\n",
            "moves inside `~/.legend/lineage/AIR-DI-X-" + self.homonym() + "/`\n",
        ):
            with self.subTest(text=text):
                self.assertIn("DIRECT_IDENTIFIER", self.scan_text("form.md", text))

    def test_a_path_followed_by_list_punctuation_and_the_homonym_is_two_runs(self) -> None:
        """A CSV field, a table cell or a parenthesis after a path must not glue the
        homonym onto the path run (blind review of this repair, 2026-09-08)."""
        for name, text in (
            ("cells.csv", "/home/legend," + self.homonym() + "\n"),
            ("table.md", "|/home/legend|" + self.homonym() + "|3|\n"),
            ("prose.md", "(vedi /home/legend)(" + self.homonym() + ")\n"),
        ):
            with self.subTest(text=text):
                self.assertNotIn("DIRECT_IDENTIFIER", self.scan_text(name, text))

    def test_jsonl_parental_variant_windows_do_not_cross_records(self) -> None:
        text = '{"a": "maternal transmission reported"}\n{"b": "carries Q230P"}\n'
        self.assertNotIn("PARENT_OF_ORIGIN_VARIANT_LINKAGE", self.scan_text("r.jsonl", text))
        one = '{"a": "maternal transmission of Q230P reported"}\n'
        self.assertIn("PARENT_OF_ORIGIN_VARIANT_LINKAGE", self.scan_text("r.jsonl", one))

    def test_jsonl_person_context_window_still_reaches_neighbouring_records(self) -> None:
        """A person noun in one record and the two variants in the next two must still be
        caught: the person-context window is file-wide on purpose (blind review R-1)."""
        text = ('{"a": "the proband is described here"}\n'
                '{"b": "carries Q230P"}\n'
                '{"c": "and c.1057-2A>G"}\n')
        root = self.make_repo()
        (root / "r.jsonl").write_text(text, encoding="utf-8")
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        self.assertIn("REIDENTIFYING_VARIANT_COMBINATION", {item.code for item in findings})

    def test_identifier_inside_a_content_address_fragment_does_not_block(self) -> None:
        """Candidate identifiers are `RPC-` + 12 hex characters; a three-letter private
        token sat inside three of them by chance and every one was a false BLOCK."""
        token = "".join(map(chr, (98, 101, 97)))
        self.assertNotIn("DIRECT_IDENTIFIER", self.scan_text(
            "export.jsonl", '{"candidate_id": "RPC-' + token + '596753ac3"}\n'))
        # below fragment length the skip does not apply: ten hex characters block
        self.assertIn("DIRECT_IDENTIFIER", self.scan_text(
            "short.jsonl", '{"candidate_id": "RPC-' + token + '5967531"}\n'))

    def test_identifier_inside_a_canonical_uuid_does_not_block_but_beside_one_it_does(self) -> None:
        """IT8: the hex-letter private token sat inside DailyMed set-ids and Signature Commons
        entity ids (8-4-4-4-12 hex), whose groups are shorter than the 12-hex carve-out. Only a
        match CONTAINED in a canonical UUID is skipped; every neighbour of a UUID still blocks."""
        token = "".join(map(chr, (98, 101, 97)))
        name = "".join(map(chr, (77, 97, 115, 115, 105, 109, 111)))
        inside = f"1a0c3{token}-c87b-4d25-bb44-5f0174da6b34"
        uuid = "1a0c3a7f-c87b-4d25-bb44-5f0174da6b34"
        # positive: the token is part of the UUID, in any group and in any case
        self.assertNotIn("DIRECT_IDENTIFIER", self.scan_text("a.tsv", f"DailyMed:setid={inside}; PubMed:1\n"))
        self.assertNotIn("DIRECT_IDENTIFIER", self.scan_text(
            "b.json", '{"g": "f2a04fef-' + f"9{token}-4217-89e0-5c45cc7d8a08" + '"}\n'))
        self.assertNotIn("DIRECT_IDENTIFIER", self.scan_text("c.md", f"id {inside.upper()} end\n"))
        # mutations: the same token OUTSIDE the span still blocks
        for text in (f"{uuid} {token}\n",            # beside a UUID, space
                     f"{uuid}-{token}\n",            # glued after it with a hyphen
                     f"{token}-{uuid}\n",            # glued before it with a hyphen
                     f"{uuid}, {token}, {uuid}\n",   # between two UUIDs
                     f"1{token}1-c87b-4d25-bb44-5f0174da6b34\n",  # first group is 5 hex: not a UUID
                     f"1a0c3{token}-c87b-4d25-bb44-5f0174da6b3\n",  # last group is 11 hex: not a UUID
                     f"{inside}-{token}\n"):          # a UUID containing it AND the token again
            self.assertIn("DIRECT_IDENTIFIER", self.scan_text("m.md", text), text)
        # a real identifier next to a UUID that is itself clean must still block
        self.assertIn("DIRECT_IDENTIFIER", self.scan_text("n.md", f"{uuid} {name}\n"))
        self.assertIn("DIRECT_IDENTIFIER", self.scan_text("o.md", f"{inside} {name}\n"))

    def test_privacy_scan_reads_html_js_css_patch_diff_cff_example_but_not_gz(self) -> None:
        """IT9: the blind spot measured in IT8. Each added suffix is read by the privacy scan; the
        existing rules fire on it unchanged; a compressed file stays outside by decision."""
        name = "".join(map(chr, (77, 97, 115, 115, 105, 109, 111)))
        for suffix in (".html", ".js", ".css", ".patch", ".diff", ".cff", ".example"):
            self.assertIn("DIRECT_IDENTIFIER", self.scan_text("f" + suffix, f"x {name} y\n"), suffix)
            self.assertIn("EMAIL_ADDRESS", self.scan_text("g" + suffix, "write to real.person@clinic.org\n"), suffix)
            self.assertIn("REIDENTIFYING_VARIANT_COMBINATION", self.scan_text(
                "h" + suffix, "compound heterozygous Q230P and c.1057-2A>G\n"), suffix)
        root = self.make_repo()
        import gzip
        (root / "z.json.gz").write_bytes(gzip.compress(f"x {name} y".encode()))
        findings: list = []
        GATE.scan_privacy_and_secrets(root, findings)
        self.assertEqual([], [f for f in findings if f.severity == "BLOCK"])

    def test_one_line_page_is_judged_in_windows_not_as_one_block(self) -> None:
        """A page that embeds its data as one very long line must not turn a linkage word anywhere
        and both alleles anywhere into a linked genotype; near each other they still block."""
        filler = " lorem ipsum" * 400                      # about 4,800 characters
        far = "biallelic" + filler + " Q230P" + filler + " c.1057-2A>G"
        self.assertNotIn("REIDENTIFYING_VARIANT_COMBINATION", self.scan_text("p.html", far))
        near = filler + " same patient: Q230P with c.1057-2A>G" + filler
        self.assertIn("REIDENTIFYING_VARIANT_COMBINATION", self.scan_text("q.html", near))
        # the same far text in a markdown file keeps its old whole-paragraph behaviour
        self.assertIn("REIDENTIFYING_VARIANT_COMBINATION", self.scan_text("r.md", far))
        # a window boundary does not hide a link: slide the near pair across many offsets
        for pad in range(0, 1400, 97):
            text = "x" * pad + " biallelic Q230P c.1057-2A>G " + "y" * 3000
            self.assertIn("REIDENTIFYING_VARIANT_COMBINATION", self.scan_text("s.html", text), pad)

    @staticmethod
    def graph_page(first: str, second: str, gap: int, lead: int = 0, extra_notes: int = 0) -> str:
        """A page whose data is one embedded graph (the shape of the atlas): two neighbouring records `gap` characters
        apart, `lead` characters of unrelated text before them, and `extra_notes` more unrelated nodes ahead of both."""
        nodes = {f"x{i}": {"label": "lorem ipsum " * 20} for i in range(extra_notes)}
        nodes["a1"] = {"label": "a" * lead + " " + first}
        nodes["a2"] = {"label": "b" * gap + " " + second}
        nodes["tail"] = {"label": "lorem ipsum " * 300}                # the page is one paragraph longer than 1,400 characters, as the atlas is
        graph = json.dumps({"nodes": nodes, "edges": [["a1", "a2", "related"]], "meta": {"n": 2}}, separators=(",", ":"))
        return '<html><body><script id="graph-data" type="application/json">' + graph + "</script><script>run()</script></body></html>\n"

    def test_the_verdict_on_an_embedded_graph_does_not_move_with_what_precedes_it(self) -> None:
        """ADV 2026-12-14, B1+B2. Two unrelated neighbouring records 1,090 characters apart used to be caught for some
        page offsets and not for others, so any edit earlier in the page flipped the build. Now: not caught at any offset
        (records are judged one by one), while a pair within 700 characters is caught at every offset."""
        apart = {GATE_CODE for lead in range(0, 1500, 111) for GATE_CODE in
                 self.scan_text("far.html", self.graph_page("biallelic ledger entry", "Q230P and c.1057-2A>G", 1090, lead, lead % 5))}
        self.assertNotIn("REIDENTIFYING_VARIANT_COMBINATION", apart)
        for lead in range(0, 1500, 111):
            near = self.scan_text("near.html", self.graph_page("biallelic ledger entry", "Q230P and c.1057-2A>G", 300, lead, lead % 5))
            self.assertIn("REIDENTIFYING_VARIANT_COMBINATION", near, lead)
        # the same two records with one earlier note dropped or added give the same verdict
        for notes in range(0, 12):
            verdicts = {"REIDENTIFYING_VARIANT_COMBINATION" in self.scan_text("c.html", self.graph_page("biallelic ledger entry", "Q230P and c.1057-2A>G", 1090, 0, notes))}
            self.assertEqual(verdicts, {False}, notes)

    def test_a_link_inside_one_long_record_is_caught_at_any_distance(self) -> None:
        filler = "x" * 3000
        page = self.graph_page("biallelic " + filler + " Q230P " + filler + " c.1057-2A>G", "unrelated", 50)
        self.assertIn("REIDENTIFYING_VARIANT_COMBINATION", self.scan_text("long.html", page))
        # the same three parts spread over three different records stay unlinked
        nodes = {"a": {"label": "biallelic"}, "b": {"label": filler + "Q230P"}, "c": {"label": filler + "c.1057-2A>G"}}
        spread = '<script id="graph-data" type="application/json">' + json.dumps({"nodes": nodes, "edges": []}, separators=(",", ":")) + "</script>\n"
        self.assertNotIn("REIDENTIFYING_VARIANT_COMBINATION", self.scan_text("spread.html", spread))

    def test_a_graph_that_does_not_parse_keeps_the_fixed_windows(self) -> None:
        self.assertIsNone(GATE.graph_records("<p>no graph</p>"))
        self.assertIsNone(GATE.graph_records('<script id="graph-data" type="application/json">{"nodes":{"a":</script>'))
        self.assertIsNone(GATE.graph_records('<script id="graph-data" type="application/json">[1,2]</script>'))
        good = '<script id="graph-data" type="application/json">{"nodes":{"a":{"k":1},"b":{"k":2}},"edges":[[1,2]]}</script>'
        self.assertEqual(len(GATE.graph_records(good)), 3)
        broken = self.graph_page("biallelic", "Q230P c.1057-2A>G", 50).replace('"edges"', '"edges" 7')
        self.assertIsNone(GATE.graph_records(broken))
        self.assertIn("REIDENTIFYING_VARIANT_COMBINATION", self.scan_text("broken.html", broken))      # near, still caught by the windows
        filler = " lorem ipsum" * 400
        self.assertNotIn("REIDENTIFYING_VARIANT_COMBINATION", self.scan_text("far.html", "<x>biallelic" + filler + " Q230P" + filler + " c.1057-2A>G"))

    def test_a_long_paragraph_without_a_graph_catches_what_lies_within_700_characters_and_nothing_between_701_and_1400(self) -> None:
        for lead in range(0, 1500, 211):
            text = "z" * lead + " biallelic " + "y" * 200 + " Q230P and c.1057-2A>G " + "w" * 3000
            self.assertIn("REIDENTIFYING_VARIANT_COMBINATION", self.scan_text("n.html", text), lead)
            wide = "z" * lead + " biallelic " + "y" * 1000 + " Q230P and c.1057-2A>G " + "w" * 3000
            self.assertNotIn("REIDENTIFYING_VARIANT_COMBINATION", self.scan_text("w.html", wide), lead)
        short = " biallelic " + "y" * 1000 + " Q230P and c.1057-2A>G \n"          # a short paragraph is still judged whole
        self.assertIn("REIDENTIFYING_VARIANT_COMBINATION", self.scan_text("s.html", short))

    def test_added_suffixes_do_not_widen_the_link_or_corpus_checks(self) -> None:
        root = self.make_repo()
        (root / "a.html").write_text("[x](missing.md)\n", encoding="utf-8")
        self.assertNotIn("a.html", [f.path for f in GATE.run_checks(root)] if hasattr(GATE, "run_checks") else [])
        self.assertNotIn(".html", GATE.TEXT_SUFFIXES)

    def messages(self, name: str, text: str) -> list[str]:
        root = self.make_repo()
        (root / name).write_text(text, encoding="utf-8")
        findings: list = []
        GATE.scan_privacy_and_secrets(root, findings)
        return [item.message for item in findings if item.severity == "BLOCK"]

    def test_a_truncated_digest_still_blocks_and_the_block_carries_the_convention(self) -> None:
        """The 2026-09-28 decision, pinned: the threshold is NOT lowered for abbreviations.

        An 8-hex abbreviation of a digest is below the carve-out, so a private token inside one
        blocks — as it did for two agents on the same day. What changed is only the message: the
        block now names the convention (write the full 64-hex digest) at the point the author
        meets it. A test that only checked the hint would pass on a gate that had stopped
        blocking, so the block is asserted first.
        """
        token = "".join(map(chr, (98, 101, 97)))
        text = f"digest {token}1eef25 recorded\n"
        self.assertIn("DIRECT_IDENTIFIER", self.scan_text("record.md", text))
        self.assertTrue(any("full 64-hex digest" in message
                            for message in self.messages("record.md", text)),
                        "a block inside a short hex run must carry the digest convention")

    def test_an_identifier_in_ordinary_prose_carries_no_digest_hint(self) -> None:
        """The hint must not become boilerplate on every identifier block."""
        token = "".join(map(chr, (98, 101, 97)))
        text = f"the note mentions {token} plainly\n"
        self.assertIn("DIRECT_IDENTIFIER", self.scan_text("prose.md", text))
        self.assertFalse(any("full 64-hex digest" in message
                             for message in self.messages("prose.md", text)))

    def test_the_hint_pattern_never_exempts_a_finding(self) -> None:
        """Structural, because this is the property a privacy control cannot get wrong.

        The short-run pattern exists for a MESSAGE. If it were ever added to the exemption
        spans, 1013 tokens measured on this repository (2026-09-28) would stop being examined.
        The scanner's source is asserted directly: the short spans are computed, and the line
        that computes them must not feed `digest_spans`.
        """
        source = Path(GATE.__file__).read_text(encoding="utf-8")
        body = source.split("def scan_privacy_and_secrets")[1]
        self.assertIn("short_spans = [m.span() for m in short_hex_fragment.finditer(text)]", body)
        self.assertNotIn("digest_spans += [m.span() for m in short_hex_fragment", body)
        for line in body.splitlines():
            if "short_hex_fragment" in line and "short_spans" not in line:
                self.assertNotIn("digest_spans", line, line)

    def test_jsonl_parental_rules_are_scoped_to_one_record(self) -> None:
        """A maternal word in one record and a paternal word in another are two records,
        not one pairing; and the reference-genotype safeguard reads the record, not the file."""
        text = (
            '{"pmid": "39416860", "note": "maternal allele reported"}\n'
            '{"pmid": "39416860", "note": "the reference genotype carries Q230P"}\n'
            '{"pmid": "39416860", "note": "paternal allele reported"}\n'
        )
        root = self.make_repo()
        (root / "records.jsonl").write_text(text, encoding="utf-8")
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        self.assertNotIn("PARENT_OF_ORIGIN_PAIRING", {item.code for item in findings})
        one_record = '{"pmid": "39416860", "note": "mother and father traces, Q230P"}\n'
        (root / "records.jsonl").write_text(one_record, encoding="utf-8")
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        self.assertIn("PARENT_OF_ORIGIN_PAIRING", {item.code for item in findings})

    def test_published_author_name_in_a_corpus_seed_is_review_not_block(self) -> None:
        """A PubMed author sharing a given name with a private identifier is reported under
        its own code and never silently; the same token outside the name field still blocks."""
        token = "".join(map(chr, (77, 97, 115, 115, 105, 109, 111)))
        root = self.make_repo()
        seed = root / "disease-models" / "x" / "registries"
        seed.mkdir(parents=True)
        (seed / "corpus_seed_pubmed_20260806.jsonl").write_text(
            '{"authors": [{"fore_name": "' + token + '", "last_name": "Rossi"}]}\n',
            encoding="utf-8",
        )
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        codes = {(item.code, item.severity) for item in findings}
        self.assertIn(("PUBLIC_BIBLIOGRAPHIC_AUTHOR", "REVIEW"), codes)
        self.assertNotIn(("DIRECT_IDENTIFIER", "BLOCK"), codes)
        (seed / "corpus_seed_pubmed_20260806.jsonl").write_text(
            '{"authors": [{"fore_name": "A", "note": "' + token + '"}]}\n', encoding="utf-8")
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        self.assertIn(("DIRECT_IDENTIFIER", "BLOCK"),
                      {(item.code, item.severity) for item in findings})
    def test_direct_identifier_blocks(self) -> None:
        root = self.make_repo()
        (root / "note.md").write_text("Bim" + "ba", encoding="utf-8")
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        self.assertIn("DIRECT_IDENTIFIER", {item.code for item in findings})

    def test_detector_sources_do_not_embed_sensitive_vocabulary(self) -> None:
        sensitive_codepoints = (
            (66, 101, 97),
            (66, 101, 97, 116, 114, 105, 99, 101),
            (66, 105, 109, 98, 97),
            (77, 97, 115, 115, 105, 109, 111),
            (66, 101, 114, 103, 97, 109, 111),
        )
        sources = [
            GATE_PATH,
            GATE_PATH.with_name("independent_privacy_scan.py"),
        ]
        leaks = []
        for path in sources:
            lowered = path.read_text(encoding="utf-8").lower()
            for codepoints in sensitive_codepoints:
                token = "".join(map(chr, codepoints)).lower()
                if token in lowered:
                    leaks.append(f"{path.name}: sensitive detector token embedded")
        self.assertFalse(leaks, "\n".join(leaks))

    def test_common_lowercase_homonym_does_not_block(self) -> None:
        root = self.make_repo()
        (root / "note.md").write_text(
            "Use the massimo available context.", encoding="utf-8"
        )
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        self.assertNotIn(
            "DIRECT_IDENTIFIER", {item.code for item in findings}
        )

    def test_identifier_like_substring_inside_sha256_does_not_block(self) -> None:
        root = self.make_repo()
        digest = "".join((
            "6f", "83", "e1", "2f", "4e", "c4", "d6", "45", "4b", "ea", "02", "50",
            "b7", "5b", "41", "1c", "1f", "70", "06", "26", "4d", "63", "90", "30",
            "e1", "3e", "6e", "89", "90", "8e", "f5", "ed",
        ))
        (root / "note.md").write_text(
            f"sha256: {digest}",
            encoding="utf-8",
        )
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        self.assertNotIn("DIRECT_IDENTIFIER", {item.code for item in findings})

    def test_uppercase_identifier_inside_compound_token_blocks(self) -> None:
        root = self.make_repo()
        sensitive = "".join(map(chr, (66, 101, 97))).upper()
        (root / "note.md").write_text(
            f"MODE: {sensitive}_PRIORITY_MATRIX", encoding="utf-8"
        )
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        self.assertIn(
            "DIRECT_IDENTIFIER", {item.code for item in findings}
        )

    def test_case_linkage_blocks(self) -> None:
        root = self.make_repo()
        (root / "note.md").write_text(
            "The proband has maternal c.1057-2A>G and paternal Q230P.",
            encoding="utf-8",
        )
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        codes = {item.code for item in findings}
        self.assertIn("REIDENTIFYING_VARIANT_COMBINATION", codes)
        self.assertIn("PARENT_OF_ORIGIN_LINKAGE", codes)
        self.assertIn("PARENT_OF_ORIGIN_VARIANT_LINKAGE", codes)

    def test_parent_origin_variant_blocks_without_person_noun(self) -> None:
        root = self.make_repo()
        (root / "note.md").write_text(
            "The maternally inherited allele was c.1057−2A>G.",
            encoding="utf-8",
        )
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        self.assertIn(
            "PARENT_OF_ORIGIN_VARIANT_LINKAGE",
            {item.code for item in findings},
        )

    def test_italian_parent_origin_after_exact_variants_blocks(self) -> None:
        root = self.make_repo()
        (root / "note.md").write_text(
            "Genotipo compound eterozigote: c.1057-2A>G, materno, "
            "e Q230P, paterno.",
            encoding="utf-8",
        )
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        codes = {item.code for item in findings}
        self.assertIn("PARENT_OF_ORIGIN_VARIANT_LINKAGE", codes)
        self.assertIn("REIDENTIFYING_VARIANT_COMBINATION", codes)

    def test_unrelated_negation_does_not_suppress_parent_origin(self) -> None:
        root = self.make_repo()
        (root / "note.md").write_text(
            'Not "find a stabilizer": the compound het has maternal '
            "c.1057-2A>G and paternal Q230P.",
            encoding="utf-8",
        )
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        codes = {item.code for item in findings}
        self.assertIn("PARENT_OF_ORIGIN_VARIANT_LINKAGE", codes)
        self.assertIn("REIDENTIFYING_VARIANT_COMBINATION", codes)

    def test_parent_origin_reference_genotype_blocks_without_variant(self) -> None:
        root = self.make_repo()
        (root / "note.md").write_text(
            "The maternal side of the reference genotype is splice-related.",
            encoding="utf-8",
        )
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        self.assertIn(
            "PARENT_OF_ORIGIN_REFERENCE_GENOTYPE",
            {item.code for item in findings},
        )

    def test_parent_origin_sides_pairing_blocks_without_exact_variants(self) -> None:
        root = self.make_repo()
        (root / "note.md").write_text(
            "A bypass would avoid both maternal splicing and paternal "
            "misfolding.",
            encoding="utf-8",
        )
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        self.assertIn(
            "PARENT_OF_ORIGIN_PAIRING",
            {item.code for item in findings},
        )

    def _codes(self, root: Path) -> set[str]:
        findings: list = []
        GATE.scan_privacy_and_secrets(root, findings)
        return {item.code for item in findings}

    def test_pairing_attributed_to_a_published_study_is_reviewed_not_blocked(self) -> None:
        """🔴 The net's population is every paragraph naming both parents; its target is the
        private individual. A repository built on trio literature lives in the complement."""
        root = self.make_repo()
        (root / "note.md").write_text(
            "## FT-099\n**Paper:** PMID 39416860 — a published case report\n\n"
            "Both parents were heterozygous; the maternal allele was wild type for the "
            "second gene, which is what makes that allele paternal.\n",
            encoding="utf-8")
        codes = self._codes(root)
        self.assertIn("PARENT_OF_ORIGIN_ATTRIBUTED", codes)
        self.assertNotIn("PARENT_OF_ORIGIN_PAIRING", codes)

    def test_the_suppression_is_reported_and_not_silent(self) -> None:
        """A privacy exemption nobody can see in the output stops being reviewed."""
        root = self.make_repo()
        (root / "note.md").write_text(
            "## FT-099\n**Paper:** PMID 39416860\n\n"
            "maternal and paternal alleles both measured\n", encoding="utf-8")
        findings: list = []
        GATE.scan_privacy_and_secrets(root, findings)
        reviewed = [item for item in findings if item.code == "PARENT_OF_ORIGIN_ATTRIBUTED"]
        self.assertEqual(len(reviewed), 1)
        self.assertEqual(reviewed[0].severity, "REVIEW")

    def test_pairing_with_no_published_study_still_blocks(self) -> None:
        """The net is narrowed, not removed."""
        root = self.make_repo()
        (root / "note.md").write_text(
            "A bypass would avoid both maternal splicing and paternal misfolding.",
            encoding="utf-8")
        self.assertIn("PARENT_OF_ORIGIN_PAIRING", self._codes(root))

    def test_attribution_cannot_release_the_reference_genotype(self) -> None:
        """🔴 The safeguard that makes the narrowing safe: citing a paper must never be a way
        to publish the private individual's parents."""
        for marker in ("p.(Gln230Pro)", "c.1057-2 A>G", "the reference genotype"):
            with self.subTest(marker=marker):
                root = self.make_repo()
                (root / "note.md").write_text(
                    "## FT-099\n**Paper:** PMID 39416860\n\n"
                    f"maternal and paternal transmission of {marker} was recorded\n",
                    encoding="utf-8")
                codes = self._codes(root)
                self.assertIn("PARENT_OF_ORIGIN_PAIRING", codes)
                self.assertNotIn("PARENT_OF_ORIGIN_ATTRIBUTED", codes)

    def test_a_reference_variant_in_the_heading_still_blocks(self) -> None:
        """🔴 The fifth case, and the one that separates a safeguard from something that looks
        like one.

        The first version evaluated attribution on the WIDE window and the safeguard on the
        narrow block, so a heading naming `Q230P` widened what could suspend the rule without
        widening the rule's protection. A safeguard must be at least as wide as whatever can
        suspend it. Found by trying the neighbour of the declared test rather than the test.
        """
        root = self.make_repo()
        (root / "note.md").write_text(
            "## FT-099 p.(Gln230Pro) — PMID 39416860\n\n"
            "maternal and paternal transmission was recorded\n", encoding="utf-8")
        codes = self._codes(root)
        self.assertIn("PARENT_OF_ORIGIN_PAIRING", codes)
        self.assertNotIn("PARENT_OF_ORIGIN_ATTRIBUTED", codes)

    def test_the_bare_parental_nouns_are_detected(self) -> None:
        """The sentence the 2026-08-10 deferral recorded as producing no finding at all.

        `mother'?s` matched *mother's* and *mothers* but not bare *mother*, while the Italian
        half of the same pattern accepted bare *madre*. The net caught `madre` and missed
        `mother`, which nobody designed.
        """
        for sentence in (
            "The mother is heterozygous and the father carries the missense.",
            "La madre e il padre sono stati sequenziati.",
            "Both mothers and fathers were genotyped.",
        ):
            with self.subTest(sentence=sentence):
                root = self.make_repo()
                (root / "note.md").write_text(sentence, encoding="utf-8")
                self.assertIn("PARENT_OF_ORIGIN_PAIRING", self._codes(root))

    def test_the_widening_changes_no_verdict_on_this_corpus(self) -> None:
        """🔴 A privacy net is widened before it is needed or not at all.

        Measured over exactly the surface the gate walks: 20 bare-noun occurrences in 3
        files — 8 in this gate's own patterns (exempt), 11 in a manifest the narrow net
        already flags, 1 in the heading "The mother rule", a metaphor with no paternal word
        to pair with. So the widening is installed while it is free, not after a trio paper
        arrives and makes it a change of verdict someone has to argue about.
        """
        root = self.make_repo()
        (root / "skill.md").write_text("## The mother rule\n\nAlways read the details.\n",
                                       encoding="utf-8")
        self.assertEqual(self._codes(root), set())

    def test_the_escape_hatch_is_never_wider_than_the_net(self) -> None:
        """🔴 The defect underneath the missing word, and the reason for one vocabulary.

        `parent_origin_is_explicitly_negated` SUPPRESSES these rules, and its subject list
        was written separately from the detector's. It accepted bare *mother* and *father*;
        the detector did not. A suppression clause that recognises more parental language
        than the net it opens is a hole waiting for the detector to catch up.

        The table below is written by hand rather than derived from the constants: a list
        generated from the pattern it checks would agree with itself no matter what the
        pattern said.
        """
        forms = (
            "mother", "mothers", "mother's", "maternal", "maternally", "madre", "materna",
            "father", "fathers", "father's", "paternal", "paternally", "padre", "paterna",
            "parent-of-origin", "parent of origin",
        )
        for form in forms:
            with self.subTest(form=form):
                self.assertTrue(
                    GATE.PARENT_ORIGIN.search(f"the {form} allele"),
                    f"the negation clause treats {form!r} as parental; the detector must too")
                self.assertTrue(
                    GATE.parent_origin_is_explicitly_negated(f"the {form} link was removed"),
                    f"{form!r} is detected but cannot be explicitly decoupled")

    def test_a_json_record_is_scoped_to_the_file_and_that_is_deliberate(self) -> None:
        """🔴 JSON has no blank lines, so `semantic_blocks` yields a manifest WHOLE and every
        block-scoped rule silently becomes file-scoped — measured at 19 680 characters on
        `PMID39416860.json`. For a per-paper record the file is the record, so the attribution
        window says so instead of depending on where a formatter put its newlines."""
        text = '{\n "pmid": "39416860",\n "note": "maternal and paternal"\n}\n'
        window = GATE.attribution_window(text, 0, text, "x/PMID39416860.json")
        self.assertEqual(window, text)

    def test_a_markdown_window_reaches_back_to_its_heading_and_no_further(self) -> None:
        text = ("## FT-001\n**Paper:** PMID 11111111\n\nfirst para\n\n"
                "## FT-002\n\nmaternal and paternal here\n")
        offset = text.index("maternal")
        window = GATE.attribution_window(text, offset, "maternal and paternal here", "q.md")
        self.assertIn("FT-002", window)
        self.assertNotIn("PMID 11111111", window)

    def test_compound_genotype_blocks_without_proband_word(self) -> None:
        root = self.make_repo()
        (root / "note.md").write_text(
            "The biallelic genotype comprised p.(Gln230Pro) and "
            "c.1057–2 A>G in trans.",
            encoding="utf-8",
        )
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        self.assertIn(
            "REIDENTIFYING_VARIANT_COMBINATION",
            {item.code for item in findings},
        )

    def test_cross_paragraph_compound_summary_blocks(self) -> None:
        root = self.make_repo()
        (root / "note.md").write_text(
            "Worked example one: Q230P is a folding defect.\n\n"
            "Worked example two: c.1057-2A>G is a splice defect.\n\n"
            "Together these two variants illustrate one "
            "compound-heterozygous genotype.\n",
            encoding="utf-8",
        )
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        self.assertIn(
            "REIDENTIFYING_VARIANT_COMBINATION",
            {item.code for item in findings},
        )

    def test_affected_individual_carrying_both_variants_blocks(self) -> None:
        root = self.make_repo()
        (root / "note.md").write_text(
            "The affected individual carried both Q230P and c.1057-2A>G.",
            encoding="utf-8",
        )
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        self.assertIn(
            "REIDENTIFYING_VARIANT_COMBINATION",
            {item.code for item in findings},
        )

    def test_explicitly_decoupled_parent_origin_policy_passes(self) -> None:
        root = self.make_repo()
        (root / "note.md").write_text(
            "Q230P is a public disease example; parent-of-origin has been "
            "removed and decoupled from every variant.",
            encoding="utf-8",
        )
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        self.assertNotIn(
            "PARENT_OF_ORIGIN_VARIANT_LINKAGE",
            {item.code for item in findings},
        )

    def test_explicit_privacy_exclusion_is_not_case_linkage(self) -> None:
        root = self.make_repo()
        (root / "note.md").write_text(
            "All individual-linking material has been removed: no identified "
            "person, no clinical regimen, no parent-of-origin, no institution. "
            "Q230P is a disease-level worked example.",
            encoding="utf-8",
        )
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        codes = {item.code for item in findings}
        self.assertNotIn("CLINICAL_CASE_LINKAGE", codes)
        self.assertNotIn("GEOGRAPHIC_CASE_LINKAGE", codes)
        self.assertNotIn("PARENT_OF_ORIGIN_LINKAGE", codes)

    def test_broken_relative_link_blocks(self) -> None:
        root = self.make_repo()
        (root / "README.md").write_text("[missing](missing.md)\n", encoding="utf-8")
        findings = []
        GATE.scan_links(root, findings)
        self.assertIn("BROKEN_MARKDOWN_LINK", {item.code for item in findings})

    def test_batch_commit_snapshot_directory_is_not_scanned(self) -> None:
        """Obeying the BATCH_COMMIT backup phase must not fail the gate.

        Phase 3 of the protocol requires a snapshot of the canonical files under `backup/`
        before any canonical write. The copies keep the originals' relative links, which no
        longer resolve from the snapshot's depth — so scanning them turned the mandatory
        backup into a BLOCK. A gate that punishes the backup teaches sessions to skip it.
        """
        root = self.make_repo()
        snapshot = root / "backup" / "snap_20260726_1600" / "registries"
        snapshot.mkdir(parents=True)
        (snapshot / "working_model_current.md").write_text(
            "[narrative view](../disease_model.md)\n", encoding="utf-8"
        )
        findings = []
        GATE.scan_links(root, findings)
        self.assertEqual([], [item.code for item in findings])

    def test_secret_blocks(self) -> None:
        root = self.make_repo()
        (root / "config.txt").write_text(
            "OPENAI_API_KEY=" + "sk-" + ("a" * 32),
            encoding="utf-8",
        )
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        self.assertIn("OPENAI_KEY", {item.code for item in findings})

    def test_real_email_blocks_but_placeholders_pass(self) -> None:
        root = self.make_repo()
        (root / "contacts.md").write_text(
            "Contact researcher@real-lab.org.\n"
            "Example: your-email@example.com or gate@example.invalid.\n",
            encoding="utf-8",
        )
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        email_findings = [
            item for item in findings if item.code == "EMAIL_ADDRESS"
        ]
        self.assertEqual(1, len(email_findings))
        self.assertEqual(1, email_findings[0].line)

    def test_nested_disease_data_requires_provenance(self) -> None:
        root = self.make_repo()
        asset = root / "disease-models" / "wwox" / "analysis" / "data"
        asset.mkdir(parents=True)
        (asset / "result.csv").write_text("x\n1\n", encoding="utf-8")
        (root / "DATA_SOURCES.md").write_text(
            "# Data sources\nNo declared assets.\n", encoding="utf-8"
        )
        findings = []
        GATE.scan_provenance(root, findings)
        self.assertIn(
            "UNDECLARED_DATA_ASSET", {item.code for item in findings}
        )

    def test_nested_disease_data_matches_declared_scope(self) -> None:
        root = self.make_repo()
        asset = root / "disease-models" / "wwox" / "analysis" / "data"
        asset.mkdir(parents=True)
        (asset / "result.csv").write_text("x\n1\n", encoding="utf-8")
        (root / "DATA_SOURCES.md").write_text(
            "# Data sources\n`analysis/data/*.csv`\n", encoding="utf-8"
        )
        findings = []
        GATE.scan_provenance(root, findings)
        self.assertNotIn(
            "UNDECLARED_DATA_ASSET", {item.code for item in findings}
        )

    def test_public_variants_without_person_link_do_not_trigger_combo(self) -> None:
        root = self.make_repo()
        (root / "examples.md").write_text(
            "Q230P is a public worked example.\n"
            "c.1057-2A>G is independently discussed as a splice example.\n",
            encoding="utf-8",
        )
        findings = []
        GATE.scan_privacy_and_secrets(root, findings)
        self.assertNotIn(
            "REIDENTIFYING_VARIANT_COMBINATION",
            {item.code for item in findings},
        )

    def test_clean_git_archive_executes_gate(self) -> None:
        root = self.make_repo()
        (root / "scripts").mkdir()
        shutil.copy2(GATE_PATH, root / "scripts" / "public_release_gate.py")
        (root / "DATA_SOURCES.md").write_text(
            "# Data sources\nNo shipped data assets.\n", encoding="utf-8"
        )
        (root / "THIRD_PARTY_NOTICES.md").write_text(
            "# Third-party notices\nNone.\n", encoding="utf-8"
        )
        (root / "_external_repos").mkdir()
        (root / "_external_repos" / "MANIFEST.md").write_text(
            "# External repositories\nNone vendored.\n", encoding="utf-8"
        )
        workflow = root / ".github" / "workflows"
        workflow.mkdir(parents=True)
        (workflow / "public-release-gate.yml").write_text(
            "name: test\n", encoding="utf-8"
        )
        commands = [
            ["git", "init", "-q"],
            ["git", "config", "user.email", "gate@example.invalid"],
            ["git", "config", "user.name", "Release Gate Test"],
            ["git", "add", "."],
            ["git", "commit", "-qm", "fixture"],
        ]
        for command in commands:
            subprocess.run(command, cwd=root, check=True)
        findings = []
        GATE.run_clean_clone(root, findings, None)
        self.assertNotIn(
            "CLEAN_CLONE_GATE_FAILED",
            {item.code for item in findings},
            msg="\n".join(item.message for item in findings),
        )


class ConcentrationCheckTests(unittest.TestCase):
    """No dose or concentration figure in what the Pages publication prints: REVIEW only (ADV 2026-12-07)."""

    DATA = "disease-models/wwox/research/drug_repurposing"

    def test_every_probe_of_the_figure_pattern(self) -> None:
        # the fifteen probes with a figure; four of the ADV-568 probes were missed by its one-off scans
        for probe in ("5 µM", "10-20 nM", "5 uM", "3 micromolar", "2 mg/kg", "50 ng/ml", "5 percent solution", "five micromolar", "5 mM",
                      "5 micromolare", "2 mg/chilo", "5 microgrammi", "cinque micromolare", "0,5 µM", "10 milligrammi per chilo",
                      "0.1% DMSO", "20 mg/dl", "3 mmol/L"):
            with self.subTest(probe=probe):
                self.assertTrue(GATE.CONCENTRATION_FIGURE.search("The assay used " + probe + " in the dish."))
        for other in ("5 percent of slices", "3 patients", "10 min", "5 mm long", "40 µm sections", "12 months", "low micromolar potency",
                      "2 of 7 probes", "five cultures", "10 programmes"):
            with self.subTest(other=other):
                self.assertFalse(GATE.CONCENTRATION_FIGURE.search("The assay used " + other + " in the dish."))
        for word in ("low micromolar", "concentrazione micromolare", "sub-nanomolar"):
            self.assertTrue(GATE.CONCENTRATION_WORD.search(word), word)

    def tree(self, files: dict) -> Path:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        for name, text in files.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return root

    def found(self, root: Path) -> list:
        findings: list = []
        GATE.scan_public_concentrations(root, findings)
        return [(f.severity, f.code, f.path, f.line) for f in findings]

    def test_the_published_surfaces_are_listed_for_review_and_nothing_else(self) -> None:
        package, report = self.DATA + "/view/shareable_package/index.html", self.DATA + "/view/research_reports/x.json"
        root = self.tree({package: '<svg d="M 4 5 M 6"></svg>\n<p>bath at 5 µM</p>\n', report: '{"a": "10 mg/kg"}\n',
                          self.DATA + "/dossier.md": "5 µM stays in a research record.\n"})
        self.assertEqual(sorted(self.found(root)), [("REVIEW", "CONCENTRATION_FIGURE", report, 1),
                                                    ("REVIEW", "CONCENTRATION_FIGURE", package, 2)])

    def test_the_built_card_section_is_checked_and_a_failing_builder_is_said(self) -> None:
        register = self.DATA + "/continuous_compounds/README.md"
        card = ('def render(dr, pdf_reports):\n    return \'<section><article class="ca-card" id="analysis-x"><p>at 5 µM</p></article>'
                '</section>\'\n')
        root = self.tree({register: "# register\n", GATE.ANALYSES_RENDERER: card})
        findings: list = []
        GATE.scan_public_concentrations(root, findings)
        self.assertEqual([(f.severity, f.code, f.path) for f in findings], [("REVIEW", "CONCENTRATION_FIGURE", register)])
        self.assertIn("card x", findings[0].message)
        (root / GATE.ANALYSES_RENDERER).write_text("def render(dr, pdf_reports):\n    raise ValueError\n", encoding="utf-8")
        self.assertEqual(self.found(root), [("REVIEW", "CONCENTRATION_CHECK_INCOMPLETE", register, 0)])
        self.assertEqual(list(root.rglob("*.pyc")), [])


class DrugExposureFigureTests(unittest.TestCase):
    """2026-12-17 (ADV, DRUG-EXPOSURE-FIGURES): a dose, a regimen or a drug plasma/brain level on a generated page is listed for review;
    in-vitro potency, assay conditions, endogenous values and typographically quoted source text are not."""

    DATA = "disease-models/wwox/research/drug_repurposing"

    def test_the_strings_removed_by_the_cleanup_are_found(self) -> None:
        for text in ("Total plasma 17 to 106 uM at about 50 mg/kg/day and free brain 0.2 to 1 uM",
                     "US prescription label: peak plasma 218 ug/mL (about 1.3 mM)", "titrate to serum lithium 0.8 to 1.2 mEq/L",
                     "a total plasma Cmax of 44.0 ng/mL in the neonatal mouse", "the plasma peak was about 300 micromolar at 5 minutes",
                     "against a labelled human plasma range of about 280 to 700 uM", "at the single 10 mg/kg i.v. dose reported",
                     "the printed dose of 100 mg/kg i.p. is flagged", "a dose of 5 mg per day", "20 mg twice daily", "30 mg intravenously"):
            with self.subTest(text=text):
                self.assertTrue(GATE.drug_exposure_hits(text), text)

    def test_potency_assay_endogenous_and_quoted_text_are_left_out(self) -> None:
        for text in ("persistent-current IC50 about 0.6 mM in stably transfected cells", "at the labelled peak plasma level (figure not repeated here) the "
                     "in-vitro HDAC1/2/8 IC50s (64-93 uM) are exceeded", "the lactate range of 2.4 to 3.3 mmol/L in one individual",
                     "Homocysteine fell by about half (mean 345 to 179 micromolar)", "no detergent named, 5 percent DMSO", "oocytes, -40 mV, 100 uM glutamate plus 50 uM glycine",
                     "mice of 24 to 30 grams", "a review puts LDH-effective concentrations at 42 to 500 uM, above total plasma levels at effective doses",
                     "the label says “plasma 17 to 106 uM at 50 mg/kg/day” and nothing else", "the dose is not repeated here", "ten patients"):
            with self.subTest(text=text):
                self.assertEqual(GATE.drug_exposure_hits(text), [], text)

    def test_the_generated_pages_are_listed_for_review_only(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            page, other = root / self.DATA / "view/index.en.html", root / self.DATA / "dossier.md"
            page.parent.mkdir(parents=True)
            page.write_text("<p>ok</p>\n<p>at 10 mg/kg i.v. in mice, plasma 5 uM</p>\n", encoding="utf-8")
            other.write_text("10 mg/kg stays in a research record.\n", encoding="utf-8")
            findings: list = []
            GATE.scan_public_concentrations(root, findings)
            found = [(f.severity, f.code, f.path, f.line) for f in findings if f.code == "DRUG_DOSE_OR_LEVEL_FIGURE"]
            self.assertEqual(found, [("REVIEW", "DRUG_DOSE_OR_LEVEL_FIGURE", self.DATA + "/view/index.en.html", 2)])


class UnpublishableExemptionTests(unittest.TestCase):
    """The scan exemption must key on publishability, not on directory name.

    A gitignored *and* untracked file cannot reach a published clone, so scanning
    it only produces noise about deliberately private material. The moment the
    same file is force-added it becomes publishable, and the gate must see it
    again. A directory allowlist cannot express that distinction — it exempts the
    dangerous case along with the safe one.
    """

    def make_git_repo(self) -> Path:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        (root / "README.md").write_text("# Public project\n", encoding="utf-8")
        (root / ".gitignore").write_text("grants/\n", encoding="utf-8")
        for command in (
            ["git", "init", "-q"],
            ["git", "config", "user.email", "gate@example.invalid"],
            ["git", "config", "user.name", "Release Gate Test"],
            ["git", "add", "README.md", ".gitignore"],
            ["git", "commit", "-qm", "fixture"],
        ):
            subprocess.run(command, cwd=root, check=True)
        return root

    def write_sensitive_dossier(self, root: Path) -> Path:
        dossier = root / "grants" / "call" / "answers.md"
        dossier.parent.mkdir(parents=True)
        dossier.write_text(
            "Primary contact: someone@example.org\n", encoding="utf-8"
        )
        return dossier

    def test_untracked_gitignored_dossier_is_not_scanned(self) -> None:
        root = self.make_git_repo()
        self.write_sensitive_dossier(root)
        scanned = {path.relative_to(root).as_posix() for path in GATE.iter_files(root)}
        self.assertNotIn("grants/call/answers.md", scanned)

    def test_force_added_dossier_is_scanned_and_blocks(self) -> None:
        root = self.make_git_repo()
        self.write_sensitive_dossier(root)
        subprocess.run(
            ["git", "add", "-f", "grants/call/answers.md"], cwd=root, check=True
        )

        scanned = {path.relative_to(root).as_posix() for path in GATE.iter_files(root)}
        self.assertIn(
            "grants/call/answers.md",
            scanned,
            msg="a tracked file is publishable and must never be exempt",
        )

        findings: list = []
        GATE.scan_privacy_and_secrets(root, findings)
        offending = {
            item.code for item in findings
            if item.path == "grants/call/answers.md"
        }
        self.assertIn("EMAIL_ADDRESS", offending)

    def test_exemption_is_empty_outside_a_git_checkout(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.assertEqual(frozenset(), GATE.unpublishable_paths(Path(temp.name)))


class NestedCheckoutTests(unittest.TestCase):
    """A checkout inside the checkout is not this repository's publishable material.

    `git ls-files --others --ignored` does not descend into one: it returns the directory
    as a single entry with a trailing slash. Exempting by exact string therefore exempted
    the directory and nothing in it, and the gate scanned every file of the nested
    checkout — including its own negative fixtures, which are privacy-violating on purpose.

    Measured when per-session worktrees arrived: 340 files scanned, 37 BLOCKs, all false.
    These tests mount a nested checkout so the next walker added to this module cannot
    quietly reintroduce it.
    """

    def mount(self) -> tuple[Path, Path]:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        (root / "README.md").write_text("# Public project\n", encoding="utf-8")
        (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
        for command in (
            ["git", "init", "-q"],
            ["git", "config", "user.email", "gate@example.invalid"],
            ["git", "config", "user.name", "Release Gate Test"],
            ["git", "add", "README.md", ".gitignore"],
            ["git", "commit", "-qm", "fixture"],
        ):
            subprocess.run(command, cwd=root, check=True)

        nested = root / ".claude" / "worktrees" / "session"
        nested.mkdir(parents=True)
        subprocess.run(["git", "init", "-q"], cwd=nested, check=True)
        offending = nested / "scripts" / "fixture.py"
        offending.parent.mkdir()
        # The shape that produced the false positives: a negative fixture whose whole job is
        # to contain a marker the gate must fire on — in a checkout that is not ours.
        offending.write_text("CONTACT = 'someone@example.org'\n", encoding="utf-8")
        return root, offending

    def test_files_of_a_nested_checkout_are_not_scanned(self) -> None:
        root, offending = self.mount()
        scanned = {path.relative_to(root).as_posix() for path in GATE.iter_files(root)}
        self.assertNotIn(offending.relative_to(root).as_posix(), scanned)
        self.assertIn("README.md", scanned)

    def test_a_nested_checkout_raises_no_finding(self) -> None:
        root, _ = self.mount()
        findings: list = []
        GATE.scan_privacy_and_secrets(root, findings)
        self.assertEqual(
            [], [item for item in findings if ".claude/worktrees/" in item.path],
            msg="a finding about another checkout is noise the real signal hides behind")

    def test_the_exemption_is_a_prefix_not_an_exact_path(self) -> None:
        """The unit underneath, stated directly so a refactor cannot lose it."""
        exempt = frozenset({".claude/worktrees/"})
        self.assertTrue(GATE.is_exempt(".claude/worktrees/session/scripts/fixture.py", exempt))
        self.assertTrue(GATE.is_exempt(".claude/worktrees/", exempt))
        self.assertFalse(GATE.is_exempt(".claude/settings.json", exempt))
        self.assertFalse(
            GATE.is_exempt("grants/call/answers.md", frozenset({"grants/call/answers.md/"})),
            msg="a file entry never gains prefix authority over unrelated paths")

    def test_indexed_lookup_preserves_literal_prefix_and_exact_file_semantics(self) -> None:
        from itertools import combinations
        entries = ("", "a", "a/", "a//", "a/b/", "ab/", "/", "α/β/")
        paths = (*entries, "a/b", "a//b", "ab/c", "abc", "/a", "α/β/γ", "a/b/c",
                 "a/../c", "a\\b", "a/b/", "a/b")
        for size in range(len(entries) + 1):
            for subset in combinations(entries, size):
                ignored = frozenset(subset)
                expected = [path for path in paths if path not in ignored and not any(
                    part.endswith("/") and path.startswith(part) for part in ignored)]
                self.assertEqual(expected, [path for path in paths if not GATE.is_exempt(path, ignored)],
                                 msg=subset)

    def test_a_nested_checkout_outside_gitignore_is_still_skipped(self) -> None:
        """The case the prefix exemption cannot reach, and the reason pruning also exists.

        Mutation-tested: disabling `is_nested_checkout` left every other test in this class
        green, because `.claude/worktrees/` is gitignored and the prefix rule already
        covered it. A checkout mounted somewhere *not* ignored is invisible to
        `ls-files --others --ignored` altogether — nothing exempts it, and only the walker
        refusing to descend keeps another repository's files out of this gate.
        """
        root, _ = self.mount()
        stray = root / "vendor" / "other-repo"
        stray.mkdir(parents=True)
        subprocess.run(["git", "init", "-q"], cwd=stray, check=True)
        (stray / "leak.md").write_text("Contact: someone@example.org\n", encoding="utf-8")

        scanned = {path.relative_to(root).as_posix() for path in GATE.iter_files(root)}
        self.assertNotIn("vendor/other-repo/leak.md", scanned)
        self.assertNotIn("vendor/other-repo", {
            path.relative_to(root).as_posix() for path in GATE.walk_publishable(root)})

    def test_directories_of_a_nested_checkout_do_not_enter_the_name_index(self) -> None:
        """The second walker: wikilink resolution indexes directory names too."""
        root, _ = self.mount()
        walked = {path.relative_to(root).as_posix() for path in GATE.walk_publishable(root)}
        self.assertFalse({item for item in walked if item.startswith(".claude/worktrees/")})


class PrecheckTests(unittest.TestCase):
    """ADV-041: the per-file pre-check (`--paths`, `--changed-since`) is a cheap look at the files of one
    commit, NOT the gate: it must find what the per-file scans find in the named files, say plainly what it
    did not check, and never print a gate verdict."""

    def make_repo(self) -> Path:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        (root / "README.md").write_text("# Public project\n", encoding="utf-8")
        (root / "ok.md").write_text("A clean note.\n", encoding="utf-8")
        (root / "broken.md").write_text("[missing](missing.md)\n", encoding="utf-8")
        (root / "linked.md").write_text(
            "The proband has maternal c.1057-2A>G and paternal Q230P.", encoding="utf-8")
        return root

    def run_gate(self, root: Path, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, str(GATE_PATH), "--root", str(root), *args],
                              capture_output=True, text=True)

    def test_a_clean_named_file_passes_and_the_statement_of_limits_is_printed(self) -> None:
        root = self.make_repo()
        done = self.run_gate(root, "--paths", "ok.md")
        self.assertEqual(done.returncode, 0, done.stdout)
        self.assertIn("PRECHECK_VERDICT: PASS", done.stdout)
        self.assertIn("NOT a gate verdict", done.stdout)
        self.assertIn("NOT CHECKED", done.stdout)
        self.assertFalse(any(line.startswith("VERDICT:") for line in done.stdout.splitlines()),
                         "a pre-check must not print a gate verdict line")

    def test_it_finds_a_broken_link_and_a_case_linkage_in_the_named_files(self) -> None:
        root = self.make_repo()
        broken = self.run_gate(root, "--paths", "broken.md")
        self.assertEqual(broken.returncode, 2)
        self.assertIn("BROKEN_MARKDOWN_LINK", broken.stdout)
        self.assertIn("PRECHECK_VERDICT: BLOCK", broken.stdout)
        linked = self.run_gate(root, "--paths", "linked.md")
        self.assertEqual(linked.returncode, 2)
        self.assertIn("LINKAGE", linked.stdout)

    def test_a_file_that_was_not_named_is_not_read(self) -> None:
        """The honest limit, pinned: broken.md and linked.md are bad, ok.md is named, the pre-check passes."""
        root = self.make_repo()
        done = self.run_gate(root, "--paths", "ok.md")
        self.assertEqual(done.returncode, 0)
        self.assertNotIn("BROKEN_MARKDOWN_LINK", done.stdout)
        full = self.run_gate(root, "--skip-clean-clone")
        self.assertEqual(full.returncode, 2, "the full gate still sees the files the pre-check did not")

    def test_changed_since_names_the_modified_and_the_untracked_files(self) -> None:
        root = self.make_repo()
        for cmd in (["init", "-q"], ["add", "."], ["-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q", "-m", "base"]):
            subprocess.run(["git", "-C", str(root), *cmd], check=True, capture_output=True)
        # nothing changed since HEAD: nothing is read, so the bad files committed earlier are not reported
        quiet = self.run_gate(root, "--changed-since", "HEAD")
        self.assertEqual(quiet.returncode, 0, quiet.stdout)
        self.assertIn("FILES NAMED: 0", quiet.stdout)
        (root / "new_bad.md").write_text("[gone](gone.md)\n", encoding="utf-8")       # untracked
        (root / "ok.md").write_text("Changed but clean.\n", encoding="utf-8")         # tracked and modified
        changed = self.run_gate(root, "--changed-since", "HEAD")
        self.assertEqual(changed.returncode, 2)
        self.assertIn("new_bad.md", changed.stdout)
        self.assertIn("FILES NAMED: 2", changed.stdout)


class DocumentedCommandsPrecheckTests(unittest.TestCase):
    """ADV-060: the pre-check also runs the path half of test_documented_commands (a script named in a document that does not exist),
    as a separate line, and says it did not run the --help half. The gate itself does not."""

    def make_repo(self, with_scan: bool = True, doc: str = "# Project\n") -> Path:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        (root / "scripts").mkdir()
        (root / "README.md").write_text(doc, encoding="utf-8")
        (root / "ok.md").write_text("A clean note.\n", encoding="utf-8")
        shutil.copy(GATE_PATH, root / "scripts" / "public_release_gate.py")
        if with_scan:
            shutil.copy(GATE_PATH.with_name("test_documented_commands.py"), root / "scripts" / "test_documented_commands.py")
        for cmd in (["init", "-q"], ["add", "."]):
            subprocess.run(["git", "-C", str(root), *cmd], check=True, capture_output=True)
        return root

    def run_gate(self, root: Path, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, str(GATE_PATH), "--root", str(root), *args], capture_output=True, text=True)

    def test_a_document_that_names_a_missing_script_fails_the_precheck_and_names_it(self) -> None:
        root = self.make_repo(doc="Run `python3 scripts/no_such_tool.py --help`.\n")
        done = self.run_gate(root, "--paths", "ok.md")
        self.assertEqual(done.returncode, 2, done.stdout)
        self.assertIn("DOCUMENTED_COMMANDS_PRECHECK: FAIL: 1 documented Python path(s) do not exist", done.stdout)
        self.assertIn("DOCUMENTED_COMMAND_MISSING README.md:1: scripts/no_such_tool.py", done.stdout)
        self.assertIn("PRECHECK_VERDICT: PASS", done.stdout)                      # the per-file verdict is unchanged; the extra line is separate
        self.assertIn("its --help half is not run", done.stdout)

    def test_the_same_tree_with_the_script_present_passes(self) -> None:
        root = self.make_repo(doc="Run `python3 scripts/public_release_gate.py --help`.\n")
        done = self.run_gate(root, "--paths", "ok.md")
        self.assertEqual(done.returncode, 0, done.stdout)
        self.assertIn("DOCUMENTED_COMMANDS_PRECHECK: PASS", done.stdout)

    def test_a_root_without_the_scan_says_so_and_does_not_fail(self) -> None:
        root = self.make_repo(with_scan=False, doc="Run `python3 scripts/no_such_tool.py`.\n")
        done = self.run_gate(root, "--paths", "ok.md")
        self.assertEqual(done.returncode, 0, done.stdout)
        self.assertIn("DOCUMENTED_COMMANDS_PRECHECK: not run (scripts/test_documented_commands.py is absent", done.stdout)

    def test_the_full_gate_does_not_run_it(self) -> None:
        root = self.make_repo(doc="Run `python3 scripts/no_such_tool.py`.\n")
        done = self.run_gate(root, "--skip-clean-clone")
        self.assertNotIn("DOCUMENTED_COMMANDS_PRECHECK", done.stdout)

    def test_the_precheck_reminds_about_derived_surfaces_without_judging_them(self) -> None:
        root = self.make_repo(doc="Run `python3 scripts/public_release_gate.py --help`.\n")
        done = self.run_gate(root, "--paths", "ok.md")
        self.assertEqual(done.returncode, 0, done.stdout)                           # a reminder never changes the exit status
        self.assertIn("REMINDER (not run here, no verdict)", done.stdout)
        self.assertIn("candidate_tree_freshness.py --paths", done.stdout)
        self.assertIn("PRECHECK_VERDICT: PASS", done.stdout)

    def test_a_receipts_ledger_in_the_change_adds_the_two_pages_to_the_reminder(self) -> None:
        root = self.make_repo(doc="Run `python3 scripts/public_release_gate.py --help`.\n")
        ledger = root / "disease-models/wwox/registries/fulltext_read_receipts.jsonl"
        ledger.parent.mkdir(parents=True)
        ledger.write_text('{"event_id": "x"}\n', encoding="utf-8")
        subprocess.run(["git", "-C", str(root), "add", "."], check=True, capture_output=True)
        with_ledger = self.run_gate(root, "--paths", "ok.md", "disease-models/wwox/registries/fulltext_read_receipts.jsonl")
        self.assertIn("REMINDER (receipts ledger in this change)", with_ledger.stdout)
        self.assertIn("coverage_report.md, reading_state.md and batch_queue.md", with_ledger.stdout)
        self.assertNotIn("receipts ledger", self.run_gate(root, "--paths", "ok.md").stdout)             # only when the ledger is in the change

    def test_the_full_gate_does_not_print_the_reminder(self) -> None:
        root = self.make_repo(doc="Run `python3 scripts/public_release_gate.py --help`.\n")
        done = self.run_gate(root, "--skip-clean-clone")
        self.assertNotIn("REMINDER", done.stdout)


SIDE_INJECT = r"""
import importlib.util, os, sys, time, json
gate_path, mode, root, pidfile = sys.argv[1:5]
spec = importlib.util.spec_from_file_location("gate_under_test", gate_path)
g = importlib.util.module_from_spec(spec); sys.modules[spec.name] = g; spec.loader.exec_module(g)
me = os.getpid()
class Shim:
    def __init__(self, real, **over): self._r, self._o = real, over
    def __getattr__(self, n): return self._o.get(n, getattr(self._r, n))
def boom(*a): raise ValueError("boom in a side scan")
def killed(*a): os.kill(os.getpid(), 9)
def silent(*a): os._exit(0)
def sysexit(*a): raise SystemExit(0)
def slow(*a):
    open(pidfile + ".tmp", "w").write(str(os.getpid())); os.replace(pidfile + ".tmp", pidfile); time.sleep(60)
def parent_boom(*a):
    while not os.path.exists(pidfile): time.sleep(0.02)
    raise ValueError("boom in the privacy scan")
def parent_dies(*a):
    while not os.path.exists(pidfile): time.sleep(0.02)
    os.kill(os.getpid(), 9)
def no_fork(): raise OSError("no process")
def half(*a, **k):
    text = json.dumps(*a, **k)
    return text if os.getpid() == me else text[: len(text) // 2]
if mode == "child_raises": g.scan_links = boom
elif mode == "child_sigkill": g.scan_provenance = killed
elif mode == "child_exits_0_silently": g.scan_readme_consistency = silent
elif mode == "child_systemexit": g.scan_links = sysexit
elif mode == "truncated_result": g.json = Shim(json, dumps=half)
elif mode == "bad_wait_status": g.os = Shim(os, _exit=lambda s: os._exit(5))
elif mode == "parent_raises": g.scan_links, g.scan_privacy_and_secrets = slow, parent_boom
elif mode == "parent_sigkill": g.scan_links, g.scan_privacy_and_secrets = slow, parent_dies
elif mode == "no_fork": g.os = Shim(os, fork=no_fork)
if mode.startswith("shares"):      # the privacy scan split over three processes, whatever this machine has
    g.privacy_processes = lambda: 3
    real_privacy = g.scan_privacy_and_secrets
    in_a_share = {"shares_raises": boom, "shares_sigkill": killed, "shares_silent": silent}.get(mode)
    if in_a_share:
        g.scan_privacy_and_secrets = lambda *a: in_a_share() if os.getpid() != me else real_privacy(*a)
sys.argv = ["gate", "--root", root]
code = g.main()
if mode == "parent_raises":     # main() has returned and this process is still alive: it must already have killed and reaped
    try:
        os.waitpid(int(open(pidfile).read()), os.WNOHANG); print("side process left behind")
    except ChildProcessError:
        print("side process reaped")
sys.exit(code)
"""


@unittest.skipUnless(hasattr(os, "fork") and Path("/proc/self/stat").exists(), "the second scan process needs fork and /proc (Linux)")
class SideScanTests(unittest.TestCase):
    """The links, provenance and README scans run in a second process: same report, and no way to a PASS without its result."""

    CODES = {"AWS_KEY", "BROKEN_MARKDOWN_LINK", "BROKEN_WIKILINK", "MISSING_PROVENANCE_FILE", "MISSING_RELEASE_CI",
             "UNVERIFIED_SPONSORSHIP"}

    @classmethod
    def setUpClass(cls) -> None:
        cls.holder = Path(tempfile.mkdtemp(prefix="gate-side-scans-"))
        cls.root = cls.holder / "tree"
        (cls.root / "docs").mkdir(parents=True)
        (cls.root / "README.md").write_text("Sponsored by someone.\n[broken](docs/missing.md)\n[[NoSuchPage]]\n", encoding="utf-8")
        (cls.root / "docs" / "a.md").write_text("key AKIA" + "ABCDEFGHIJKLMNOP\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(cls.root), "init", "-q"], check=True)
        subprocess.run(["git", "-C", str(cls.root), "add", "-A"], check=True)
        (cls.holder / "inject.py").write_text(SIDE_INJECT, encoding="utf-8")
        cls.serial = cls.gate(serial="1")

    @classmethod
    def tearDownClass(cls) -> None:
        shutil.rmtree(cls.holder, ignore_errors=True)

    @classmethod
    def environment(cls, serial: str = "") -> dict:
        env = {k: v for k, v in os.environ.items() if k not in ("LEGEND_GATE_SERIAL", "LEGEND_GATE_CACHE")}
        if serial:
            env["LEGEND_GATE_SERIAL"] = serial
        return env

    @classmethod
    def gate(cls, serial: str = ""):
        return subprocess.run([sys.executable, "-B", str(GATE_PATH), "--root", str(cls.root)], capture_output=True, text=True,
                              env=cls.environment(serial), timeout=120)

    def injected(self, mode: str):
        pidfile = self.holder / f"{mode}.pid"
        done = subprocess.run([sys.executable, "-B", str(self.holder / "inject.py"), str(GATE_PATH), mode, str(self.root), str(pidfile)],
                              capture_output=True, text=True, env=self.environment(), timeout=50)
        return done, pidfile

    def assert_gone(self, pidfile: Path) -> None:
        pid = int(pidfile.read_text())
        for _ in range(100):
            try:
                if Path(f"/proc/{pid}/stat").read_text().split(")")[1].split()[0] == "Z":
                    return
            except OSError:
                return
            time.sleep(0.05)
        self.fail(f"the second scan process {pid} is still running")

    def assert_failed_closed(self, mode: str):
        done, pidfile = self.injected(mode)
        self.assertEqual(done.returncode, 3, done.stdout + done.stderr)
        self.assertIn("GATE_ERROR", done.stderr)
        self.assertNotIn("VERDICT", done.stdout)
        return pidfile

    def test_each_scan_blocks_and_the_report_equals_the_serial_one(self) -> None:
        parallel = self.gate()
        codes = {line.split()[1] for line in parallel.stdout.splitlines() if line.startswith("[BLOCK]")}
        self.assertEqual(codes, self.CODES)
        self.assertEqual((parallel.returncode, parallel.stdout), (self.serial.returncode, self.serial.stdout))
        self.assertIn("GATE_SIDE_SCANS: second process", parallel.stderr)

    def test_the_opt_out_is_printed(self) -> None:
        self.assertIn("GATE_SIDE_SCANS: serial (LEGEND_GATE_SERIAL=1)", self.serial.stderr)

    def test_no_fork_runs_the_scans_serially_and_says_so(self) -> None:
        done, _ = self.injected("no_fork")
        self.assertEqual((done.returncode, done.stdout), (self.serial.returncode, self.serial.stdout))
        self.assertIn("GATE_SIDE_SCANS: serial, FALLBACK (no second process: no process)", done.stderr)

    def test_a_side_scan_that_raises_fails_the_gate(self) -> None:
        self.assert_failed_closed("child_raises")

    def test_a_killed_second_process_fails_the_gate(self) -> None:
        self.assert_failed_closed("child_sigkill")

    def test_a_second_process_that_ends_with_0_and_says_nothing_fails_the_gate(self) -> None:
        self.assert_failed_closed("child_exits_0_silently")

    def test_a_systemexit_in_the_second_process_fails_the_gate(self) -> None:
        self.assert_failed_closed("child_systemexit")

    def test_a_truncated_result_fails_the_gate(self) -> None:
        self.assert_failed_closed("truncated_result")

    def test_a_complete_result_with_a_bad_wait_status_fails_the_gate(self) -> None:
        self.assert_failed_closed("bad_wait_status")

    def test_the_privacy_scan_split_over_processes_prints_the_serial_report(self) -> None:
        done, _ = self.injected("shares")
        self.assertEqual((done.returncode, done.stdout), (self.serial.returncode, self.serial.stdout))
        self.assertIn("AWS_KEY", done.stdout)
        self.assertEqual(2, done.stderr.count("GATE_PRIVACY_SHARES: process "), done.stderr)

    def test_a_privacy_share_that_raises_is_killed_or_says_nothing_fails_the_gate(self) -> None:
        for mode in ("shares_raises", "shares_sigkill", "shares_silent"):
            with self.subTest(mode=mode):
                self.assert_failed_closed(mode)

    def test_a_failing_privacy_scan_fails_the_gate_and_leaves_no_second_process(self) -> None:
        done, pidfile = self.injected("parent_raises")
        self.assertEqual(done.returncode, 3, done.stdout + done.stderr)
        self.assertIn("GATE_ERROR: ValueError: boom in the privacy scan", done.stderr)
        self.assertEqual(done.stdout.strip(), "side process reaped")    # no verdict, and nothing left for the caller
        self.assert_gone(pidfile)

    def test_a_killed_gate_prints_no_verdict_and_takes_the_second_process_with_it(self) -> None:
        done, pidfile = self.injected("parent_sigkill")
        self.assertEqual(done.returncode, -9, done.stdout + done.stderr)
        self.assertNotIn("VERDICT", done.stdout)
        self.assert_gone(pidfile)


class ReadmePrivacyContradictionTests(unittest.TestCase):
    """The README rule reads one file at a time and tries the marker pattern only where it can begin: both must answer
    exactly as one search over the joined texts. This file is gate-internal, so the markers below are not findings."""

    @classmethod
    def setUpClass(cls) -> None:
        spec = importlib.util.spec_from_file_location("gate_readme_rule", Path(__file__).with_name("public_release_gate.py"))
        cls.g = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = cls.g
        spec.loader.exec_module(cls.g)

    MARKERS = ("NG-123456", "NG12345", "Allele Materno", "ALLELE PATERNO", "maternal c.1057-2A>G", "Maternal\n\n c.1057-2a>g",
               "paternal Q230P", "PATERNAL\tp.gln230pro", "the proband received folinate", "The Proband\n" + "x" * 190 + " mg/kg",
               "the proband had patient cells", "\u017f then the proband took folinato")
    NOT_MARKERS = ("xNG123456", "\u017fNG123456", "NG1234", "NG123456a", "ng-123456", "allele  materno", "maternal c.1057",
                   "paternal  Q230", "the proband " + "x" * 201 + "folinate", "the probands", "a maternal allele", "")

    def test_the_anchored_search_agrees_with_one_search(self) -> None:
        pattern = self.g.PATIENT_MARKERS
        for body in (*self.MARKERS, *self.NOT_MARKERS):
            for text in (body, f"intro {body} outro", f"\u0130 {body}", f"the proband and NG0 first, then {body}"):
                with self.subTest(text=text[:60]):
                    self.assertEqual(pattern.search(text) is not None, self.g.has_patient_marker(text))
        self.assertTrue(all(pattern.search(m) for m in self.MARKERS), "a positive control stopped being one")
        self.assertFalse(any(pattern.search(m) for m in self.NOT_MARKERS), "a negative control stopped being one")

    def test_reading_file_by_file_agrees_with_the_joined_text(self) -> None:
        claim = "This repository contains no patient clinical record."
        filler = "w" * (3 * self.g.MARKER_SEAM)
        cases = [
            [claim, "NG-123456"], ["NG-123456", claim], [claim, "nothing"], ["NG-123456"],
            [claim, filler + " the proband", "got folinate"], [claim, "maternal", "c.1057-2A>G"], [claim, "the proband", "", "x", "mg/kg"],
            [claim, filler, "NG-123456"], [claim, filler + "xNG123456"], [claim, "x" + "NG123456" + "y" * (self.g.MARKER_SEAM - 8), "tail"],
            [claim, "the proband " + filler, "folinate"], ["contains no", "patient clinical record", "NG-123456"],
        ]
        seen = set()
        for texts in cases:
            joined = "\n".join(texts)
            whole = bool(self.g.NO_PATIENT_CLAIM.search(joined) and self.g.PATIENT_MARKERS.search(joined))
            seen.add(whole)
            with self.subTest(texts=[t[:30] for t in texts]):
                self.assertEqual(whole, self.g.claim_and_markers(iter(texts)))
        self.assertEqual({True, False}, seen)

    def test_the_gate_still_blocks_a_claim_beside_a_marker_in_two_files(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            (root / "README.md").write_text("No patient is referenced here.\n")
            (root / "notes.md").write_text("Reference " + "NG" + "-123456 was used.\n")
            findings: list = []
            self.g.scan_readme_consistency(root, findings)
            self.assertIn("README_PRIVACY_CONTRADICTION", [f.code for f in findings])
            (root / "notes.md").write_text("Nothing here.\n")
            findings = []
            self.g.scan_readme_consistency(root, findings)
            self.assertNotIn("README_PRIVACY_CONTRADICTION", [f.code for f in findings])


if __name__ == "__main__":
    unittest.main(verbosity=2)
