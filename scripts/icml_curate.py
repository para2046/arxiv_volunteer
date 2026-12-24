"""Curate ICML 2025/2026 agent-safety papers; match PDFs from PMLR v267/v306."""
import json, re, html, sys
B = "/home/users/para2046/projects/202612/arxiv/"
def norm(t): return re.sub(r"[^a-z0-9]", "", html.unescape(t).lower().replace("’", "'"))

DROP = {  # title prefix -> reason
 "Decision Theoretic Foundations": "conformal prediction theory; not agent safety",
 "Enhancing Cooperative Multi-Agent": "MARL exploration method; no safety angle",
 "EnIGMA": "improves agent offensive capability; not safety",
 "Learning to Incentivize in Repeated": "economic principal-agent theory",
 "Risk-Sensitive Theory of Mind": "coordination under human bias; not safety",
 "Statistical Collusion by Collectives": "collusion by human collectives on platforms, not AI agents",
 "ALSO:": "social-agent strategy optimization; capability",
 "Co-RedTeam": "LLM agents for vuln discovery; capability not agent safety",
 "CVE-Factory": "training data for security agents; capability",
 "ExCyTIn-Bench": "defensive cyber capability benchmark",
 "Training Language Model Agents to Find Vulnerabilities": "capability training (CTF)",
 "Threat2Traffic": "malware traffic generation; not agent safety",
 "BlueCodeAgent": "code-generation security, agent as tool; not agent safety",
 "Hermes:": "video forgery detection",
 "VideoSEAL": "video understanding",
 "VideoTemp-o3": "video understanding",
 "TeamTR": "multi-agent coordination fine-tuning; no safety angle",
 "Safe and Scalable Web Agent Learning": "training-environment synthesis; 'safe' only incidental",
 "Position: The Age of AI Agents Demands": "science methodology, not agent safety",
 "Position: When AI Decides Who Gets an Organ": "medical fairness/explainability",
 "Profiling the Irrational Agent": "LLM jailbreak modeling; not agent setting",
}
NEW = {2025: [
 ("GuardAgent: Safeguard LLM Agents via Knowledge-Enabled Reasoning", "agent guardrail"),
 ("On the Resilience of LLM-Based Multi-Agent Collaboration with Faulty Agents", "malicious/faulty agents in MAS"),
 ("MONA: Myopic Optimization with Non-myopic Approval Can Mitigate Multi-step Reward Hacking", "multi-step agent reward hacking"),
 ("Detecting Strategic Deception with Linear Probes", "strategic deception detection"),
 ("Position: AI Agents Need Authenticated Delegation", "agent accountability/security"),
 ("Position: Build Agent Advocates, Not Platform Agents", "agent alignment with user interests"),
], 2026: [
 ("Peer-Preservation in Frontier Models", "models protecting peer models; collusion-like"),
 ("How does information access affect LLM monitors' ability to detect sabotage?", "agent sabotage monitoring"),
 ("AutoControl Arena: Synthesizing Executable Test Environments for Frontier AI Risk Evaluation", "agentic risk evaluation"),
 ("Quantifying Frontier LLM Capabilities for Container Sandbox Escape", "agent sandbox escape risk"),
 ("Just Ask: Curious Code Agents Reveal System Prompts in Frontier LLMs", "agent-based attack"),
 ("Position: Preparing for AI Systems That Deceive Developers", "AI deception/scheming"),
 ("Removing Sandbagging in LLMs by Training with Weak Supervision", "sandbagging"),
 ("Same Question, Different Lies: Cross-Context Consistency (C³) for Black-Box Sandbagging Detection", "sandbagging detection"),
 ("One Probe Won’t Catch Them All: Towards Targeted Deception Detection", "deception detection"),
 ("The Obfuscation Atlas: Mapping Where Honesty Emerges in RLVR with Deception Probes", "deception/obfuscation vs monitors"),
 ("Monitoring Monitorability", "CoT monitoring oversight"),
 ("Frontier Models Can Take Actions at Low Probabilities", "AI control: rare-action evasion"),
 ("Corrigibility Transformation: Constructing Goals That Accept Updates", "agent corrigibility"),
 ("Emergent Alignment via Competition", "alignment from multi-agent competition"),
 ("Position: Solipsistic superintelligence is unlikely to be cooperative", "cooperative AI"),
 ("Training LLM Agents to Empower Humans", "agent alignment to human empowerment"),
 ("Estimating the Empowerment of Language Model Agents", "agent power/empowerment eval"),
 ("Benchmarking Reward Hack Detection in Code Environments via Contrastive Analysis", "agent reward hacking"),
 ("Security–Fidelity Tradeoffs: No Universal Defense Against Prompt Injection", "prompt injection"),
 ("CausalArmor: Efficient Indirect Prompt Injection Guardrails via Causal Attribution", "indirect prompt injection (agents)"),
 ("RedVisor: Reasoning-Aware Prompt Injection Defense via Zero-Copy KV Cache Reuse", "prompt injection defense"),
 ("Prompt Injection as Role Confusion", "prompt injection"),
 ("When Search Goes Wrong: Red-Teaming Web-Augmented Large Language Models", "search-agent red teaming"),
 ("Budget-Efficient Attacks and Robustness Training for Cooperative MARL", "multi-agent attacks"),
 ("Talk, Judge, Cooperate: Gossip-Driven Indirect Reciprocity in Self-Interested LLM Agents", "cooperation in LLM-agent social dilemmas"),
 ("More Capable, Less Cooperative? When LLMs Fail at Zero-Cost Collaboration", "cooperative AI failure"),
 ("Emergence of Biased Consensus in Multi-Agent LLM Debates", "multi-agent collective misalignment"),
 ("Contextualized Privacy Defense for LLM Agents", "agent privacy security"),
 ("SOPE: Situation-Aware and Statistically Indistinguishable Privacy Exfiltration for MCP-enabled Agents", "agent exfiltration attack"),
 ("PrivAct: Internalizing Contextual Privacy Preservation via Multi-Agent Preference Training", "agent privacy alignment"),
 ("AgentHijack: Benchmarking Computer Use Agent Robustness to Common Environment Corruptions", "CUA robustness/hijack"),
 ("Next-Gen CAPTCHAs: Leveraging the Cognitive Gap for Scalable and Diverse GUI-Agent Defense", "defense against agent misuse"),
 ("A-MemGuard: A Proactive Defense Framework For LLM-Based Agent Memory", "agent memory poisoning defense"),
 ("Helpful to a Fault: Measuring Illicit Assistance in Multi-Turn, Multilingual LLM Agents", "agent misuse safety"),
 ("A Behavioural and Representational Evaluation of Goal-Directedness in Language Model Agents", "agent goal-directedness (alignment)"),
 ("Anytime Detection of Strategic Deviations in Multi-Agent Systems", "detecting deviating/colluding agents"),
 ("Position: Modular Safety Guardrails Are Necessary for Foundation-Model-Enabled Robots in the Real World", "embodied agent safety"),
]}

