import re, html, sys
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
a = s.index('<article class="ca-card" id="analysis-perampanel">')
b = s.index('</article>', a) + 10
card = s[a:b]
open(out + ".html", "w").write(card)
print("bytes", len(card.encode()))
t = card
t = re.sub(r'<a [^>]*href="([^"]*)"[^>]*>(.*?)</a>',
           lambda m: '[[' + m.group(2) + ' -> ' + re.sub(r'^https://github\.com/[^/]+/[^/]+/blob/main/', 'GH:', m.group(1)) + ']]', t)
t = re.sub(r'<(summary)[^>]*>', r'\n\n<<<\1: ', t)
t = t.replace('</summary>', '>>>\n')
t = re.sub(r'</(p|li|h4|dt|dd|tr|div|ul|details)>', '\n', t)
t = re.sub(r'<(li)[^>]*>', '\n - ', t)
t = re.sub(r'<(h4|dt)[^>]*>', '\n## ', t)
t = re.sub(r'<[^>]+>', '', t)
t = html.unescape(t)
t = re.sub(r'\n{3,}', '\n\n', t)
open(out + ".txt", "w").write(t)
print(t)
