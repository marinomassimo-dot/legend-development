#!/usr/bin/env python3
r"""Index public roster names against an offline FDA Orange Book ZIP.

    python3 -B fda_index.py --compounds RUN/compounds.tsv --orange-book OrangeBook.zip \
        --pubchem pubchem.tsv --out fda.tsv

One row per (source, compound_id). The companion .audit.json records coverage
and input/output hashes. Name matches cannot establish molecular identity,
availability, indication, pediatric use or clinical eligibility. An unmatched
name is inconclusive. The FDA archive and title table are supplied locally.
"""

import argparse
from collections import Counter, defaultdict
import csv
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import string
from zipfile import BadZipFile, ZipFile


FDA = "https://www.fda.gov/drugs/drug-approvals-and-databases/orange-book-data-files"
PRODUCT_FIELDS = {"Ingredient", "Appl_Type", "Appl_No", "Product_No", "Type"}
FIELDS = ("source compound_id compound lookup_name name_origin fda_status rx_products "
          "otc_products discontinued_products shared_name_keys product_ids").split()
STATUS = ("rx_or_otc", "discontinued_only", "no_exact_match", "unresolved")
ASCII_UPPER = str.maketrans(string.ascii_lowercase, string.ascii_uppercase)


def normalize(name):
    """Fold ASCII case and collapse whitespace. Keep punctuation, salts and isomers."""
    return " ".join(name.split()).translate(ASCII_UPPER)


def table(raw, required, *, products=False):
    text = raw.decode("ascii" if products else "utf-8-sig")
    reader = csv.DictReader(io.StringIO(text, newline=""), delimiter="~" if products else "\t",
                            quoting=csv.QUOTE_NONE if products else csv.QUOTE_MINIMAL, strict=True)
    names = reader.fieldnames or []
    if len(set(names)) != len(names) or not required.issubset(names):
        raise ValueError(f"Expected unique headers including {sorted(required)}")
    for row in reader:
        if None in row or None in row.values():
            raise ValueError(f"Malformed record at line {reader.line_num}")
        yield row


def ingredients(raw):
    """Keep FDA product identifiers and category for single ingredients only."""
    with ZipFile(io.BytesIO(raw)) as archive:
        members = [m for m in archive.infolist() if m.filename.lower() == "products.txt"]
        if len(members) != 1:
            raise ValueError("Expected exactly one products.txt")
        member, = members
        data = archive.read(member)
    index, seen = defaultdict(list), set()
    all_rows, single = Counter(), Counter()
    for row in table(data, PRODUCT_FIELDS, products=True):
        name, category = normalize(row["Ingredient"]), row["Type"]
        product = f"{row['Appl_Type']}{row['Appl_No']}-{row['Product_No']}"
        if not name or category not in ("RX", "OTC", "DISCN"):
            raise ValueError(f"Missing ingredient or unknown product type at {product}")
        if (row["Appl_Type"] not in ("A", "N") or not re.fullmatch(r"[0-9]{6}", row["Appl_No"])
                or not re.fullmatch(r"[0-9]{3}", row["Product_No"]) or product in seen):
            raise ValueError(f"Invalid or duplicate FDA product key {product}")
        seen.add(product)
        all_rows[category] += 1
        if ";" in name:  # FDA uses semicolons between active ingredients.
            continue
        single[category] += 1
        index[name].append((product, category))
    if not seen:
        raise ValueError("Empty FDA products file")
    return index, dict(reference=FDA, member=member.filename, member_mtime=member.date_time,
                       products_sha256=sha256(data).hexdigest(), products=len(seen),
                       by_type=all_rows, single_by_type=single, single_names=len(index),
                       combination_rows_excluded=len(seen) - sum(single.values()))


def pubchem_titles(raw):
    titles = {}
    if raw is not None:
        for row in table(raw, {"compound_id", "pubchem_title"}):
            key = row["compound_id"]
            if not re.fullmatch(r"PubChem:[1-9][0-9]*", key) or key in titles:
                raise ValueError(f"Invalid or duplicate PubChem key {key!r}")
            titles[key] = row["pubchem_title"]
    return titles


