# Real-paper corpus: AI agent alignment, multi-agent / swarm safety, agent collusion (2025–2026)

A collection of real, published papers, gathered alongside the synthetic benchmark. It can serve as a topical
reference set of genuine papers for screening experiments.

## Scope
Papers on AI agent alignment, multi-agent and swarm alignment, collusion between agents, and related agent-safety
issues: deception, scheming, sabotage, multi-agent attacks and security, prompt injection against agents, agent
red-teaming, oversight and monitoring, and cooperative-AI / social-dilemma safety.

Venues: ACL, EMNLP (main, Findings, industry, demos), ICLR, ICML (incl. position papers), NeurIPS (main, D&B /
E&D, position). Papers found on arXiv but not in any of those accepted lists are filed under **arXiv**.

## Pipeline (`scripts/`)
1. `build_catalog.py`: parses the official title listings into `catalog_all.jsonl`. The sources are the ACL
   Anthology volume bibs, proceedings.iclr.cc, and the neurips.cc / icml.cc virtual-site paper lists.
   OpenReview is **not** used, because it sits behind a bot challenge.
2. `topic_filter.py`: regex pre-filter on titles.
3. `arxiv_search.py`: arXiv API queries for 2025–2026, run at a polite rate (3.5 s between requests).
4. `merge.py`, `title_lookup.py`: match arXiv papers to venue listings by normalized title. A paper that is in
   a venue list goes to that venue's folder; everything else goes to arXiv.
5. One curation agent per conference reviewed the candidates, dropped off-topic hits, and scanned the full
   listings for papers the filter missed. Its decisions, each with a reason, are in `agents/result_<Venue>.jsonl`
   (gitignored). Per-venue helpers: `build_result_emnlp.py`, `icml_curate.py`, `neurips/`.
6. `integrate.py` → `download.py` → `finalize.py`: fold in the agent decisions, download the PDFs, and write
   the indexes.

PDF sources: ACL Anthology for ACL/EMNLP, proceedings.iclr.cc for ICLR, PMLR v267/v306 for ICML, and arXiv for
NeurIPS (its proceedings were not yet published) and for arXiv-only papers.

## Outputs
- `papers.jsonl`: the master list (venue, year, title, url, arxiv id, abstract where known, agent reason).
- `corpus/index.csv`, `corpus/<Venue>.md`: human-readable indexes.
- The PDFs are kept on FarmShare under `papers/<Venue>/<Year>/` and are not in git (about 10 GB).

## Caveats
- The arXiv-only set (~2.7k papers) was selected by regex on titles and abstracts. It was not curated by an
  agent, so it is noisier than the venue sets.
- Rows tagged "borderline" in the agent `reason` field are judgment calls, such as cyber-capability benchmarks,
  safe MARL, and general LLM deception papers.
- 23 NeurIPS papers have no non-OpenReview PDF. They are indexed but not downloaded.
