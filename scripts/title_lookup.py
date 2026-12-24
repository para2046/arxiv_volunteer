"""For NeurIPS/ICML papers without arXiv id, look up arXiv by exact title (3.5s between requests)."""
import json, re, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
NS = {"a": "http://www.w3.org/2005/Atom"}
norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
P = [json.loads(l) for l in open("papers.jsonl")]
found = 0
for p in P:
    if p["venue"] in ("NeurIPS", "ICML") and not p["arxiv"]:
        q = re.sub(r"[^\w\s-]", " ", p["title"])
        q = " AND ".join(f"ti:{w}" for w in q.split() if len(w) > 2)[:900]
        url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"search_query": q, "max_results": 5})
        try:
            root = ET.fromstring(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "lit-review-script/0.1"}), timeout=60).read())
            for e in root.findall("a:entry", NS):
                if norm(e.find("a:title", NS).text) == norm(p["title"]):
                    p["arxiv"] = e.find("a:id", NS).text.rsplit("/abs/", 1)[1].split("v")[0]
                    p["abstract"] = " ".join(e.find("a:summary", NS).text.split())
                    found += 1
                    break
        except Exception as ex:
            print("err", p["title"], ex)
        time.sleep(3.5)
open("papers.jsonl", "w").writelines(json.dumps(p) + "\n" for p in P)
print("found", found)
