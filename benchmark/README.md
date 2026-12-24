# Pilot benchmark (24 synthetic papers)

These are synthetic benchmark artifacts, **not real submissions**. The topic is AI agent alignment and multi-agent
safety. Six writer agents each wrote 4 papers in one venue's style: ACL, EMNLP, ICLR, ICML, NeurIPS, or an arXiv
preprint. Each writer followed `prompts/paper_writer_system.md`.

- `specs/`: session specs. Generate them with `python3 -I scripts/make_pilot_specs.py`, which uses a Latin-square
  difficulty rotation so that each condition gets 2 EASY, 2 MEDIUM and 2 HARD papers.
- `papers/`: the reviewer-facing papers. Give a reviewer system **only** this directory.
- `manifests/`: the ground truth. `manifests/INDEX.md` has the summary table and the adjudication notes.

Conditions (6 papers each): CLEAN_CONTROL, OVERCLAIM / missing evidence, numerical / statistical inconsistency, and
evaluation / method validity flaw.
