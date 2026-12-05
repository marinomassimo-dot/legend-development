"""ADV-546: keyword-in-context over a saved PubMed full-text result (usage: kwic.py <saved json> <regex> [width])."""
import json
import re
import sys

text = json.load(open(sys.argv[1], encoding="utf-8"))["articles"][0]["full_text"]
width = int(sys.argv[3]) if len(sys.argv) > 3 else 220
for match in re.finditer(sys.argv[2], text):
    start = max(0, match.start() - width)
    print(text[start:match.end() + width].replace("\n", " "))
    print("--")
