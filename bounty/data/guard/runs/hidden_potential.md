# Guarded run: hidden_potential (2027-01-02T03:48:55Z)

## Input changes since last run (hidden_potential)

Last run: 2026-12-24T17:25:26Z at code cfa9c1b0. Inputs watched: 116 files under bounty/data/onmarket_watch.json, bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/town_scope_draft.json: 42,071 bytes, 8 keys -> 53,647 bytes, 8 keys
- RESIZED bounty/rules/expansion/towns/bedford_rules.json: 29,271 bytes, 19 keys -> 31,003 bytes, 20 keys
- RESIZED bounty/rules/expansion/towns/bridgeport_rules.json: 9,575 bytes, 16 keys -> 940,998 bytes, 20 keys
- RESIZED bounty/rules/expansion/towns/bronxville_rules.json: 3,582 bytes, 15 keys -> 7,010 bytes, 19 keys
- RESIZED bounty/rules/expansion/towns/clifton_rules.json: 7,606 bytes, 18 keys -> 8,377 bytes, 18 keys
- RESIZED bounty/rules/expansion/towns/cortlandt_rules.json: 5,008 bytes, 17 keys -> 5,581 bytes, 17 keys
- RESIZED bounty/rules/expansion/towns/darien_rules.json: 1,994 bytes, 17 keys -> 2,185 bytes, 17 keys
- RESIZED bounty/rules/expansion/towns/eastchester_rules.json: 4,617 bytes, 16 keys -> 6,616 bytes, 20 keys
- RESIZED bounty/rules/expansion/towns/elmsford_rules.json: 2,992 bytes, 17 keys -> 9,354 bytes, 21 keys
- RESIZED bounty/rules/expansion/towns/fort-lee_rules.json: 57,418 bytes, 20 keys -> 58,541 bytes, 20 keys
- RESIZED bounty/rules/expansion/towns/greenburgh_rules.json: 6,026 bytes, 16 keys -> 7,598 bytes, 19 keys
- RESIZED bounty/rules/expansion/towns/greenwich_rules.json: 11,201 bytes, 17 keys -> 12,738 bytes, 17 keys
- RESIZED bounty/rules/expansion/towns/harrison_rules.json: 3,948 bytes, 16 keys -> 20,198 bytes, 18 keys
- RESIZED bounty/rules/expansion/towns/hastings-on-hudson_rules.json: 4,127 bytes, 15 keys -> 5,654 bytes, 19 keys
- RESIZED bounty/rules/expansion/towns/hoboken_rules.json: 5,802 bytes, 16 keys -> 28,099 bytes, 20 keys
- RESIZED bounty/rules/expansion/towns/jersey-city_rules.json: 95,968 bytes, 22 keys -> 105,456 bytes, 22 keys
- RESIZED bounty/rules/expansion/towns/larchmont_rules.json: 2,557 bytes, 16 keys -> 4,527 bytes, 19 keys
- RESIZED bounty/rules/expansion/towns/mamaroneck_rules.json: 6,770 bytes, 17 keys -> 21,704 bytes, 20 keys
- RESIZED bounty/rules/expansion/towns/mount-kisco_rules.json: 4,645 bytes, 16 keys -> 6,632 bytes, 20 keys
- RESIZED bounty/rules/expansion/towns/new-canaan_rules.json: 6,071 bytes, 16 keys -> 12,076 bytes, 19 keys
- RESIZED bounty/rules/expansion/towns/new-castle_rules.json: 3,885 bytes, 16 keys -> 7,149 bytes, 18 keys
- RESIZED bounty/rules/expansion/towns/new-rochelle_pack.json: 15,711 bytes, 10 keys -> 17,041 bytes, 10 keys
- RESIZED bounty/rules/expansion/towns/newark_rules.json: 8,830 bytes, 16 keys -> 84,548 bytes, 22 keys
- RESIZED bounty/rules/expansion/towns/north-castle_rules.json: 4,556 bytes, 17 keys -> 7,717 bytes, 21 keys
- RESIZED bounty/rules/expansion/towns/norwalk_rules.json: 6,635 bytes, 18 keys -> 33,083 bytes, 20 keys
- RESIZED bounty/rules/expansion/towns/ossining_rules.json: 7,132 bytes, 17 keys -> 9,875 bytes, 21 keys
- RESIZED bounty/rules/expansion/towns/pelham_rules.json: 3,546 bytes, 16 keys -> 11,098 bytes, 18 keys
- RESIZED bounty/rules/expansion/towns/pleasantville_rules.json: 3,934 bytes, 16 keys -> 32,967 bytes, 19 keys
- RESIZED bounty/rules/expansion/towns/port-chester_pack.json: 10,576 bytes, 14 keys -> 10,987 bytes, 14 keys
- RESIZED bounty/rules/expansion/towns/ridgefield_rules.json: 1,812 bytes, 17 keys -> 4,877 bytes, 17 keys
- RESIZED bounty/rules/expansion/towns/rye_rules.json: 3,717 bytes, 16 keys -> 12,383 bytes, 18 keys
- RESIZED bounty/rules/expansion/towns/scarsdale_rules.json: 11,533 bytes, 20 keys -> 13,733 bytes, 21 keys
- RESIZED bounty/rules/expansion/towns/sleepy-hollow_rules.json: 3,505 bytes, 16 keys -> 35,402 bytes, 20 keys
- RESIZED bounty/rules/expansion/towns/somers_rules.json: 2,472 bytes, 16 keys -> 6,620 bytes, 19 keys
- RESIZED bounty/rules/expansion/towns/stamford_rules.json: 13,670 bytes, 20 keys -> 103,256 bytes, 26 keys
- RESIZED bounty/rules/expansion/towns/tarrytown_rules.json: 6,502 bytes, 17 keys -> 8,038 bytes, 18 keys
- RESIZED bounty/rules/expansion/towns/town_release.json: 28,219 bytes, 18 keys -> 150,979 bytes, 46 keys
- RESIZED bounty/rules/expansion/towns/tuckahoe_rules.json: 2,070 bytes, 16 keys -> 3,169 bytes, 17 keys
- RESIZED bounty/rules/expansion/towns/weehawken_rules.json: 8,026 bytes, 22 keys -> 8,112 bytes, 22 keys
- RESIZED bounty/rules/expansion/towns/westport_rules.json: 14,057 bytes, 16 keys -> 60,131 bytes, 20 keys
- RESIZED bounty/rules/expansion/towns/yorktown_rules.json: 3,452 bytes, 16 keys -> 7,819 bytes, 20 keys

## Input-size guard (hidden_potential)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

STOPPED: the job did no work and wrote nothing.
- bounty/rules/expansion/towns/town_release.json: 18 -> 46 keys (+156%). Likely cause: changed outside git since the last run (a fetch or a derived file)

## Result (hidden_potential)

STOPPED by the input-size guard before any work; no output written.
