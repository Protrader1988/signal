# Guarded run: town_parcels@yonkers-geom (2026-12-18T02:18:24Z)

## Input changes since last run (town_parcels@yonkers-geom)

Last run: no previous run at code n/a. Inputs watched: 1 files under bounty/rules/expansion/towns/yonkers-geom_snapshot.json.
Threshold for a resize line: more than 1% in bytes.

- Baseline: first guarded run; 1 input files recorded.
- ADDED bounty/rules/expansion/towns/yonkers-geom_snapshot.json (328 bytes, 5 keys)

## Input-size guard (town_parcels@yonkers-geom)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 1 inputs within the rule (baseline run)

## Result (town_parcels@yonkers-geom)

FAILED (exit 124; bounty/snapshot/yonkers-geom/parcels.csv was not produced): every declared output restored byte-identical to its state before the run
