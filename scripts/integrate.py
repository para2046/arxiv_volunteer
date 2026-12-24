"""Fold agents/result_<Venue>.jsonl into papers.jsonl.
- Venue papers: replaced by agent-curated lists (keep==true only); agent pdf_url/arxiv used.
- arXiv-only papers whose title matches a kept venue paper are removed from arXiv (PDF moved).
- Writes papers/<Venue>/index.md + papers/index.csv."""
import csv, json, re
from pathlib import Path

norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
old = [json.loads(l) for l in open("papers.jsonl")]
old_by = {(p["venue"], p["year"], norm(p["title"])): p for p in old}
VENUES = ["ACL", "EMNLP", "NeurIPS", "ICML", "ICLR"]

new = []
for v in VENUES:
    f = Path(f"agents/result_{v}.jsonl")
    if not f.exists():
        print("missing agent result", v)
        new += [p for p in old if p["venue"] == v]
        continue
    for l in open(f):
        if not l.strip():
            continue
        r = json.loads(l)
        if not r.get("keep"):
            continue
        base = old_by.get((v, int(r["year"]), norm(r["title"])), {})
        p = dict(base)
        p.update(venue=v, year=int(r["year"]), title=r["title"], url=r.get("url") or base.get("url"),
                 track=r.get("track") or base.get("track", ""), reason=r.get("reason", ""),
                 arxiv=r.get("arxiv") or base.get("arxiv"), new=bool(r.get("new")))
        if r.get("pdf_url"):
            p["pdf_url"] = r["pdf_url"]
        p.setdefault("abstract", "")
        new.append(p)

venue_titles = {norm(p["title"]) for p in new}
venue_ids = {p["arxiv"] for p in new if p.get("arxiv")}
import sys; sys.path.insert(0, "scripts"); from download import fname  # same naming
for p in old:
    if p["venue"] != "arXiv":
        continue
    if norm(p["title"]) in venue_titles or p["arxiv"] in venue_ids:
        src = Path("papers/arXiv") / str(p["year"]) / fname(p)
        if src.exists():
            src.unlink()  # will be fetched into its venue folder
        continue
    new.append(p)

# de-dup
seen, final = set(), []
for p in new:
    k = (p["venue"], p["year"], norm(p["title"]))
    if k not in seen:
        seen.add(k); final.append(p)
final.sort(key=lambda p: (p["venue"], p["year"], p["title"].lower()))
with open("papers.jsonl", "w") as f:
    f.writelines(json.dumps(p) + "\n" for p in final)
import collections
print(collections.Counter((p["venue"], p["year"]) for p in final))
