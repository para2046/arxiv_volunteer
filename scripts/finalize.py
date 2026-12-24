"""After downloads: remove PDFs not referenced by papers.jsonl (e.g. arXiv copies of venue papers),
and write papers/index.csv, papers/<Venue>/README.md and INDEX.md (tracked in git)."""
import csv, json, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, "scripts")
from download import fname

P = [json.loads(l) for l in open("papers.jsonl")]
expected = {Path("papers") / p["venue"] / str(p["year"]) / fname(p) for p in P}
removed = 0
for f in Path("papers").glob("*/*/*.pdf"):
    if f not in expected:
        f.unlink(); removed += 1
print("removed unreferenced", removed)

rows, groups = [], defaultdict(list)
for p in P:
    f = Path("papers") / p["venue"] / str(p["year"]) / fname(p)
    p["_has"] = f.exists()
    p["_file"] = f"{p['year']}/{fname(p)}"
    rows.append([p["venue"], p["year"], p["title"], p.get("track", ""), p.get("url", ""),
                 p.get("arxiv") or "", str(f) if p["_has"] else ""])
    groups[p["venue"]].append(p)

with open("papers/index.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["venue", "year", "title", "track", "url", "arxiv_id", "local_pdf"]); w.writerows(rows)

summary = ["# Agent alignment / multi-agent safety / collusion papers (2025–2026)", "",
           "| Venue | 2025 | 2026 | PDFs saved | PDF unavailable |", "|---|---:|---:|---:|---:|"]
for v in ["ACL", "EMNLP", "ICLR", "ICML", "NeurIPS", "arXiv"]:
    ps = groups.get(v, [])
    y = lambda yr: sum(1 for p in ps if p["year"] == yr)
    summary.append(f"| {v} | {y(2025)} | {y(2026)} | {sum(p['_has'] for p in ps)} | {sum(not p['_has'] for p in ps)} |")
    md = [f"# {v} 2025–2026: agent alignment & multi-agent safety", ""]
    for yr in (2025, 2026):
        md += [f"## {yr}", ""]
        for p in sorted((p for p in ps if p["year"] == yr), key=lambda p: p["title"].lower()):
            pdf = f"[pdf]({p['_file']})" if p["_has"] else "_pdf unavailable_"
            ax = f" · arXiv:{p['arxiv']}" if p.get("arxiv") else ""
            md.append(f"- **{p['title']}** — [page]({p.get('url','')}) · {pdf}{ax}")
        md.append("")
    if ps:
        (Path("papers") / v).mkdir(parents=True, exist_ok=True)
        (Path("papers") / v / "README.md").write_text("\n".join(md))
Path("INDEX_summary.md").write_text("\n".join(summary) + "\n")
print("\n".join(summary))
