# underwriting.csv — how to read this file

Maintained by the bounty-underwriting job. Every row is one site, analyzed
per-property from its own record (brief, zoning review, town pack, published
program terms). This README states the conventions the file uses, so a reader
never has to reverse-engineer them. (Written Dec 13, 2026, closing Audit 4's
documentation findings.)

## Price basis (LA4)

A verdict rests only on a market-produced price: an ask, a broker-confirmed
figure, or a recorded sale. An offer letter is never a price basis. The
$125/buildable-SF screen figure is a ceiling, not a price: a site with no
market price carries ceiling math and a combined verdict of CEILING-ONLY,
never PENCILS or OFFERABLE.

## Verdict convention

Conventional verdict (priced rows) is a yield-on-cost band at the ask
(yield on cost = NOI / total development cost):

- PENCILS: yield on cost >= 6.50%
- TIGHT: 6.00% to 6.49%
- FAILS: below 6.00%

Combined verdict grades the better of the two tracks at the offer price:

- PENCILS: either track pencils at the ask
- OFFERABLE: pencils at an offer requiring a cut of up to ~20% off the ask
- STRETCH: requires a cut of ~20-40%
- FAILS: requires a cut over ~40%, or fails at any land price on both tracks
- CEILING-ONLY: no market price exists (ceiling math only)
- BENCHED: the row is not an actionable position (void basis, duplicate
  record); the notes say why

offer_price is the highest price that pencils on the better track (that
track's max land value, capped at the ask; 0 when max land is negative).
cut_pct_needed = (ask - offer_price) / ask. Both columns are combined-track
figures: on a row carried by its affordable track they grade that track, not
the conventional one.

Affordable verdicts come in two cases. Where a platform brief prices a
subsidy route, that route (its tier, stack and figures) is the affordable
track's basis — never a generic LIHTC substitution — and the verdict rests
on the brief's stack, which is built at the $200/SF hard-cost floor with its
ladder printed. Where no brief route exists and this file prices a mandate
itself, the affordable track runs on the row's own chassis (the same basis
as its conventional track) so the mandate's cost is isolated; when the
$200/SF floor basis would change that stamp, both bases print on the row
and the chassis stamp governs. NOT DETERMINED (renamed from UNVERIFIED, Dec 26, 2026) means the determination cannot be
completed from the site's own record; the row names the exact missing input
and the source that resolves it.

## Loan basis

supportable_loan_conv = NOI / 1.20 / 0.077832 (the 1.20x DSCR leg of a
6.75%/30-year perm loan; 0.077832 is its annual mortgage constant). The
platform's standing loan test is the LESSER of that DSCR loan and 70% of
stabilized value. The DSCR leg binds at any cap rate at or above ~6.46%
(70% of value at a 6.5% cap is 10.77x NOI vs the DSCR leg's 10.71x NOI; the
briefs' stacks use a 6.25% cap, where the value leg is 11.20x NOI). The filed
loans are therefore the DSCR leg, and they are correct on any cap rate at or
above ~6.46%; the value leg is not printed per row.

## Validation

No version of this file is committed or reported without passing both
validators (in bounty/tools/):

- validate_underwriting.py — structure, generic-basis screen, verdict
  vocabulary and logic, arithmetic identities, NOT DETERMINED rows naming a
  resolving source, join integrity.
- validate_underwriting_t8.py — for every row with a brief or a priced
  review, the affordable route, tier and verdict reconcile against that
  brief or review.
