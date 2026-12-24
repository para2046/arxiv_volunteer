"""Render the exact writer-agent task prompt for a batch and append it to benchmark/generation_log.jsonl.
Usage: render_writer_task.py <WRITER> <run_id> [<run_id> ...]   -> prints the prompt to stdout.
Logged per batch: timestamp, writer, run_ids, sha256 of the system prompt, task template, and rendered prompt."""
import datetime, hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
writer, runs = sys.argv[1], sys.argv[2:]
tmpl = (ROOT / "prompts/writer_agent_task.md").read_text()
system = (ROOT / "prompts/paper_writer_system.md").read_text()
for r in runs:
    spec = json.loads((ROOT / f"benchmark/specs/{r}.json").read_text())
    assert spec["writer"] == writer, (r, spec["writer"])
prompt = (tmpl.replace("{WRITER}", writer).replace("{ROOT}", str(ROOT))
          .replace("{SPEC_FILES}", ", ".join(f"benchmark/specs/{r}.json" for r in runs))
          .replace("{CORPUS_FILE}", f"corpus/{writer}.md" + (" (first ~300 lines only)" if writer == "arXiv" else "")))
h = lambda s: hashlib.sha256(s.encode()).hexdigest()[:16]
with open(ROOT / "benchmark/generation_log.jsonl", "a") as f:
    f.write(json.dumps({"time": datetime.datetime.now().isoformat(timespec="seconds"), "writer": writer, "runs": runs,
                        "system_prompt_sha": h(system), "task_template_sha": h(tmpl), "prompt_sha": h(prompt),
                        "agent": "Claude Code general-purpose subagent"}) + "\n")
print(prompt)
