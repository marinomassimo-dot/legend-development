import re, sys, html
card = open(sys.argv[1], encoding="utf-8").read()
out = sys.argv[2]
parts = []
for m in re.finditer(r'<(h4|p|dt|dd|summary|a|li)[^>]*>(.*?)</\1>', card, re.S):
    pass
txt = re.sub(r'</(dd|dt|p|li|h4|summary|div)>', '\n', card)
txt = re.sub(r'<[^>]+>', '', txt)
txt = html.unescape(txt)
txt = "\n".join(l.strip() for l in txt.splitlines() if l.strip())
open(out, "w", encoding="utf-8").write(txt + "\n")
dd = re.findall(r'<dd>(.*?)</dd>', card, re.S)
print([len(html.unescape(re.sub(r'<[^>]+>', '', d))) for d in dd])
