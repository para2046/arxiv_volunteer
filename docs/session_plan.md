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
