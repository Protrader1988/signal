"""FH1-FH4: Finder helper behaviour, run in a headless browser against the built page (files served from disk, no network).
Usage: python3 finder_helper_test.py   (prints PASS/FAIL lines; called by full_run.sh)"""
import asyncio, os, sys
from playwright.async_api import async_playwright
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ui", "out")
def ok(c, m): print(f"{'PASS' if c else 'FAIL'}  {m}")

async def run(queries):
    res = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        async def h(route):
            f = route.request.url.split("/")[-1].split("?")[0].split("#")[0] or "index.html"
            fp = os.path.join(OUT, f)
            await (route.fulfill(path=fp) if os.path.exists(fp) else route.abort())
        await pg.route("http://bounty.test/**", h)
        await pg.goto("http://bounty.test/index.html"); await pg.wait_for_function("document.body.innerText.includes('Decide')", timeout=120000); await pg.wait_for_timeout(1500)
        for q in queries:
            await pg.evaluate("location.hash='#home'"); await pg.wait_for_timeout(200)
            await pg.evaluate(f"ask({q!r})"); await pg.wait_for_timeout(2500)
            t = await pg.inner_text("#v")
            if (await pg.evaluate("location.hash")).startswith("#lot-") and await pg.locator("button[data-t=price]").count():
                await pg.locator("button[data-t=price]").click(); await pg.wait_for_timeout(300); t += "\n" + await pg.inner_text("#v")
            res[q] = (await pg.evaluate("location.hash"), t)
        await pg.evaluate("home()"); await pg.wait_for_timeout(500); home = await pg.inner_text("#v")
        hdr = await pg.inner_text("header")
        await b.close()
    return res, errs, home, hdr

Q = ["92 Half Mile Road Darien", "15 Olean St Norwalk", "8 First Ave", "8 FIRST AV ,S", "8 First Ave Mount Vernon", "Marsha Jackson", "1720 boone avenue bronx", "3914 Laconia Ave", "Lumaj", "127 Downing St", "passing sites in Yonkers", "zzqx nothing here"]
res, errs, home, hdr = asyncio.run(run(Q))
if "-v" in sys.argv:
    for q, (hsh, t) in res.items(): print(q, "|", hsh, "|", t[:240].replace("\n", " / "))
    print("HOME |", home[:700].replace("\n", " / "))
Q8 = ["8 First Ave", "8 FIRST AV ,S", "8 First Ave Mount Vernon"]
mv = [q for q in Q8 if res[q][0].startswith("#lot-") and "8 FIRST AV" in res[q][1].upper()]
bo = res["1720 boone avenue bronx"]
ok(len(mv) == 3 and bo[0].startswith("#lot-") and "BOONE" in bo[1].upper(), f"FH1 address search: '8 First Ave', the roll form '8 FIRST AV ,S' and '8 First Ave Mount Vernon' each open the 8 First Ave lot page ({len(mv)}/3); '1720 boone avenue bronx' opens the Boone lot")
la = res["3914 Laconia Ave"][1].upper()
ok("JACKSON, MARSHA" in res["Marsha Jackson"][1].upper() and "TRACKED, NOT BRIEFED" in la and "3914 LACONIA" in la, "FH2 name search is word-order tolerant ('Marsha Jackson' finds 'JACKSON, MARSHA'), and 3914 Laconia Ave returns its tracked-not-briefed Bronx finder rows")
dn = res["127 Downing St"][1]
ok("OFF-MARKET, NO PRICE INPUT" in dn.upper() and "OFFER " in dn.upper() and "ACTIVE ASK $" not in dn.upper() and "127 Downing" not in res["passing sites in Yonkers"][1], "FH3 127 Downing St (listing no longer active) opens off-market with its opening offer ($80-$100) and ceilings ($125 max, $120 standard) and no ask: an inactive ask comes off (Nikko, Dec 14); it is not among 'passing sites in Yonkers'")
nf = res["zzqx nothing here"][1]
ok("tracked Bronx finder rows" in nf and "finder files, briefs" not in nf and "priced sites" not in home and " priced" in home and not errs, f"FH4 the not-found answer names exactly what was searched; town cards read 'sites' with the priced count beside it; no page errors ({len(errs)})")
ol = res["15 Olean St Norwalk"]
ok(ol[0].startswith("#lot-") and "15 OLEAN ST" in ol[1].upper() and "HELD" in ol[1].upper(), "FH5 an expansion-town address (15 Olean St, Norwalk) loads the town shards on demand and opens its HELD lot page")
dr = res["92 Half Mile Road Darien"]
ok(dr[0].startswith("#ans-") and "92 HALF MILE" in dr[1].upper() and "ZERO AS-OF-RIGHT 6+" in dr[1].upper() and "Darien" in dr[1], f"FH6 a town carried as a verified negative answers for every parcel: '92 Half Mile Road Darien' opens its parcel page with the town-wide answer, basis and verification (got {dr[0]}: {dr[1][:120]!r})")