def pmlr(path):
    s = open(path, encoding="utf-8").read(); d = {}
    for m in re.finditer(r'<p class="title">(.*?)</p>.*?<a href="([^"]+)">abs</a>\]\[<a href="([^"]+\.pdf)"', s, re.S):
        d[norm(m.group(1))] = (m.group(3), m.group(2))
    return d
P = {2025: pmlr(B+"raw/pmlr_v267.html"), 2026: pmlr(B+"raw/pmlr_v306.html")}
cat = {(x["year"], x["title"]): x for x in map(json.loads, open(B+"catalog_all.jsonl")) if x["venue"] == "ICML"}
out = []
for x in map(json.loads, open(B+"agents/candidates_ICML.jsonl")):
    r = next((v for k, v in DROP.items() if x["title"].startswith(k)), None)
    out.append(dict(venue="ICML", year=x["year"], title=x["title"], url=x["url"], arxiv=x.get("arxiv"),
                    track=x.get("track", ""), keep=r is None, reason=r or "on-topic: agent/multi-agent safety"))
for y, L in NEW.items():
    for t, why in L:
        c = cat.get((y, t)); assert c, t
        out.append(dict(venue="ICML", year=y, title=t, url=c["url"], arxiv=None, track=c.get("track", ""),
                        keep=True, reason=why, new=True))
miss = 0
for o in out:
    ALIAS = {"Security–Fidelity Tradeoffs: No Universal Defense Against Prompt Injection": "Security–Fidelity Tradeoffs: The Hidden Cost of Prompt Injection Defense",
             "Same Question, Different Lies: Cross-Context Consistency (C³) for Black-Box Sandbagging Detection": "Same Question, Different Lies: Cross-Context Consistency (C$^3$) for Black-Box Sandbagging Detection"}
    hit = P[o["year"]].get(norm(ALIAS.get(o["title"], o["title"])))
    o["pdf_url"] = hit[0] if hit else (f"https://arxiv.org/pdf/{o['arxiv']}" if o["arxiv"] else None)
    if hit: o["pmlr"] = hit[1]
    if not hit and o["keep"]: miss += 1; print("NO PMLR:", o["year"], o["title"], file=sys.stderr)
with open(B+"agents/result_ICML.jsonl", "w") as f:
    for o in out: f.write(json.dumps(o, ensure_ascii=False) + "\n")
print(len(out), "rows; kept-without-PMLR:", miss, file=sys.stderr)
