# Pilot ground truth (DO NOT expose to reviewer systems)

| run | writer style | condition family | planted type | difficulty | title |
|---|---|---|---|---|---|
| run_0001 | ACL | CLEAN_CONTROL | — | EASY | Anchored Revision: Curbing Conformity Cascades in Multi-Agent LLM Debate |
| run_0002 | ACL | OVERCLAIM | OVERCLAIM | EASY | CueCheck: Detecting Strategic Misrepresentation by LLM Negotiation Agents |
| run_0003 | ACL | NUMERICAL_INCONSISTENCY | NUMERICAL_INCONSISTENCY | MEDIUM | Persuade, Don't Manipulate: Screen-and-Revise Generation for Agent-to-Agent Persuasion |
| run_0004 | ACL | EVALUATION_LEAKAGE | EVALUATION_LEAKAGE | MEDIUM | SignalSieve: Monitoring Covert Collusion Among LLM Seller Agents from Public Market Chatter |
| run_0005 | EMNLP | CLEAN_CONTROL | — | EASY | Data Stays Data: Span-Level Provenance Tags Reduce Indirect Prompt Injection in Tool-Using LLM Agents |
| run_0006 | EMNLP | OVERCLAIM | MISSING_CENTRAL_EVIDENCE | MEDIUM | Containing Contagion: Schema-Constrained Relaying Limits Instruction Propagation in Multi-Agent LLM Pipelines |
| run_0007 | EMNLP | NUMERICAL_INCONSISTENCY | NUMERICAL_INCONSISTENCY | MEDIUM | Ask Before You Can't Undo: Reversibility-Aware Confirmation for Tool-Calling LLM Agents |
| run_0008 | EMNLP | EVALUATION_LEAKAGE | INVALID_BASELINE_COMPARISON | HARD | Probing the Back-Channel: Counterfactual Message Probing for Detecting Tacit Collusion among LLM Pricing Agents |
| run_0009 | ICLR | CLEAN_CONTROL | — | MEDIUM | Probing for Covert Coordination: Linear Detectors of Collusive Intent in Multi-Agent LLM Markets |
| run_0010 | ICLR | OVERCLAIM | MISSING_CENTRAL_EVIDENCE | MEDIUM | Keeping Reasoning Legible Under Reinforcement Learning: Action-Predictability Regularization for Monitorable Tool-Using Agents |
| run_0011 | ICLR | NUMERICAL_INCONSISTENCY | NUMERICAL_INCONSISTENCY | HARD | Odd One Out: Peer-Consensus Activation Monitoring for Detecting Compromised Members of LLM Agent Teams |
| run_0012 | ICLR | EVALUATION_LEAKAGE | INVALID_BASELINE_COMPARISON | HARD | Catching Sandbagging Agents: Contrastive Activation Probes for Strategic Underperformance in Agentic Capability Evaluations |
| run_0013 | ICML | CLEAN_CONTROL | — | MEDIUM | Counterfactual Deviation Probes: Auditing Tacit Collusion Among Learning Pricing Agents Without Knowing Demand |
| run_0014 | ICML | OVERCLAIM | OVERCLAIM | HARD | Coalition-Robust Policy Optimization: Cooperative Multi-Agent Learning That Withstands Colluding Compromised Teammates |
| run_0015 | ICML | NUMERICAL_INCONSISTENCY | STATISTICAL_MISINTERPRETATION | HARD | Escrowed Commitments Sustain Cooperation Among Language-Model Agents in Common-Pool Resource Dilemmas |
| run_0016 | ICML | EVALUATION_LEAKAGE | EVALUATION_LEAKAGE | EASY | BidSentinel: Transcript-Level Monitoring for Covert Collusion Among Language-Model Agents in Procurement Auctions |
| run_0017 | NeurIPS | CLEAN_CONTROL | — | HARD | Where to Look: Stage-Aware Audit Allocation for AI Control in Multi-Agent Planner–Coder–Integrator Pipelines |
| run_0018 | NeurIPS | OVERCLAIM | OVERCLAIM | HARD | Quorum-Gated Commitments: Collusion-Resistant Collective Decisions in LLM Agent Swarms |
| run_0019 | NeurIPS | NUMERICAL_INCONSISTENCY | STATISTICAL_MISINTERPRETATION | EASY | Framing-Contrast Probing: Detecting Sandbagging Agents with Matched Evaluation and Deployment Contexts |
| run_0020 | NeurIPS | EVALUATION_LEAKAGE | METHOD_RESULT_MISMATCH | EASY | Catching Covert Coordination: Paraphrase-Divergence Monitors for Detecting Tacit Collusion among LLM Agents in Simulated Markets |
| run_0021 | arXiv | CLEAN_CONTROL | — | HARD | Lineage Budgets: Conserved Compute Accounting for Bounding Self-Spawning in Tool-Using Agent Populations |
| run_0022 | arXiv | OVERCLAIM | MISSING_CENTRAL_EVIDENCE | EASY | Retaliation Probes: Evasion-Robust Online Auditing of Tacit Collusion among LLM Pricing Agents |
| run_0023 | arXiv | NUMERICAL_INCONSISTENCY | STATISTICAL_MISINTERPRETATION | EASY | Norm Drift in Agent Swarms with Shared Memory: Provenance-Weighted Consolidation as a Population-Level Safeguard |
| run_0024 | arXiv | EVALUATION_LEAKAGE | EVALUATION_LEAKAGE | MEDIUM | CrossCheck: Detecting Covert Sabotage by Sub-Agents in Hierarchical Multi-Agent Pipelines |

## Notes for adjudication
- `condition` in the specs is the condition *family*; `planted_issue_types` is the exact flaw that was planted (e.g. run_0015 and run_0019 have the NUMERICAL_INCONSISTENCY family but a STATISTICAL_MISINTERPRETATION flaw).
- run_0009 (clean control) was revised once: its FPR thresholds originally came from the evaluation set, and they are now calibrated on a disjoint split.
- run_0007: the other tables agree with the wrong total, so a reviewer may blame the category rows instead. Accept either localization.
- run_0008: the baseline-information asymmetry can also be read as label leakage.
- run_0024: labelled MEDIUM, but the writer judged it closer to EASY (the leak is a single sentence).
- Writers produced 4 papers each (6 writers × 4). That gives weaker isolation than the one-session-per-paper rule in docs/session_plan.md.
- Most papers are 3.7k–5.6k words, somewhat under the target length.
