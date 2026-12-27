# Guarded run: offmarket (2026-12-27T17:06:37Z)

## Input changes since last run (offmarket)

Last run: 2026-12-23T05:13:00Z at code 683314af. Inputs watched: 194 files under bounty/data/finder_candidates.csv, bounty/data/universe_exceptions.csv, bounty/data/briefs, bounty/snapshot/bx.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/data/briefs/2023340062.md (51,553 bytes)
- ADDED bounty/data/briefs/2031490153.md (39,939 bytes)
- ADDED bounty/snapshot/bx/corner_strip.csv (661,400 bytes, 4,259 rows)
- RESIZED bounty/data/briefs/2024630040.md: 40,444 bytes -> 40,897 bytes
- RESIZED bounty/data/briefs/2027350020.md: 39,515 bytes -> 40,410 bytes
- RESIZED bounty/data/briefs/2030960003_2030960005_2030960006_2030960008_2030960009.md: 52,708 bytes -> 54,208 bytes
- RESIZED bounty/data/briefs/2030960005_2030960006_2030960008_2030960009.md: 47,375 bytes -> 48,875 bytes
- RESIZED bounty/data/briefs/2030960006.md: 37,154 bytes -> 38,134 bytes
- RESIZED bounty/data/briefs/2030960009.md: 37,505 bytes -> 37,914 bytes
- RESIZED bounty/data/briefs/2033180073_2033180075_2033180076_2033180077_2033180078_2033180080.md: 47,088 bytes -> 47,783 bytes
- RESIZED bounty/data/briefs/2042580016_2042580018.md: 37,105 bytes -> 37,844 bytes
- RESIZED bounty/data/briefs/2046570077.md: 36,145 bytes -> 36,603 bytes
- RESIZED bounty/data/briefs/2057760609.md: 37,176 bytes -> 37,617 bytes
- RESIZED bounty/snapshot/bx/acris_legals.csv.gz: 258,337 bytes, 21,901 rows -> 330,370 bytes, 27,285 rows
- RESIZED bounty/snapshot/bx/acris_master.csv.gz: 317,258 bytes, 19,264 rows -> 402,850 bytes, 24,705 rows
- RESIZED bounty/snapshot/bx/acris_parties.csv.gz: 775,995 bytes, 50,569 rows -> 1,006,606 bytes, 65,494 rows
- RESIZED bounty/snapshot/bx/dob_filings.csv.gz: 11,386,429 bytes, 225,318 rows -> 7,756,287 bytes, 154,075 rows

## Input-size guard (offmarket)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/snapshot/bx/acris_master.csv.gz: 19,264 -> 24,705 rows; named reason (Claude, restoring the snapshot cadence (Muse, relayed via Nikko), 2026-12-26): every job that reads the snapshot (tiles, full_run and the rest) last succeeded on the Dec 16 snapshot; the Dec 26 refresh (run #73) rebuilt it. 19,264 -> 24,705 documents (+28%): the ACRIS board grew from 1,072 to 1,303 BBLs through committed inbox work since Dec 16 (build log: 'acris: 1303 board BBLs, 27285 legals, 24705 documents, 65494 parties, good through 2026-11-30'); more lots watched, not a runaway fetch. Matches only 24,705 rows; once the run succeeds the guard pins this as the new baseline
- bounty/snapshot/bx/acris_parties.csv.gz: 50,569 -> 65,494 rows; named reason (Claude, restoring the snapshot cadence (Muse, relayed via Nikko), 2026-12-26): every job that reads the snapshot (tiles, full_run and the rest) last succeeded on the Dec 16 snapshot; the Dec 26 refresh (run #73) rebuilt it. 50,569 -> 65,494 parties (+30%): same cause as acris_master, the board grew from 1,072 to 1,303 BBLs; ACRIS Open Data still good through 2026-11-30. Matches only 65,494 rows; once the run succeeds the guard pins this as the new baseline
- bounty/snapshot/bx/dob_filings.csv.gz: 225,318 -> 154,075 rows; named reason (Claude, restoring the snapshot cadence (Muse, relayed via Nikko), 2026-12-26): every job that reads the snapshot (tiles, full_run and the rest) last succeeded on the Dec 16 snapshot; the Dec 26 refresh (run #73) rebuilt it. 225,318 -> 154,075 filings (-32%): the Dec 13 file carried 210,169 BIS board-history rows because that build ran on the wide 31,799-BBL board, which was narrowed on Dec 15 (ACRIS board 1,072); this build carries 66,320 board-history rows for the 1,303-BBL board. The other parts did not shrink: BIS NB/A1/DM 62,536 both runs, DOB NOW 96,797 -> 102,215 (BIS and DOB NOW both updated 2026-12-25). The shrink is the narrower board, not data loss. Matches only 154,075 rows; once the run succeeds the guard pins this as the new baseline
PASS: 25 inputs within the rule

## Result (offmarket)

OK: exit 0; outputs verified (1 declared)
