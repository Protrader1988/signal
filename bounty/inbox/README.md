# BOUNTY inbox

Two files that Muse (or anyone) adds rows to, one row per line, by editing on github.com
(open the file, click the pencil icon, add rows at the bottom, "Commit changes").
Every commit here triggers the memo run within minutes.

- `listings.csv`: new listings found on LoopNet, Crexi, Zillow, StreetEasy, Realtor.com, OneKey and saved-search alert emails.
- `zoning.csv`: independent zoning reviews of the sites in `bounty/data/zoning_queue.csv` (use the `id` from that file).

Rules: one row per property, values separated by commas, wrap any value that contains a comma in "double quotes",
leave a cell empty if the official source does not state it.

## Added Dec 2026 (BOUNTY system build)
- `status.csv`: one status per BBL (ACTIVE / NOT SOLD / SOLD / UNDER CONTRACT / KILLED / CONFLICTED) with its evidence. CONFLICTED carries both reads until settled at deed level.
- `church_cleared.csv`: church-owned or church-use lots are HELD (visible on the map, out of targets, the finder and letters) unless a row here has `buildability_verified` = Y (90%+ standard, no landmark / variance / special-permit blocker) AND `availability_verified` = Y (listed or demonstrably on the market). Columns: bbl,address,buildability_verified,availability_verified,evidence,verified_by,verified_date.
- `letters_log.csv`: Muse's letter record. The map and the letter gate read: date, bbl, address, state (BUILT / MAILED / REPLIED), owner_on_letter, mailing_address. Other columns are kept as written.
- `letter_gate.csv`: BBLs to gate before mailing (bbl,address,owner_on_letter,mailing_address,letter_date); results in bounty/data/letter_gate.md, STALE after 48 hours.
