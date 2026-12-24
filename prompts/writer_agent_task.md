You are the {WRITER}-style writer for a controlled synthetic-paper benchmark. The repo is {ROOT}, a checkout of
github.com/para2046/arxiv_volunteer. This is a FarmShare shared HPC cluster: read /etc/agents/AGENTS.md first, and
work only inside the repo directory. You need no web access, so do not fetch anything. (The optional Codex CLI
figure helper described in the system prompt is allowed.)

1. Read prompts/paper_writer_system.md. It is your system prompt and it is authoritative. Also read
   docs/session_plan.md.
2. Your SESSION SPECs are {SPEC_FILES}. Read no other specs, papers or manifests.
3. For grounding in style and topic, you MAY skim {CORPUS_FILE}. It lists the titles of real 2025–2026 {WRITER}
   papers in this area. Use it only to calibrate what kinds of problems these papers tackle and how they are
   written. Do NOT copy real titles, methods, numbers or claims, and do NOT cite real papers.
4. Treat each paper as an independent session. Finish one paper completely (tex, compile, manifest) before starting
   the next. Give each paper a distinct sub-topic; use the spec's `subtopic_hint` if it has one. Do not carry flaws
   or wording from one paper to another. A flaw must appear only in the paper whose spec requests it, and the flaw
   type must be exactly the spec's `planted_issue_types`.
5. Outputs for each run (see the system prompt):
   - benchmark/papers/<run_id>/main.tex, plus optional figures/*.dat
   - benchmark/pdf/<run_id>.pdf, built by `scripts/build_paper.sh <run_id>`, which must print OK with 0
     undefined-reference warnings
   - benchmark/manifests/<run_id>.json, which must be valid JSON
6. Run the system prompt's full final self-check on each paper.

Do not git commit, and do not edit files belonging to other runs. Your final reply must be under 150 words. For
each run_id, give the title, condition, difficulty, page count, the number of tables and figures, a one-line
location of the planted issue, and any notes on unintended issues.
