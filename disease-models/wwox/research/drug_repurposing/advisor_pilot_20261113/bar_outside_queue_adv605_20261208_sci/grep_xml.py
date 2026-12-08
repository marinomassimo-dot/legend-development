"""Print sentences of a held PMC XML that contain any of the given terms (case-insensitive).

Usage: python3 -I grep_xml.py <xml> <term> [<term> ...]
Reads the file only; no network. Text is the concatenation of paragraph, title and caption nodes.
"""
import re
import sys
import xml.etree.ElementTree as ET

path, terms = sys.argv[1], [t.lower() for t in sys.argv[2:]]
root = ET.parse(path).getroot()
chunks = []
for el in root.iter():
    tag = el.tag.split("}")[-1]
    if tag in ("p", "title", "caption", "article-title"):
        chunks.append("".join(el.itertext()).strip())
text = re.sub(r"\s+", " ", " ".join(chunks))
sents = re.split(r"(?<=[.!?])\s+(?=[A-Z(])", text)
seen = set()
for s in sents:
    low = s.lower()
    if any(t in low for t in terms) and s not in seen:
        seen.add(s)
        print("-", s[:700])
