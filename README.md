# arxiv_volunteer

Research prototype for **AI-assisted arXiv screening and volunteer support**.

The goal is not to replace human moderators or peer review. The project studies whether agentic systems can help with first-pass scientific triage by extracting claims, checking internal consistency and evidence, and routing uncertain cases to humans.

## Current experiment: controlled paper generation

We first build a controlled benchmark of synthetic research papers. Separate Claude-agent sessions generate papers with known, logged properties so that a screening system can be evaluated against ground truth.

Each generated paper should have:
- a plausible research question and complete paper structure;
- a hidden experiment manifest recording which issues, if any, were intentionally planted;
- matched clean and flawed variants where possible;
- no fabricated real-world citations presented as genuine;
- explicit labels separating synthetic benchmark artifacts from real submissions.

Initial failure families:
1. clean control;
2. unsupported or overclaimed conclusion;
3. internal numerical inconsistency;
4. method/result mismatch;
5. missing evidence for a central claim;
6. citation/evidence mismatch using synthetic references;
7. evaluation leakage or invalid comparison;
8. subtle multi-error cases.

See `prompts/paper_writer_system.md` for the paper-writer agent specification.

## Principle

The benchmark tests whether a reviewer discovers verifiable problems rather than merely producing review-like prose.

**This repository is for research and volunteer-support tooling, not automated acceptance/rejection of real arXiv submissions.**
