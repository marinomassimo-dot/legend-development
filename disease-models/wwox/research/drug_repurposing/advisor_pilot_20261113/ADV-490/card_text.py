"""ADV-490: print the rendered text of one card from a built Pages package. Usage: card_text.py <pages_dir> [slug]"""
import re
import sys
from pathlib import Path

html = Path(sys.argv[1], "index.html").read_text(encoding="utf-8")
slug = sys.argv[2] if len(sys.argv) > 2 else "diranersen"
card = re.search(rf'<article class="ca-card" id="analysis-{slug}">.*?</article>', html, re.S).group(0)
card = re.sub(r'<a href="([^"]+)"[^>]*>', r"[\1] ", card)
print(re.sub(r"\n\s*\n+", "\n", re.sub(r"<[^>]+>", "\n", card)))
