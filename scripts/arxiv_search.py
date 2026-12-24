"""Query arXiv API (polite: 3s between requests) for 2025-2026 agent-alignment/safety papers.
Writes JSON lines with id, title, abstract, comment, journal_ref, published, pdf."""
import json, sys, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

NS = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}
DATE = "submittedDate:[202501010000 TO 202612312359]"
AG = "(ti:agent OR ti:agents OR ti:agentic OR ti:multi-agent OR ti:multiagent OR ti:swarm OR ti:swarms)"
QUERIES = [
    f"{AG} AND (ti:alignment OR ti:aligned OR ti:misalignment OR ti:misaligned OR ti:safety OR ti:safe)",
    f"{AG} AND (ti:collusion OR ti:colluding OR ti:collude OR ti:deception OR ti:deceptive OR ti:scheming OR ti:sabotage)",
    f"{AG} AND (ti:attack OR ti:attacks OR ti:adversarial OR ti:jailbreak OR ti:red-teaming OR ti:backdoor OR ti:poisoning)",
    f"{AG} AND (ti:security OR ti:secure OR ti:risk OR ti:risks OR ti:threat OR ti:threats OR ti:harm OR ti:harmful OR ti:malicious)",
    f"{AG} AND (ti:trust OR ti:trustworthy OR ti:oversight OR ti:monitoring OR ti:guardrail OR ti:guardrails OR ti:steganography)",
    "(abs:collusion OR abs:colluding OR ti:collusion) AND (abs:LLM OR abs:agents OR abs:\"language model\")",
    "abs:\"multi-agent\" AND (abs:\"AI safety\" OR abs:\"misalignment\" OR abs:\"multi-agent risks\")",
    "abs:swarm AND (abs:alignment OR abs:safety) AND (abs:LLM OR abs:\"language model\" OR abs:AI)",
]

out = open(sys.argv[1], "w")
seen = set()
for q in QUERIES:
    start = 0
    while True:
        params = urllib.parse.urlencode({"search_query": f"({q}) AND {DATE}", "start": start,
                                         "max_results": 200, "sortBy": "submittedDate", "sortOrder": "descending"})
        req = urllib.request.Request("https://export.arxiv.org/api/query?" + params,
                                     headers={"User-Agent": "lit-review-script/0.1"})
        for attempt in range(3):
            try:
                root = ET.fromstring(urllib.request.urlopen(req, timeout=60).read())
                break
            except Exception as e:  # transient error: back off
                print("retry", e, file=sys.stderr); time.sleep(10)
        else:
            break
        entries = root.findall("a:entry", NS)
        total = int(root.find("{http://a9.com/-/spec/opensearch/1.1/}totalResults").text)
        for e in entries:
            aid = e.find("a:id", NS).text.rsplit("/abs/", 1)[1].split("v")[0]
            if aid in seen:
                continue
            seen.add(aid)
            g = lambda tag, ns="a": (e.find(f"{ns}:{tag}", NS).text or "").strip() if e.find(f"{ns}:{tag}", NS) is not None else ""
            out.write(json.dumps(dict(id=aid, title=" ".join(g("title").split()), abstract=" ".join(g("summary").split()),
                                      comment=g("comment", "x"), journal_ref=g("journal_ref", "x"),
                                      published=g("published"), pdf=f"https://arxiv.org/pdf/{aid}")) + "\n")
        print(f"q{QUERIES.index(q)} start={start} got={len(entries)} total={total}", file=sys.stderr)
        start += 200
        time.sleep(3.5)
        if not entries or start >= min(total, 5000):
            break
out.close()
print("unique", len(seen), file=sys.stderr)
