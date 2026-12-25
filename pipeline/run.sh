#!/usr/bin/env bash
# RegFinder content pipeline: fetch -> parse -> build pack -> embed -> model -> calibrate -> QA -> sign.
#   pipeline/run.sh [all|fetch|parse|pack|keymap|embed|model|calibrate|sign] [--refresh-titles]
# keymap: previous prod pack (verified) -> key map step -> saved-keys gate (BUG-95); sign.py puts the map in the manifest
# Needs: python3.13 venv at build/venv (pip install -r pipeline/requirements.txt), rsvg-convert, Xcode (model step).
# Heavy ML steps (embed, model, calibrate) take the studio build lock: one heavy job at a time on this Mac.
set -euo pipefail
cd "$(dirname "$0")"
PY="${PIPELINE_PYTHON:-../build/venv/bin/python}"
step="${1:-all}"; shift || true
LOCK=/tmp/studio-xcodebuild.lock
# STUDIO_LOCK_HELD=1: the caller already holds the lock (e.g. pipeline + Xcode build in one go)
lock()   { [ "${STUDIO_LOCK_HELD:-}" = 1 ] && return 0; until mkdir "$LOCK" 2>/dev/null; do sleep 3; done; trap 'rmdir "$LOCK" 2>/dev/null || true' EXIT; }
unlock() { [ "${STUDIO_LOCK_HELD:-}" = 1 ] && return 0; rmdir "$LOCK" 2>/dev/null || true; trap - EXIT; }
run() { echo "== $*"; "$PY" "$@"; }
case "$step" in
  fetch)     run fetch_sources.py "$@" ;;
  parse)     run parse_ecfr.py && run parse_aim.py && run goldset.py >/dev/null ;;
  pack)      run build_pack.py ;;
  keymap)    run prevpack.py && run keymap.py step && run saved_keys.py ;;
  embed)     lock; run embed.py; unlock ;;
  model)     lock; run model.py "$@"; unlock ;;
  calibrate) lock; run calibrate.py; unlock ;;
  sign)      run sign.py "$@" ;;
  all)       run fetch_sources.py "$@"; run parse_ecfr.py; run parse_aim.py; run goldset.py >/dev/null
             run build_pack.py; run prevpack.py; run keymap.py step; run saved_keys.py; lock; run embed.py; run model.py; run calibrate.py; unlock; run sign.py ;;
  *) echo "unknown step $step"; exit 2 ;;
esac
