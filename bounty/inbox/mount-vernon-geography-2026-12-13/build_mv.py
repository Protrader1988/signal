#!/usr/bin/env python3
"""Mount Vernon parcel-level zoning build, Dec 13, 2026.
Geometry: Westchester County tax parcels (taxparcels2021, AGOL org XKEHpOulfycN9cGC).
Base districts: Westchester County wczone_2018, MUN='MTV' polygons (county depiction, MV updated Apr 2021).
Law overrides (City of Mount Vernon adopted law):
  - DTOAD: SBL table in DTOAD zoning text Sec.1.B (41 parcels, sec 165.70 blocks 3112/3123)
  - TOD-1: Ord. TMP-1204 (adopted 2/11/2025), sec 267-27.2A: block bounded by E Prospect/Rich/Elm/Portugal = sec-blk 165.63-1141
  - MX-1: sec 267-19.A(2) boundary SBL table (pack capture of eCode360 MO0742, verified Dec 12, 2026)
  - PAP: sec 267-27/27.1 single site, 1 Bradford Rd (address match)
"""
import json, re, sys, urllib.request, urllib.parse, collections
sys.path.insert(0, 'pylibs')
from shapely.geometry import shape
from shapely.strtree import STRtree

OUT = '.'
PARCEL_URL = 'https://services.arcgis.com/XKEHpOulfycN9cGC/arcgis/rest/services/taxparcels2021/FeatureServer/0/query'
ZONE_URL = 'https://services.arcgis.com/XKEHpOulfycN9cGC/arcgis/rest/services/wczone_2018/FeatureServer/0/query'

def fetch_all(base, where, out_fields):
    feats, offset = [], 0
    while True:
        params = {'where': where, 'outFields': out_fields, 'outSR': '2260', 'f': 'geojson',
                  'resultRecordCount': '2000', 'resultOffset': str(offset), 'orderByFields': 'OBJECTID'}
        url = base + '?' + urllib.parse.urlencode(params)
        with urllib.request.urlopen(url, timeout=180) as r:
            d = json.load(r)
        batch = d.get('features', [])
        feats.extend(batch)
        print(f'  fetched {len(batch)} (total {len(feats)})', flush=True)
        if len(batch) < 2000:
            return feats
        offset += 2000

print('Fetching parcels...')
parcels = fetch_all(PARCEL_URL, "MUNNAME='Mount Vernon'", 'SBL,PRINTKEY,PROPADDRESS,PROPCITY,PROPZIP,PROPERTYCLASS,SWIS')
with open(f'{OUT}/mv_parcels_county2021.geojson', 'w') as f:
    json.dump({'type': 'FeatureCollection', 'features': parcels}, f)
print('parcels:', len(parcels))

print('Fetching county zoning polygons (MTV)...')
zones = fetch_all(ZONE_URL, "MUN='MTV'", 'ZONING,ZONE_NAME,SUBZONE1,SUBZONE2,SUBZONE3,OVERLAY,GENCODE')
with open(f'{OUT}/mv_zoning_county_wczone2018_mtv.geojson', 'w') as f:
    json.dump({'type': 'FeatureCollection', 'features': zones}, f)
print('zone polygons:', len(zones))

zgeoms, zattrs = [], []
for z in zones:
    g = shape(z['geometry'])
    if not g.is_valid:
        g = g.buffer(0)
    zgeoms.append(g)
    zattrs.append(z['properties'])
tree = STRtree(zgeoms)

def norm_pk(pk):
    """Normalize PRINTKEY/SBL '165.70-3112-09' / '165.70-3112-9' / sublots '17.2' -> tuple of components, lot zero-stripped."""
    parts = pk.strip().split('-')
    if len(parts) != 3:
        return None
    sec, blk, lot = parts
    lot_main = lot.split('.')[0]
    return (sec, blk, str(int(lot_main)) if lot_main.isdigit() else lot_main, lot)

# DTOAD: sec 165.70
DTOAD = set()
for blk, lots in {'3112': [39,37,11,13,1,4,5,6,7,8,9,10,16,17,18,19,20,21,22,23,26,28,29,30,33,34,36,38],
                  '3123': [1,2,5,6,7,8,9,10,11,21,23,25,26]}.items():
    for lot in lots:
        DTOAD.add(('165.70', blk, str(lot)))
print('DTOAD SBLs in law list:', len(DTOAD))

# MX-1: parse boundary table from the pack capture
cap = open('/tmp/mvhunt/repo/bounty/inbox/mount-vernon-fetch-pack-2026-12-10/ecode360-browser-reads-2026-12-10.txt').read()
m = re.search(r'\[Boundary table:(.*?)\]', cap, re.S)
MX1 = set()
if m:
    for sbl in re.findall(r'(\d{3}\.\d{2})-(\d{4})-(\d{2})', m.group(1)):
        MX1.add((sbl[0], sbl[1], str(int(sbl[2]))))
print('MX-1 SBLs parsed from sec.267-19.A(2) table:', len(MX1))

