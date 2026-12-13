# BOUNTY Finder v1 (review build)

Spec: bounty/docs/usability_spec.md. Decisions (Nikko, Dec 13): a hosted page with a private link (not GitHub Pages); the helper is plain search plus fixed question patterns that read only the platform's own files; audience is Nikko and Muse only, with no partner view.

- `build_ui.py` writes `out/data.json` from the finder files, the brief index, town_release.json, the YIMBY leads and acceptance_run.md. It adds no new data path.
- `out/index.html` is the page: Home (Decide, Waiting on you, Watch, Towns), Lot (Site, Envelope, Price, Gate, Sources), Town (district, price-basis and sort filters) and Developer views.
- The helper reads, in order: an exact print key or BBL, a developer name, then town, district code, verdict words (passing, held, pursue, hold, not read, recorded sale, no price) and sort words (most units, cheapest). Anything else gets "Not in the platform".
- Acceptance: bounty/envelope/ui_test.py (UI1 to UI4).
- Hosted as a private claude.ai artifact, slug 8776106f-93ce-4d67-bbb0-2e7226a375ef, visible to its owner only. HELD for Muse's review before it is shared.
