"""ADV-548: fetch a public article page (browser-like User-Agent), strip tags, print the title, text length and context windows for regex patterns.
A 403 or challenge page is a result, printed as such. usage: html_grep.py <url> <regex> [<regex> ...]"""
import sys, re, html, urllib.request
url = sys.argv[1]
try:
    r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64)"}), timeout=60)
    raw = r.read().decode("utf-8", "replace")
    code = r.status
except Exception as e:
    print("FETCH FAILED", url, e)
    sys.exit(0)
raw = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S)
t = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw)))
ti = re.search(r"<title>(.*?)</title>", raw, re.S)
print("HTTP", code, "chars", len(t), "TITLE", (ti.group(1).strip()[:120] if ti else ""))
for pat in sys.argv[2:]:
    ms = list(re.finditer(pat, t, re.I))
    print("== /%s/ hits %d" % (pat, len(ms)))
    for m in ms[:4]:
        print("   ...", t[max(0, m.start() - 250): m.end() + 350], "...")
