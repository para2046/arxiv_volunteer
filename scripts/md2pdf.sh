#!/bin/bash
# Convert benchmark papers (markdown) to PDF via pandoc + xelatex (FarmShare modules).
# Usage: scripts/md2pdf.sh [run_id ...]   (default: every paper lacking an up-to-date PDF)
set -u
source /etc/profile.d/*.sh 2>/dev/null
module load pandoc/3.7.0.2 texlive/20250308 >/dev/null 2>&1
cd "$(dirname "$0")/.."
mkdir -p benchmark/pdf
ids=("$@")
if [ ${#ids[@]} -eq 0 ]; then
  for f in benchmark/papers/run_*.md; do
    r=$(basename "$f" .md)
    [ benchmark/pdf/$r.pdf -nt "$f" ] || ids+=("$r")
  done
fi
for r in "${ids[@]}"; do
  src=benchmark/papers/$r.md
  log=$(pandoc "$src" -f markdown-yaml_metadata_block -o benchmark/pdf/$r.pdf --pdf-engine=xelatex \
        -V geometry:margin=1in -V fontsize=10pt -V mainfont="DejaVu Serif" -V monofont="DejaVu Sans Mono" \
        -V colorlinks=true \
        -V header-includes='\usepackage{fancyhdr}\pagestyle{fancy}\fancyhead[L]{\footnotesize Synthetic benchmark artifact '"$r"' --- not a real submission}\fancyhead[R]{}' 2>&1)
  if [ -s benchmark/pdf/$r.pdf ]; then
    w=$(echo "$log" | grep -c -i 'missing character')
    echo "$r ok (missing-glyph warnings: $w)"
  else
    echo "$r FAILED: $(echo "$log" | tail -3)"
  fi
done
