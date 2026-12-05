import sys, re, html
from pathlib import Path
root, cid = sys.argv[1], sys.argv[2]
h = Path(root, "index.html").read_text(encoding="utf-8")
m = re.search(r'<article class="ca-card" id="analysis-%s">.*?</article>' % re.escape(cid), h, re.S)
c = m.group(0)
links = re.findall(r'<a\b[^>]*href="([^"]*)"[^>]*>(.*?)</a>', c, re.S)
t = re.sub(r'<a\b[^>]*href="([^"]*)"[^>]*>(.*?)</a>', lambda x: "[%s -> %s]" % (re.sub(r'<[^>]+>','',x.group(2)).strip(), x.group(1)), c, flags=re.S)
t = re.sub(r'</(p|div|li|h\d|summary|details|dt|dd|tr)>', '\n', t)
t = re.sub(r'<(li|br)[^>]*>', '\n- ' , t)
t = re.sub(r'<[^>]+>', '', t)
print(html.unescape(re.sub(r'\n\s*\n+', '\n', t)))
