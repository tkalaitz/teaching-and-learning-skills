#!/bin/sh
# Usage: print_pdf.sh in.html out.pdf   (run from the folder that holds the html and its images)
IN="$1"; OUT="$2"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu \
  --no-pdf-header-footer --export-tagged-pdf --generate-pdf-document-outline \
  --print-to-pdf="$OUT" "file://$(cd "$(dirname "$IN")" && pwd)/$(basename "$IN")"