def lookup(pid, label, titles):
    """Use a title only for the exact public CID placeholder, never as a second guess."""
    name, origin = label, "compound"
    if pid.startswith("PubChem:") and re.fullmatch(r"CID [0-9]+", label):
        if pid != "PubChem:" + label[4:]:
            raise ValueError(f"Contradictory PubChem label {label!r} for {pid}")
        name, origin = titles.get(pid, ""), "pubchem_title"
    key = normalize(name)
    if (key in {"", "UNKNOWN", "NA", "N/A", "NULL", "-666", "RESTRICTED"}
            or re.fullmatch(r"CID [0-9]+|BRD-\S+", key)):
        return "", "unresolved"
    return key, origin


def build(raw, orange_book, pubchem=None):
    index, fda = ingredients(orange_book)
    titles = pubchem_titles(pubchem)
    roster = {}
    row_count = 0
    for row in table(raw, {"source", "compound_id", "compound"}):
        row_count += 1
        pair = row["source"], row["compound_id"]
        if any(not x or x.strip() != x for x in pair):
            raise ValueError(f"Invalid roster key {pair}")
        if roster.setdefault(pair, row["compound"]) != row["compound"]:
            raise ValueError(f"Conflicting roster labels at {pair}")
    if not roster:
        raise ValueError("Empty compound roster")
    names = {p: lookup(p[1], label, titles) for p, label in roster.items()}
    owners = Counter(name for name, _ in names.values() if name)
    counts, by_source = Counter(), defaultdict(Counter)
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
    writer.writerow(FIELDS)
    for pair in sorted(roster):
        name, origin = names[pair]
        products = sorted(index.get(name, []))
        types = Counter(category for _, category in products)
        if types["RX"] or types["OTC"]:
            status = "rx_or_otc"
        elif types["DISCN"]:
            status = "discontinued_only"
        else:
            status = "no_exact_match" if name else "unresolved"
        counts[status] += 1
        by_source[pair[0]][status] += 1
        ids = "|".join(f"{key}:{category}" for key, category in products)
        writer.writerow((*pair, roster[pair], name, origin, status, types["RX"], types["OTC"],
                         types["DISCN"], owners[name], ids))
    output = stream.getvalue().encode("utf-8")
    audit = dict(schema="gene-compass-orange-book-v1", fda=fda,
                 compounds_sha256=sha256(raw).hexdigest(), orange_book_sha256=sha256(orange_book).hexdigest(),
                 pubchem_sha256=sha256(pubchem).hexdigest() if pubchem is not None else None,
                 output_sha256=sha256(output).hexdigest(), roster_rows=row_count, roster_keys=len(roster),
                 unique_lookup_names=len(owners), shared_names=sum(n > 1 for n in owners.values()),
                 matched_names=len(owners.keys() & index.keys()),
                 by_status={s: counts[s] for s in STATUS}, by_source=by_source,
                 matching="Whole single ingredient, ASCII case and whitespace only. CID titles by exact ID.",
                 collisions="shared_name_keys counts all roster keys with this name including this key.",
                 scope="Name evidence only. Identity, availability, indication and eligibility remain unresolved.")
    return output, audit


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("compounds", "orange-book", "pubchem"):
        parser.add_argument("--" + key, type=Path, required=key != "pubchem")
        parser.add_argument("--" + key + "-sha256", help="Optional trusted digest for replay")
    parser.add_argument("--out", type=Path, required=True, help="New TSV and adjacent .audit.json")
    args = parser.parse_args(argv)
    sidecar = Path(str(args.out) + ".audit.json")
    try:
        blobs = {}
        for label in ("compounds", "orange_book", "pubchem"):
            path = getattr(args, label)
            data = path.read_bytes() if path else None
            expected = getattr(args, label + "_sha256")
            if expected is not None and (data is None or sha256(data).hexdigest() != expected):
                raise ValueError(f"{label} SHA-256 mismatch")
            blobs[label] = data
        output, audit = build(blobs["compounds"], blobs["orange_book"], blobs["pubchem"])
        if sidecar.exists():
            raise ValueError(f"Audit file already exists at {sidecar}")
        with args.out.open("xb") as target:
            target.write(output)
        with sidecar.open("x", encoding="utf-8") as target:
            json.dump(audit, target, indent=2, sort_keys=True)
            target.write("\n")
        print(audit["output_sha256"])
    except (OSError, ValueError, BadZipFile, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
