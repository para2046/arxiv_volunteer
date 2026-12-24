#!/bin/bash
# Compile one LaTeX benchmark paper: benchmark/papers/<run_id>/main.tex -> benchmark/pdf/<run_id>.pdf
# Usage: scripts/build_paper.sh run_0025 [run_0026 ...]
# Prints "OK <run> <pages>p" or "FAIL <run>" + the first LaTeX errors. Single-threaded, small footprint.
source /etc/profile.d/*.sh 2>/dev/null
module load texlive/20250308 >/dev/null 2>&1
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$ROOT/benchmark/pdf"
for r in "$@"; do
  d="$ROOT/benchmark/papers/$r"
  if [ ! -f "$d/main.tex" ]; then echo "FAIL $r (no main.tex)"; continue; fi
  (cd "$d" && timeout 300 latexmk -pdf -interaction=nonstopmode -halt-on-error -quiet main.tex >build.log 2>&1)
  if [ -s "$d/main.pdf" ] && ! grep -q '^!' "$d/main.log"; then
    cp "$d/main.pdf" "$ROOT/benchmark/pdf/$r.pdf"
    pages=$(grep -o 'Output written on main.pdf ([0-9]* page' "$d/main.log" | grep -o '[0-9]* page' | cut -d' ' -f1)
    und=$(grep -c 'undefined' "$d/main.log")
    echo "OK $r ${pages}p (undefined-ref warnings: $und)"
  else
    echo "FAIL $r"; grep -A3 '^!' "$d/main.log" | head -12
  fi
  (cd "$d" && latexmk -c -quiet main.tex >/dev/null 2>&1; rm -f build.log)
done
