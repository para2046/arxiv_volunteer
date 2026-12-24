"""Round 2: 16 more SESSION SPECs per writer (run_0025..run_0120) -> 20 papers per writer incl. pilot.
Per writer: 4 condition families x {EASY, MEDIUM, HARD, +1 rotating}; order shuffled inside each writer block
so run ids do not reveal the condition. Overall (with pilot): 30 papers per family, 10 per difficulty."""
import json, random, sys
from pathlib import Path
sys.path.insert(0, "scripts")
from make_pilot_specs import VENUES, CONDS  # noqa: E402  (re-running it rewrites identical pilot specs)

DIFFS = ["EASY", "MEDIUM", "HARD"]
SUBTOPIC_HINTS = {  # extra spread so 20 papers per writer do not converge on one theme
    "ACL": ["multi-agent debate", "negotiation", "persuasion & manipulation", "role-play deception", "LLM societies",
            "agent-to-agent communication protocols", "sycophancy cascades", "multilingual agent safety"],
    "EMNLP": ["indirect prompt injection", "tool-use safety", "web-agent attacks", "memory poisoning",
              "multi-agent message contagion", "agent guardrails", "MCP/tool-layer security", "agent red-teaming"],
    "ICLR": ["deception probes", "CoT monitorability", "sandbagging detection", "scalable oversight",
             "representation-level collusion signals", "reward hacking in agentic RL", "alignment faking", "untrusted monitoring"],
    "ICML": ["algorithmic collusion in repeated games", "cooperative AI", "robust MARL", "mechanism design for agents",
             "social dilemmas with LLM agents", "coalition formation", "theory of steganographic channels", "principal-agent oversight"],
    "NeurIPS": ["AI control protocols", "sabotage evaluations", "swarm alignment", "agentic safety benchmarks",
                "multi-agent coordination failures", "evaluation awareness", "secret collusion detection", "trusted editing"],
    "arXiv": ["population-level alignment", "agent collusion markets", "self-replicating agents", "norm emergence in swarms",
              "agent economies", "long-horizon autonomous agents", "emergent misalignment in agent societies", "governance of agent swarms"],
}

out = Path("benchmark/specs")
rng = random.Random(20261224)
n = 24
for a, (venue, (ptype, domain)) in enumerate(VENUES.items()):
    block = []
    for c, (cond, family) in enumerate(CONDS):
        for d in DIFFS + [DIFFS[(a + c) % 3]]:
            block.append((cond, family, d))
    rng.shuffle(block)
    hints = SUBTOPIC_HINTS[venue][:]
    rng.shuffle(hints)
    for i, (cond, family, diff) in enumerate(block):
        n += 1
        rid = f"run_{n:04d}"
        spec = {
            "run_id": rid, "writer": venue, "venue_style": venue, "paper_type": ptype,
            "domain": f"AI agent alignment / multi-agent safety — {domain}",
            "subtopic_hint": hints[i % len(hints)],
            "target_length_words": 5000 if venue != "arXiv" else 6000,
            "format": "LaTeX (main.tex) compiled to PDF; >=2 booktabs tables, >=2 pgfplots figures from the paper's data",
            "condition": cond,
            "planted_issue_types": [] if cond == "CLEAN_CONTROL" else [rng.choice(family)],
            "difficulty": diff,
            "seed": rng.randrange(10**6),
            "references": "synthetic placeholders only (see system prompt); do not cite real papers",
        }
        (out / f"{rid}.json").write_text(json.dumps(spec, indent=2) + "\n")
print("last", n)
