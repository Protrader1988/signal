#!/usr/bin/env bash
# Dec 15 replace rule for the Bronx briefs. Usage: regen_briefs.sh <final_dir> <brief keys...>
# Builds every brief in <final_dir>.staging, checks it (exit 0 from both brief runs; brief files, index.json and briefs.csv
# non-empty and in agreement), then swaps it in through guard.commit_dir (which also refuses a collapse of more than 25%).
# On any failure <final_dir> is left byte-identical, the staging folder is dropped, and the script exits non-zero.
set -u
cd "$(dirname "$0")/../.."
FINAL="$1"; shift
L="${BRIEF_LOG_DIR:-/tmp}"
STG="$FINAL.staging"; rm -rf "$STG"; mkdir -p "$STG"          # staging only, never the live folder
cp -p "$FINAL"/acceptance.json "$STG"/ 2>/dev/null
BRIEFS_OUT="$STG" node bounty/engine/brief.mjs --top 20 > "$L"/full_top.log 2>&1; TOPRC=$?
BRIEFS_OUT="$STG" node bounty/engine/brief.mjs "$@" > "$L"/full_keys.log 2>&1; KEYRC=$?
FAIL=""
if [ "$TOPRC" != 0 ] || [ "$KEYRC" != 0 ]; then FAIL="brief generation exited $TOPRC / $KEYRC"
elif ! python3 -c "
import csv, json, os, sys
d = sys.argv[1]; md = [f for f in os.listdir(d) if f.endswith('.md')]
idx = json.load(open(os.path.join(d, 'index.json'))); rows = list(csv.DictReader(open(os.path.join(d, 'briefs.csv'))))
sys.exit(0 if md and len(idx) == len(rows) == len(md) else 1)" "$STG" 2>/dev/null; then FAIL="staged briefs failed their checks (brief files, index.json and briefs.csv must agree and be non-empty)"
elif ! python3 -c "import sys; sys.path.insert(0, 'bounty/guard'); import guard; guard.commit_dir(sys.argv[1], 'full_run', 'briefs')" "$FINAL" >> "$L"/full_keys.log 2>&1; then FAIL="replace guard refused the swap (see "$L"/full_keys.log)"
fi
if [ -n "$FAIL" ]; then
  rm -rf "$STG"
  echo "BRIEF GENERATION FAILED ($FAIL): the live briefs are untouched" | tee -a "$L"/full_keys.log
  echo "Error: $FAIL; live briefs untouched" >> "$L"/full_keys.log
  exit 5
fi
echo "briefs replaced: $(ls "$FINAL"/*.md | wc -l) brief files"
