#!/usr/bin/env bash
# One consistent regeneration (Muse 2026-12-06 item 4): every brief built in ONE run from current inputs, then every
# acceptance suite run against that same output; the record carries the input hashes so it verifies one vintage.
set -u
cd "$(dirname "$0")/../.."
# Dec 15 guards: the input diff and the input-size check come first; a trip stops the run before any work and writes nothing.
if [ -z "${BOUNTY_GUARD_JOB:-}" ]; then exec python3 bounty/guard/guard.py run full_run -- bash "$0" "$@"; fi
python3 bounty/guard/guard.py preflight full_run --quiet > /tmp/full_guard_pre.md 2>&1 || true
OUT=bounty/data/acceptance_run.md
ACC="2030150019 2026000096+2026000099+2026000100 2025260048"        # Job 9 acceptance cases
# Briefs at finder scale (Muse Job 12, item 3): every finder candidate with a real price (listing ask, letter or off-market figure, not the
# DOF market-value proxy) inside the $150/BSF screen / track line (two lines, Dec 18) is briefed in the same run.
FINDER=$(python3 -c "
import csv
for r in csv.DictReader(open('bounty/data/finder_candidates.csv')):
    try: p = float(r['price_per_bsf'])
    except: continue
    if r['price_basis'] not in ('', 'DOF market value (proxy)') and p <= 150: print(r['bbls'])
" 2>/dev/null | tr '\n' ' ')
# brief keys on record = files on disk + files in the last commit (a crashed run that deleted the folder cannot shrink the set)
# Dec 17 (Part B4): every resolved, priceable Bronx listing carries a brief (365 E 197th St had none: listings were not a key source)
LISTED=$(python3 -c "
import csv
for r in csv.DictReader(open('bounty/inbox/listings.csv')):
    if (r.get('town') or '').strip().lower() in ('bronx', 'the bronx') and r.get('bbl_resolved') and not (r.get('screen') or '').startswith(('NO RESIDENTIAL', 'UNRESOLVED')): print(r['bbl_resolved'])")
keys=$( ( (ls bounty/data/briefs/*.md 2>/dev/null; git ls-tree --name-only HEAD bounty/data/briefs/ 2>/dev/null | grep '\.md$') | xargs -n1 basename | sed 's/\.md$//; s/_/+/g'; for k in $ACC $FINDER $LISTED $(cat bounty/data/offmarket/promote.txt 2>/dev/null); do echo $k; done) | sort -u | tr '\n' ' ')
started=$(date -u +%FT%TZ)
CODE=$(git rev-parse --short HEAD); TREE=$(git diff --quiet HEAD -- bounty/engine bounty/envelope bounty/rules bounty/guard site/envelope && echo "clean committed tree for engine, envelope and rules" || echo "UNCOMMITTED engine/rules changes present")
node bounty/envelope/brief_test.mjs > bounty/data/briefs_test.log 2>&1   # the Job 8 gate first: it writes acceptance.json, which sets the banner
# Dec 15 replace rule: the briefs are rebuilt in bounty/data/briefs.staging and swapped in only after the build exits 0
# and its index, csv and brief files check out; on any failure the live folder stays byte-identical and this run fails.
node bounty/engine/coverage.mjs > /tmp/full_cov.log 2>&1
BRIEF_FAIL=""; bash bounty/engine/regen_briefs.sh bounty/data/briefs $keys > /tmp/full_regen.log 2>&1 || BRIEF_FAIL="$(tail -1 /tmp/full_regen.log)"
node bounty/engine/portfolio.mjs > /tmp/portfolio.log 2>&1 || echo "portfolio build failed" >> /tmp/full_keys.log
BRIEF_CRASH=""; grep -q "^\(ReferenceError\|TypeError\|SyntaxError\|Error\)" /tmp/full_top.log /tmp/full_keys.log && BRIEF_CRASH=1
{
  echo "# BOUNTY acceptance run: one vintage"
  echo
  cat /tmp/full_guard_pre.md 2>/dev/null
  echo
  echo "Started $started · finished $(date -u +%FT%TZ) · code $(git rev-parse --short HEAD)$(git diff --quiet -- bounty/engine site/envelope || echo ' + uncommitted engine changes')"
  echo
  echo "$(cat /tmp/full_cov.log)"
  echo
  echo "Inputs (sha256, first 12):"
  for f in bounty/inbox/rent_schedule.csv bounty/inbox/market_rents.csv bounty/inbox/deal_inputs.csv bounty/inbox/status.csv bounty/inbox/letters_log.csv bounty/engine/brief_config.json bounty/engine/cost_params.json bounty/engine/subsidy_params.json bounty/snapshot/manifest.json; do
    echo "- $f $(sha256sum $f | cut -c1-12)"; done
  echo
  echo "$(python3 -c "
import csv, os
R = list(csv.DictReader(open('bounty/data/finder_candidates.csv')))
have = {f[:-3].replace('_', '+') for f in os.listdir('bounty/data/briefs') if f.endswith('.md')}
def p(r):
    try: return float(r['price_per_bsf'])
    except: return None
real = [r for r in R if r['price_basis'] not in ('', 'DOF market value (proxy)') and p(r) is not None and p(r) <= 150]
proxy = [r for r in R if r['price_basis'] == 'DOF market value (proxy)' and p(r) is not None and p(r) <= 150]
om = set()
try:
    om = {r['key'] for r in csv.DictReader(open('bounty/data/offmarket/index.csv'))}
except Exception: pass
ps = {r[\"bbls\"] for r in proxy}
print(f'Briefs coverage (finder, {len(R):,} candidate lot sets): {sum(1 for r in real if r[\"bbls\"] in have)} of {len(real)} lot sets with a real price inside the \$150 screen / track line carry a live brief. {len(ps):,} lot sets pass on the DOF proxy: {len(ps & have):,} carry a live brief + {len(ps & om):,} an off-market brief = {len(ps & (have | om)):,} ({len(ps - have - om)} without). The off-market index holds {len(om):,} rows ({len(om - ps)} not in the current finder).')
B = list(csv.DictReader(open('bounty/data/briefs/briefs.csv')))
import collections as C
v = C.Counter(b['recommendation'] for b in B if b['recommendation']); nr = [b for b in B if not b['recommendation']]
k = [b for b in nr if 'KILLED' in (b.get('state', '') + b.get('status', ''))]
print(f'Brief count reconciliation: {len(have)} brief files = {len(B)} briefs.csv rows = {sum(v.values())} with a verdict ({v[\"PURSUE\"]} PURSUE, {v[\"IN-SCREEN\"]} IN-SCREEN, {v[\"OVER-SCREEN\"]} OVER-SCREEN, {v[\"PASS\"]} PASS) + {len(nr)} without ({\", \".join(b[\"state\"] or b[\"status\"] for b in nr)}). The portfolio lists {len(B) - len(k)} live briefs: all but the {len(k)} KILLED.')
")"
  echo
  echo "Briefs generated in this run: $(ls bounty/data/briefs/*.md | wc -l) (finder top 20 + every brief key on record + the Job 9 acceptance cases), all at $(head -c 0 /dev/null)$(grep -h -m1 '^Generated' bounty/data/briefs/*.md | cut -c11-26 | sort -u | tr '\n' ' ')UTC"
  echo
  [ -n "$BRIEF_CRASH" ] && echo "FAIL  brief generation crashed: $(grep -h -m1 -E '^(ReferenceError|TypeError|SyntaxError|Error)' /tmp/full_top.log /tmp/full_keys.log | head -1) (no silent failures)"
  echo '```'
  for t in brief_test.mjs job9_test.mjs job10_test.mjs job11_test.mjs job13_test.mjs job14_test.mjs acceptance.test.mjs snapshot.test.mjs zola_test.mjs livemap_test.mjs; do echo "== $t"; out=$(node bounty/envelope/$t 2>&1); rc=$?; echo "$out" | grep -E "^(PASS|FAIL|NOT YET)|ACCEPTANCE|PASS$|FAILED"; [ $rc -ne 0 ] && echo "FAIL  $t exited $rc: $(echo "$out" | grep -m1 -E "Error|error" | cut -c1-160) (no silent failures)"; done
  echo "== expansion zoning rule"; node bounty/engine/expansion_coverage.mjs 2>&1 | grep -E "^(PASS|FAIL)"
  echo "== input_register.mjs (Job 16)"; node bounty/engine/input_register.mjs 2>&1 | grep -E "^(PASS|FAIL)|^REGISTER"
  python3 bounty/engine/evaluated_live.py   # Dec 26: supersede handling, live rows of evaluated.csv
  python3 bounty/engine/big_sites.py   # Dec 17 unit rule: big-site list re-issued on lawful counts each run
  for t in letter_gate_test ledger_test finder_test watcher_test corrections_test lowdensity_test town_price_test town_build_test yimby_test expansion_town_test ui_test finder_helper_test schema_test guard_test scope_test doctrine_test append_test units_test legit_audit evaluated_live_test; do echo "== $t.py"; out=$(python3 bounty/envelope/$t.py 2>&1); rc=$?; echo "$out" | grep -E "^(PASS|FAIL|NOT YET)|PASS|FAILED"; [ $rc -ne 0 ] && echo "FAIL  $t.py exited $rc: $(echo "$out" | grep -m1 -E "Error|error" | cut -c1-160) (no silent failures)"; done
  # Dec 26: map_test.py (Job 3) back in the run. cdnjs is refused by some proxies, so leaflet 1.9.4 (the version the page loads) comes from the npm registry and the test serves it locally (LEAFLET_DIR)
  echo "== map_test.py"; LD=/tmp/bounty_leaflet/package/dist; [ -f $LD/leaflet.js ] || (mkdir -p /tmp/bounty_leaflet && cd /tmp/bounty_leaflet && npm pack -q leaflet@1.9.4 >/dev/null 2>&1 && tar xzf leaflet-1.9.4.tgz); out=$(LEAFLET_DIR=$LD python3 bounty/envelope/map_test.py 2>/dev/null); rc=$?; echo "$out" | grep -E "^(PASS|FAIL)"; [ $rc -ne 0 ] && echo "FAIL  map_test.py exited $rc (leaflet at $LD: $([ -f $LD/leaflet.js ] && echo present || echo missing)) (no silent failures)"
  echo '```'
} > $OUT
np=$(grep -c "^PASS" $OUT); nf=$(grep -c "^FAIL" $OUT)
printf '\n## Aggregate\n\nTOTAL: %s PASS / %s FAIL (counted from the lines above; code %s, %s at run start)\n' "$np" "$nf" "$CODE" "$TREE" >> $OUT
grep -c "^FAIL" $OUT | xargs -I{} echo "acceptance run written: $OUT ({} FAIL lines)"
python3 bounty/engine/acceptance_reconcile.py $OUT
[ -n "${BRIEF_FAIL:-}" ] && exit 5
exit 0
