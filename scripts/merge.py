"""Merge venue candidates with arXiv results.
- arXiv paper whose normalized title matches an official venue listing -> that venue.
- Venue candidates (title-filtered) keep their venue; arXiv id attached if found.
- Remaining topical arXiv papers -> 'arXiv'.
Output: papers.jsonl"""
import json, re, sys
sys.path.insert(0, sys.argv[1])
from topic_filter import match, STRONG, NEG

norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
catalog = [json.loads(l) for l in open("catalog_all.jsonl")]
by_title = {}
for d in catalog:
    by_title.setdefault(norm(d["title"]), []).append(d)
venue_cands = {(d["venue"], d["year"], norm(d["title"])): d for d in map(json.loads, open("candidates_venue.jsonl"))}
arx = [json.loads(l) for l in open("raw/arxiv_results.jsonl")]

papers = {}
for k, d in venue_cands.items():
    papers[k] = dict(d, arxiv=None, abstract="")
n_arx_only = 0
for a in arx:
    relevant = match(a["title"]) or (bool(STRONG.search(a["abstract"])) and not NEG.search(a["title"]))
    hits = by_title.get(norm(a["title"]), [])
    if hits:
        for h in hits:
            k = (h["venue"], h["year"], norm(h["title"]))
            if k in papers:
                papers[k].update(arxiv=a["id"], abstract=a["abstract"])
            elif relevant:
                papers[k] = dict(h, arxiv=a["id"], abstract=a["abstract"])
    elif relevant:
        year = int(a["published"][:4])
        papers[("arXiv", year, norm(a["title"]))] = dict(venue="arXiv", year=year, title=a["title"],
            url=f"https://arxiv.org/abs/{a['id']}", track=a["comment"], arxiv=a["id"], abstract=a["abstract"])
        n_arx_only += 1

with open("papers.jsonl", "w") as f:
    for p in sorted(papers.values(), key=lambda p: (p["venue"], p["year"], p["title"].lower())):
        f.write(json.dumps(p) + "\n")
import collections
print(collections.Counter((p["venue"], p["year"]) for p in papers.values()))
print("venue papers lacking arXiv id:", sum(1 for p in papers.values() if p["venue"] != "arXiv" and not p["arxiv"]))
