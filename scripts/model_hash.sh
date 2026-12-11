#!/bin/sh
# Tree hash of a compiled Core ML model directory: sha256 over "<sha256>  ./<path>" lines of every file, sorted by path.
# Used by pipeline/model.py (writes pipeline/model.lock.json) and scripts/embed_pack.sh (refuses a model that differs).
set -eu
cd "$1"
find . -type f ! -name '.*' | LC_ALL=C sort | while IFS= read -r f; do /usr/bin/shasum -a 256 "$f"; done \
  | /usr/bin/shasum -a 256 | cut -d' ' -f1
