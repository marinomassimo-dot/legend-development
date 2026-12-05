import sys, zipfile, re
# usage: docx_text.py file.docx  -> prints paragraphs and table rows (cells joined by " | ")
z = zipfile.ZipFile(sys.argv[1])
x = z.read("word/document.xml").decode("utf8")
for tbl_or_p in re.findall(r"<w:tr[ >].*?</w:tr>|<w:p[ >].*?</w:p>", x, re.S):
    if tbl_or_p.startswith("<w:tr"):
        cells = re.findall(r"<w:tc>.*?</w:tc>", tbl_or_p, re.S)
        print(" | ".join("".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", c)) for c in cells))
    else:
        t = "".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", tbl_or_p))
        if t.strip():
            print(t)