TOD1_BLOCK = ('165.63', '1141')

rows, out_features = [], []
found = {'DTOAD': set(), 'MX1': set(), 'TOD1': set()}
unassigned = 0
for p in parcels:
    props = p['properties']
    pk = (props.get('PRINTKEY') or '').strip()
    n = norm_pk(pk) if pk else None
    g = shape(p['geometry'])
    if not g.is_valid:
        g = g.buffer(0)
    area = g.area
    best, best_share, best_idx = None, 0.0, None
    for i in tree.query(g, predicate='intersects'):
        inter = g.intersection(zgeoms[i]).area
        share = inter / area if area > 0 else 0
        if share > best_share:
            best, best_share, best_idx = zattrs[i], share, i
    county_zone = best.get('ZONING') if best else None
    county_overlay = (best.get('OVERLAY') or '').strip() if best else None
    county_subzone = ' '.join((best.get(k) or '').strip() for k in ('SUBZONE1', 'SUBZONE2', 'SUBZONE3')).strip() if best else None
    if best is None:
        unassigned += 1
    district, basis = county_zone, 'COUNTY DEPICTION (wczone_2018, MV updated Apr 2021)'
    note = ''
    if n and (n[0], n[1], n[2]) in DTOAD:
        district, basis = 'DTOAD', 'ADOPTED LAW - DTOAD zoning text Sec.1.B SBL table (adopted 3/26/2025)'
        found['DTOAD'].add((n[0], n[1], n[2]))
        note = f'county label before override: {county_zone}'
    elif n and (n[0], n[1]) == TOD1_BLOCK:
        district, basis = 'TOD-1', 'ADOPTED LAW - Ord. TMP-1204 sec.267-27.2A (block: E Prospect/Rich/Elm/Portugal)'
        found['TOD1'].add((n[0], n[1], n[2]))
        note = f'county label before override: {county_zone}'
    elif n and (n[0], n[1], n[2]) in MX1:
        district, basis = 'MX-1', 'ADOPTED LAW - sec.267-19.A(2) boundary SBL table (eCode360 MO0742)'
        found['MX1'].add((n[0], n[1], n[2]))
        note = f'county label before override: {county_zone}'
    elif 'BRADFORD' in (props.get('PROPADDRESS') or '') and (props.get('PROPADDRESS') or '').strip().startswith('1 '):
        district, basis = 'PAP', 'ADOPTED LAW - sec.267-27/27.1 single site (1 Bradford Rd)'
        note = f'county label before override: {county_zone}'
    rows.append({'PRINTKEY': pk, 'SBL': props.get('SBL'), 'address': props.get('PROPADDRESS'),
                 'zip': props.get('PROPZIP'), 'propclass': props.get('PROPERTYCLASS'),
                 'district_final': district, 'district_basis': basis,
                 'county_zoning': county_zone, 'county_overlay': county_overlay,
                 'county_subzone': county_subzone, 'overlap_share': round(best_share, 4) if best else 0,
                 'notes': note})
    out_features.append({'type': 'Feature', 'geometry': p['geometry'],
                         'properties': {k: rows[-1][k] for k in ('PRINTKEY', 'SBL', 'address', 'district_final', 'district_basis', 'county_zoning', 'county_overlay', 'overlap_share')}})

import csv
with open(f'{OUT}/mv_parcel_zoning.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)
with open(f'{OUT}/mv_parcel_zoning.geojson', 'w') as f:
    json.dump({'type': 'FeatureCollection', 'features': out_features}, f)

print('\n=== VALIDATION ===')
print('parcels total:', len(rows), '| no county polygon overlap:', unassigned)
cnt = collections.Counter(r['district_final'] for r in rows)
print('district parcel counts:', dict(cnt.most_common()))
print('DTOAD law SBLs matched to parcels:', len(found['DTOAD']), 'of', len(DTOAD), '| missing:', sorted(DTOAD - found['DTOAD']))
print('MX-1 law SBLs matched to parcels:', len(found['MX1']), 'of', len(MX1), '| missing:', sorted(MX1 - found['MX1'])[:10])
print('TOD-1 block parcels assigned:', len(found['TOD1']))
low = [r for r in rows if 0 < r['overlap_share'] < 0.5]
print('parcels with best-overlap share <50% (split/boundary parcels):', len(low))
for addr_frag, expect in [('50 FIRST ST', 'DTOAD'), ('40 FIRST ST', 'DTOAD'), ('1 BRADFORD', 'PAP')]:
    hits = [r for r in rows if addr_frag in (r['address'] or '')]
    print(f'spot {addr_frag}:', [(h['PRINTKEY'], h['district_final']) for h in hits], 'expect', expect)
tod1_named = [r for r in rows if r['PRINTKEY'] in ('165.63-1141-3', '165.63-1141-5', '165.63-1141-6', '165.63-1141-8')]
print('TOD-1 ordinance-named Elm Ave parcels:', [(r['PRINTKEY'], r['district_final']) for r in tod1_named])
