"""Build agents/result_NeurIPS.jsonl. Looks up arXiv by title for kept papers lacking an id (3.5 s between API calls)."""
import json, re, runpy, sys, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
B = "/home/users/para2046/projects/202612/arxiv/"
W = B + "agents/neurips_work/"
D = runpy.run_path(B + "scripts/neurips/decisions.py")
NS = {"a": "http://www.w3.org/2005/Atom"}
norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
cache_f = W + "arxiv_cache.json"
try: cache = json.load(open(cache_f))
except Exception: cache = {}

def lookup(title):
    if title in cache: return cache[title]
    q = re.sub(r"[^\w\s-]", " ", title.replace("\ufb02", "fl").replace("\ufb01", "fi"))
    words = [w for w in q.split() if len(w) > 2 and w.lower() not in ("and", "the", "for", "with", "via", "from")]
    q = " AND ".join(f"ti:{w}" for w in words[:12])
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"search_query": q, "max_results": 10})
    res = None
    for attempt in range(3):
        try:
            root = ET.fromstring(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "lit-review-script/0.1"}), timeout=60).read())
            for e in root.findall("a:entry", NS):
                t = " ".join(e.find("a:title", NS).text.split())
                if norm(t) == norm(title) or (len(norm(title)) > 30 and (norm(title) in norm(t) or norm(t) in norm(title))):
                    res = e.find("a:id", NS).text.rsplit("/abs/", 1)[1].split("v")[0]; break
            break
        except Exception as ex:
            print("retry", title[:40], ex, file=sys.stderr); time.sleep(10)
    time.sleep(3.5)
    cache[title] = res
    json.dump(cache, open(cache_f, "w"))
    return res

def posters(f):
    return set(re.findall(r"/poster/(\d+)", open(f, encoding="utf8", errors="replace").read()))
DB25, ED26, POS26 = posters(W + "db2025.html"), posters(W + "ed2026.html"), posters(W + "pos2026.html")
def track(c):
    pid = re.search(r"/poster/(\d+)", c["url"]); pid = pid.group(1) if pid else ""
    if c["year"] == 2025 and pid in DB25: return "Datasets and Benchmarks"
    if c["year"] == 2026 and pid in ED26: return "Evaluations and Datasets"
    if pid in POS26 or c["title"].startswith("Position:"): return "Position"
    return "Main"

pref = lambda d, t: next((v for k, v in d.items() if t.startswith(k)), None)
cand = [json.loads(l) for l in open(B + "agents/candidates_NeurIPS.jsonl")]
cat = [json.loads(l) for l in open(B + "catalog_all.jsonl")]
ctitles = {c["title"] for c in cand}
rows = []
for c in cand:
    r = pref(D["DROP"], c["title"])
    rows.append(dict(c, keep=r is None, reason=r or "on-topic (regex candidate, verified)"))
for c in cat:
    if c["venue"] == "NeurIPS" and c["title"] not in ctitles:
        r = pref(D["NEW"], c["title"])
        if r: rows.append(dict(c, arxiv=None, keep=True, reason=r, new=True))
out = open(B + "agents/result_NeurIPS.jsonl", "w")
for r in rows:
    ax = r.get("arxiv")
    if r["keep"] and not ax: ax = lookup(r["title"])
    o = {"venue": "NeurIPS", "year": r["year"], "title": r["title"], "url": r["url"],
         "pdf_url": f"https://arxiv.org/pdf/{ax}" if ax else None, "arxiv": ax or None,
         "track": track(r), "keep": r["keep"], "reason": r["reason"]}
    if r.get("new"): o["new"] = True
    out.write(json.dumps(o, ensure_ascii=False) + "\n")
out.close()
