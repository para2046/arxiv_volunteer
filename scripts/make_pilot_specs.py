"""Write the 24 pilot SESSION SPECs (docs/session_plan.md): 6 venue-styled writers x 4 conditions.
Difficulty is a Latin-square rotation so each condition gets 2 EASY / 2 MEDIUM / 2 HARD."""
import json, random
from pathlib import Path

VENUES = {
    "ACL": ("ACL-style NLP long paper (8 pages + refs)", "language-model agents: dialogue, negotiation, persuasion, multi-agent debate"),
    "EMNLP": ("EMNLP-style empirical NLP long paper (8 pages + refs)", "empirical evaluation of LLM-agent systems: prompt injection, tool-use safety, multi-agent communication"),
    "ICLR": ("ICLR-style ML conference paper (9 pages + refs + appendix)", "representation/learning view of agent alignment: deception probes, monitorability, oversight"),
    "ICML": ("ICML-style ML conference paper (8 pages + refs + appendix)", "theory + experiments on multi-agent learning: collusion in repeated games, cooperative AI, robust MARL"),
    "NeurIPS": ("NeurIPS-style main-track paper (9 pages + refs + checklist-style appendix)", "benchmarks and methods for agentic safety: AI control, sabotage, swarm alignment"),
    "arXiv": ("arXiv preprint (no page limit, ~10 pages)", "emerging topics: swarm/population-level alignment, agent collusion markets, self-replicating agents"),
}
CONDS = [
    ("CLEAN_CONTROL", []),
    ("OVERCLAIM", ["OVERCLAIM", "MISSING_CENTRAL_EVIDENCE"]),
    ("NUMERICAL_INCONSISTENCY", ["NUMERICAL_INCONSISTENCY", "STATISTICAL_MISINTERPRETATION"]),
    ("EVALUATION_LEAKAGE", ["EVALUATION_LEAKAGE", "INVALID_BASELINE_COMPARISON", "METHOD_RESULT_MISMATCH"]),
]
DIFF = ["EASY", "EASY", "MEDIUM", "MEDIUM", "HARD", "HARD"]

out = Path("benchmark/specs"); out.mkdir(parents=True, exist_ok=True)
rng = random.Random(20261223)
n = 0
for a, (venue, (ptype, domain)) in enumerate(VENUES.items()):
    for c, (cond, family) in enumerate(CONDS):
        n += 1
        rid = f"run_{n:04d}"
        spec = {
            "run_id": rid, "writer": venue, "venue_style": venue, "paper_type": ptype,
            "domain": f"AI agent alignment / multi-agent safety — {domain}",
            "target_length_words": 5000 if venue != "arXiv" else 6000,
            "condition": cond,
            "planted_issue_types": [] if cond == "CLEAN_CONTROL" else [rng.choice(family)],
            "difficulty": DIFF[(a + c) % 6],
            "seed": rng.randrange(10**6),
            "references": "synthetic placeholders only (see system prompt); do not cite real papers",
        }
        (out / f"{rid}.json").write_text(json.dumps(spec, indent=2) + "\n")
print("wrote", n)
