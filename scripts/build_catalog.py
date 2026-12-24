"""Parse downloaded venue listings into one catalog (JSON lines) of all papers."""
import html, json, re, sys
from pathlib import Path

raw = Path(sys.argv[1])
out = open(sys.argv[2], "w")

def emit(venue, year, title, url, track=""):
    title = html.unescape(re.sub(r"\s+", " ", title)).strip()
    if title:
        out.write(json.dumps(dict(venue=venue, year=year, title=title, url=url, track=track)) + "\n")

# ACL Anthology bibs
for bib in sorted(raw.glob("20*.bib")):
    year, vol = bib.stem.split(".")
    venue = "EMNLP" if "emnlp" in vol else "ACL"
    text = bib.read_text(errors="ignore")
    for entry in text.split("@inproceedings")[1:]:
        t = re.search(r'title = "(.*?)",\n', entry, re.S)
        u = re.search(r'url = "(.*?)"', entry)
        if t and u and not u.group(1).rstrip("/").endswith(".0"):
            title = re.sub(r"[{}]", "", t.group(1))
            emit(venue, int(year), title, u.group(1), vol)

# ICLR proceedings
for y in (2025, 2026):
    h = (raw / f"iclr{y}.html").read_text(errors="ignore")
    for href, t in re.findall(r'href="(/paper_files/paper/\d+/hash/[^"]*-Abstract-Conference\.html)"[^>]*>([^<]*)', h):
        emit("ICLR", y, t, "https://proceedings.iclr.cc" + href)

# NeurIPS / ICML virtual sites
for conf, host in (("NeurIPS", "neurips.cc"), ("ICML", "icml.cc")):
    for y in (2025, 2026):
        p = raw / f"{conf.lower()}{y}.html"
        if not p.exists():
            continue
        h = p.read_text(errors="ignore")
        seen = set()
        for href, t in re.findall(r'<a href="(/virtual/\d+/poster/\d+)">([^<]*)', h):
            if href not in seen:
                seen.add(href)
                emit(conf, y, t, f"https://{host}" + href)
