import sys, urllib.request, xml.etree.ElementTree as ET
ids = sys.argv[2:]
n = int(sys.argv[1])
url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id=" + ",".join(ids)
req = urllib.request.Request(url, headers={"User-Agent": "generic-research-client/1.0"})
root = ET.fromstring(urllib.request.urlopen(req, timeout=60).read())
for a in root.findall(".//PubmedArticle"):
    pmid = a.findtext(".//PMID")
    t = "".join(a.find(".//ArticleTitle").itertext())
    ab = " ".join("".join(x.itertext()) for x in a.findall(".//AbstractText"))
    print(f"[{pmid}] {t}\n   {ab[:n]}\n")
