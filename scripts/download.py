"""Download PDFs listed in papers.jsonl into papers/<Venue>/<Year>/.
Usage: download.py <venue-filter: all|arXiv|venues>
Resumable (skips existing files); polite delays per host."""
import json, re, sys, time, urllib.request
from pathlib import Path

DELAY = {"arxiv.org": 3.5, "aclanthology.org": 1.0, "proceedings.iclr.cc": 1.0}


def pdf_url(p):
    if p.get("pdf_url"):
        return p["pdf_url"]
    if p["venue"] in ("ACL", "EMNLP") and "aclanthology.org" in p["url"]:
        return p["url"].rstrip("/") + ".pdf"
    if p["venue"] == "ICLR" and "proceedings.iclr.cc" in p["url"]:
        return p["url"].replace("/hash/", "/file/").replace("-Abstract-Conference.html", "-Paper-Conference.pdf")
    if p.get("arxiv"):
        return f"https://arxiv.org/pdf/{p['arxiv']}"
    return None


def fname(p):
    t = re.sub(r"[^\w\- ]", "", p["title"])[:90].strip().replace(" ", "_")
    return f"{t}__{p['arxiv']}.pdf" if p.get("arxiv") else f"{t}.pdf"


def main(which, skip_host=None):
    P = [json.loads(l) for l in open("papers.jsonl")]
    missing = []
    for p in P:
        if which == "arXiv" and p["venue"] != "arXiv": continue
        if which == "venues" and p["venue"] == "arXiv": continue
        url = pdf_url(p)
        d = Path("papers") / p["venue"] / str(p["year"]); d.mkdir(parents=True, exist_ok=True)
        f = d / fname(p)
        if f.exists() and f.stat().st_size > 1000: continue
        if not url:
            missing.append(p); continue
        host = url.split("/")[2]
        if skip_host and host == skip_host:
            continue
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "lit-review-script/0.1"}), timeout=120).read()
            if data[:4] == b"%PDF":
                f.write_bytes(data)
            else:
                missing.append(p); print("not pdf", url, flush=True)
        except Exception as e:
            missing.append(p); print("fail", url, e, flush=True)
        time.sleep(DELAY.get(host, 2.0))
    with open(f"missing_pdfs_{which}.jsonl", "w") as m:
        m.writelines(json.dumps(p) + "\n" for p in missing)
    print("done; missing", len(missing), flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
