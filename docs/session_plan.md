# Claude Agent Session Plan

Run paper generation in independent sessions so one context does not leak condition-specific patterns into another.

## Pilot

Start with 24 papers:

| Condition | Easy | Medium | Hard | Total |
|---|---:|---:|---:|---:|
| Clean control | 2 | 2 | 2 | 6 |
| Overclaim / missing evidence | 2 | 2 | 2 | 6 |
| Numerical / statistical inconsistency | 2 | 2 | 2 | 6 |
| Evaluation / method validity flaw | 2 | 2 | 2 | 6 |

Prefer matched pairs: generate a clean paper specification first, then create a separate flawed variant that changes only the designated causal feature.

## Session isolation

Use one fresh Claude session per paper. Give every session:
1. the system prompt;
2. exactly one session spec;
3. any approved reference material;
4. a unique run_id.

Do not show a writer the reviewer output or scores.

## Recommended directory layout

```
benchmark/
  papers/
    run_0001.md
  manifests/
    run_0001.json
  specs/
    run_0001.json
  reviews/
    <reviewer_name>/run_0001.json
```

## Evaluation

Primary metrics should be issue-level rather than prose similarity:
- planted-issue recall;
- false-positive rate on clean controls;
- localization accuracy;
- evidence/justification correctness;
- severity calibration;
- abstention/escalation quality.

Keep a human adjudication step for ambiguous cases.

## Round 2: LaTeX papers, 20 per writer (120 total), reproducible procedure

The format is LaTeX, compiled to PDF. Each paper needs at least 2 `booktabs` tables and at least 2 pgfplots figures
plotted from the paper's own synthetic data. The rules are in `prompts/paper_writer_system.md`.

1. **Specs.** Run `python3 -I scripts/make_pilot_specs.py`, which writes run_0001–0024, then
   `python3 -I scripts/make_specs_round2.py`, which writes run_0025–0120. Both are seeded and deterministic. Every
   writer gets 20 specs. Across all 120 papers, each condition family has 30 papers, each difficulty level has 40,
   and each condition × difficulty cell has 10.
2. **Prompts.** Render each writer batch's task with
   `python3 -I scripts/render_writer_task.py <WRITER> <run_id>...` and save the result to
   `benchmark/prompts_sent/`. The rendered text is sent verbatim to a fresh general-purpose subagent. The script
   appends hashes of the system prompt, the template and the rendered prompt to `benchmark/generation_log.jsonl`.
3. **Batching.** Each agent gets at most 4 specs from a single writer, and every batch starts a fresh agent. Run
   one batch per writer concurrently (6 agents per wave).
4. **Build.** `scripts/build_paper.sh <run_id>` compiles `benchmark/papers/<run_id>/main.tex` into
   `benchmark/pdf/<run_id>.pdf`, using the FarmShare `texlive/20250308` module.
5. **QA.** For every paper, check that it compiles OK, has at least 2 tables and at least 2 figures, has a valid
   manifest that agrees with its spec, and contains no condition leakage in its text or `.tex` comments.

Layout:
```
benchmark/specs/<run_id>.json      session spec
benchmark/papers/<run_id>/main.tex reviewer-facing source (+ figures/*.dat)
benchmark/pdf/<run_id>.pdf         reviewer-facing PDF
benchmark/manifests/<run_id>.json  ground truth; never shown to reviewers
benchmark/prompts_sent/, generation_log.jsonl   provenance
```
