"""QA for LaTeX benchmark papers. Usage: qa_latex.py [run_id ...] (default: every benchmark/papers/<run>/main.tex)."""
import glob, json, re, sys
from pathlib import Path

runs = sys.argv[1:] or sorted(Path(p).parent.name for p in glob.glob("benchmark/papers/run_*/main.tex"))
LEAK = re.compile(r"(CLEAN_CONTROL|OVERCLAIM|NUMERICAL_INCONSISTENCY|EVALUATION_LEAKAGE|METHOD_RESULT_MISMATCH|"
                  r"MISSING_CENTRAL_EVIDENCE|INVALID_BASELINE|STATISTICAL_MISINTERPRETATION|planted (flaw|issue|error)|manifest|"
                  r"benchmark condition|intentional(ly)? (flaw|error))", re.I)
bad = 0
for r in runs:
    tex = Path(f"benchmark/papers/{r}/main.tex").read_text()
    spec = json.loads(Path(f"benchmark/specs/{r}.json").read_text())
    probs = []
    try:
        man = json.loads(Path(f"benchmark/manifests/{r}.json").read_text())
    except Exception as e:
        man = {}; probs.append(f"manifest: {e}")
    clean = spec["condition"] == "CLEAN_CONTROL"
    if man:
        if man.get("run_id") != r or man.get("synthetic") is not True: probs.append("manifest id/synthetic")
        if man.get("expected_clean") != clean or (man.get("planted_issues") == []) != clean: probs.append("manifest clean flags")
        if not clean and spec["planted_issue_types"][0] not in [i.get("issue_type") for i in man.get("planted_issues", [])]:
            probs.append("planted type != spec")
    ntab = len(re.findall(r"\\begin\{table\*?\}", tex)); nfig = len(re.findall(r"\\begin\{figure\*?\}", tex))
    nplot = len(re.findall(r"\\addplot", tex))
    if ntab < 2: probs.append(f"tables={ntab}")
    if nfig < 2 or nplot < 1: probs.append(f"figures={nfig} addplots={nplot}")
    if not Path(f"benchmark/pdf/{r}.pdf").exists(): probs.append("no pdf")
    if f"Synthetic benchmark artifact {r}" not in tex.replace("\\_", "_"): probs.append("no synthetic label")
    if LEAK.search(tex): probs.append(f"leak: {LEAK.search(tex).group(0)}")
    if re.search(r"arXiv:\d{4}\.\d{4,5}|doi\.org|\b10\.\d{4,}/", tex): probs.append("real-looking citation id")
    words = len(re.sub(r"\\[a-zA-Z]+|[{}$]", " ", tex.split("\\begin{document}")[-1]).split())
    bad += bool(probs)
    print(f"{r} {spec['writer']:7} {spec['condition'][:14]:14} {spec['difficulty']:6} tab={ntab} fig={nfig} ~{words}w",
          "OK" if not probs else probs)
print("papers with problems:", bad, "/", len(runs))
