#!/usr/bin/env bash
# Print <folder>/memo.html to <folder>/memo.pdf with headless Chrome or Chromium and report the page count.
# Set CHROME to the browser's path if it is not found automatically.
set -e
dir="${1:?usage: render.sh <prospect-folder>}"
dir="$(cd "$dir" && pwd)"
html="$dir/memo.html"
pdf="$dir/memo.pdf"
[ -f "$html" ] || { echo "no memo.html in $dir (run build_html.py first)"; exit 1; }

chrome="${CHROME:-}"
if [ -z "$chrome" ]; then
  for c in \
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
    "/Applications/Chromium.app/Contents/MacOS/Chromium" \
    "$(command -v google-chrome 2>/dev/null || true)" \
    "$(command -v chromium 2>/dev/null || true)" \
    "$(command -v chromium-browser 2>/dev/null || true)"; do
    if [ -n "$c" ] && [ -x "$c" ]; then chrome="$c"; break; fi
  done
fi
[ -n "$chrome" ] || { echo "Chrome or Chromium not found. Set CHROME=/path/to/browser and run again."; exit 1; }

"$chrome" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=5000 \
  --print-to-pdf="$pdf" "file://$html" >/dev/null 2>&1

pages=""
if command -v mdls >/dev/null 2>&1; then
  pages="$(mdls -raw -name kMDItemNumberOfPages "$pdf" 2>/dev/null || true)"
fi
case "$pages" in
  ''|*[!0-9]*) pages="$(strings "$pdf" | grep -c '/Type /Page$' || true)" ;;
esac
echo "wrote $pdf (pages: $pages)"
case "$pages" in
  ''|*[!0-9]*) ;;
  *) if [ "$pages" -gt 2 ]; then echo "OVER TWO PAGES: cut words in memo.md, rebuild and render again"; fi ;;
esac
