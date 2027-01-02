"""Job 3 acceptance: the Bronx map renders Inwood, E 169th, 458 Southern and the E 180th assemblage from the
snapshot, address search resolves all four, and each lot's pipeline state matches the CSVs (checked
independently here in Python). Run: python bounty/envelope/map_test.py [--chrome /usr/bin/google-chrome]
Needs playwright. Serves the repo root locally; city servers are never called (any request to them fails the test)."""
import csv, functools, http.server, io, os, re, sys, threading, gzip
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LEAFLET = os.environ.get("LEAFLET_DIR")            # local leaflet dist when cdnjs is unreachable
CASES = [("1337 Inwood Ave", "2028640021", 76430), ("121 E 169th St", "2028390081", 30240), ("458 Southern Blvd", "2026000030", None),
         ("745 E 180th St", None, None)]

def csv_sources(bbl, address_re):
    """Independent read of the CSVs: which files mention this lot (by BBL, or by Bronx address)."""
    hits = set()
    for fn in ("listings.csv", "offmarket.csv", "zoning.csv", "screen.csv", "status.csv", "letters_log.csv"):
        for r in csv.DictReader(open(os.path.join(ROOT, "bounty", "inbox", fn), encoding="utf-8")):
            txt = " ".join(r.values())
            if bbl in txt or (re.search(address_re, r.get("address", ""), re.I) and re.match(r"(?i)^(the )?bronx$", (r.get("town") or "Bronx").strip())):
                hits.add(fn)
    return hits

PLUTO = {r["BBL"]: r for r in csv.DictReader(gzip.open(os.path.join(ROOT, "bounty", "snapshot", "bx", "pluto.csv.gz"), "rt"))}

def main():
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8799), functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    chrome = sys.argv[sys.argv.index("--chrome") + 1] if "--chrome" in sys.argv else None
    fails, city = [], []
    def chk(name, ok, detail=""):
        print(("PASS  " if ok else "FAIL  ") + name + (f"  — {detail}" if detail else "")); (fails.append(name) if not ok else None)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=chrome, args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader"]) if chrome else p.chromium.launch()
        pg = b.new_page(viewport={"width": 1400, "height": 1000})
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        def route(r):
            u = r.request.url
            if re.search(r"cityofnewyork|services\d*\.arcgis\.com|fema\.gov", u): city.append(u); return r.abort()   # city data servers
            if "arcgisonline.com" in u or "openstreetmap.org" in u: return r.abort()                               # basemap tiles (not data)
            if LEAFLET and "leaflet" in u and "cdnjs" in u:
                return r.fulfill(path=os.path.join(LEAFLET, "leaflet.css" if u.endswith(".css") else "leaflet.js"))
            if re.search(r"fonts\.g|cartocdn", u): return r.abort()
            return r.continue_()
        pg.route("**/*", route)
        base = "http://127.0.0.1:8799/site/bounty-map.html"
        for q, want_bbl, want_zfa in CASES:
            pg.goto(f"{base}?q={q.replace(' ', '+')}"); pg.wait_for_function("document.querySelector('#panel .title')", timeout=60000)
            title = pg.inner_text("#panel .title"); panel = pg.inner_text("#panel"); msg = pg.inner_text("#msg")
            bbl = re.search(r"BBL (\d{10})", panel).group(1)
            chk(f"search '{q}' resolves", (want_bbl is None and bbl.startswith("20309")) or bbl == want_bbl, f"{title} BBL {bbl}{(' · ' + msg) if msg else ''}")
            zfa = int(re.search(r"ZFA \(§23-22\)\s+([\d,]+)", panel).group(1).replace(",", ""))
            # descriptor must describe the same lot as the math: district and lot area against the BBL's MapPLUTO record
            rec = PLUTO[bbl]
            dline = re.search(r"District\(s\)\s*\n?\s*([^\n]+)", panel).group(1)
            lline = re.search(r"\nLot\s*\n?\s*([\d,]+) SF", panel).group(1).replace(",", "")
            chk(f"{q} panel descriptor matches MapPLUTO (district {rec['ZoneDist1']}, {int(float(rec['LotArea'])):,} SF)",
                rec["ZoneDist1"] in dline and int(lline) == int(float(rec["LotArea"])), f"panel: '{dline.strip()[:60]}' / {int(lline):,} SF")
            if want_zfa: chk(f"{q} standard ZFA {want_zfa:,}", zfa == want_zfa, f"{zfa:,}")
            chk(f"{q} verdict shown", bool(re.search(r"FITS|UPSIDE FOUND|ENVELOPE-LIMITED", panel)))
            num = q.split()[0]; street = q.split()[1:]
            src = set(re.findall(r"(\w+\.csv) line", panel))
            exp = csv_sources(bbl, rf"^{num}\b.*{street[-2] if len(street) > 1 else street[0]}")
            chk(f"{q} pipeline sources match the CSVs", src == exp, f"page {sorted(src)} vs CSV {sorted(exp)}")
        # E 180th assemblage
        bbls = pg.evaluate("""async () => { const r = []; for (const q of ['745 E 180th St','747 E 180th St','749 E 180th St']) r.push((await window.__bx.BX.resolve(q)).bbl); return r; }""")
        pg.goto(f"{base}?bbl={','.join(bbls)}"); pg.wait_for_function("document.querySelector('#asm table')", timeout=60000)
        asm = pg.inner_text("#asm")
        m = re.search(r"Merged.*?\n?.*?([\d,]+)\s+([\d,]+)\s*$", asm.split("Fittable")[0].strip(), re.S)
        merged_zfa = int(re.findall(r"[\d,]{5,}", asm.split("Fittable")[0])[-1].replace(",", ""))
        chk("E 180th assemblage renders one merged envelope", "Merged" in asm and "Not contiguous" not in asm, f"lots {bbls}")
        chk("E 180th assemblage combined ZFA 31,358", merged_zfa == 31358, f"{merged_zfa:,}")
        chk("combined offer range and screen shown (offer ladder, Jan 2, 2027)", "Combined offer range" in asm and "screen" in asm)
        pg.screenshot(path=os.environ.get("MAP_SHOT", "/tmp/map_e180.png"))
        chk("no city-server calls (snapshot only)", not city, "; ".join(city[:3]))
        chk("no page errors", not errs, "; ".join(errs[:3]))
        b.close()
    print("\nJOB 3 ACCEPTANCE " + ("PASS" if not fails else f"FAIL ({len(fails)})"))
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
