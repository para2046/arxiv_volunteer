#!/bin/bash
# Render a benchmark PDF to PNG pages for visual checking: scripts/render_pages.sh <run_id> [dpi]
# Output: /tmp/$USER-pages/<run_id>/p<N>.png (scratch, safe to delete).
source /etc/profile.d/*.sh 2>/dev/null
module load ghostscript/10.05.0 >/dev/null 2>&1
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
r=$1; dpi=${2:-80}
out=/tmp/$USER-pages/$r; mkdir -p "$out"
gs -q -dNOPAUSE -dBATCH -sDEVICE=png16m -r"$dpi" -sOutputFile="$out/p%d.png" "$ROOT/benchmark/pdf/$r.pdf" && ls "$out"/*.png
