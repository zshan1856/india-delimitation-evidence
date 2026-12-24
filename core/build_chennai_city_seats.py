"""Chennai seats 11-26 (Tamil Nadu) built from ward polygons and Census 2011 ward tables.
The 2008 order lists each seat as Chennai (M Corp.) ward numbers 1-155. Two inputs use that same numbering:
  - ward polygons: "Chennai GCC Ward Map - 2008" on OpenCity (KML 'chennai2008wards', credit Arun Ganesh, CC BY-NC-SA 4.0)
  - Census 2011 ward rows for Chennai (M Corp.) ward 1-155 (ORGI Population Finder; they add up to the district's 4,646,732)
Usage: build_chennai_city_seats.py WARD_KML CENSUS_ROWS_CSV OUT_DIR   (env REPO, DM_AC for trimming neighbours)
Writes OUT_DIR/chennai_city_seats_from_wards_2011.csv, OUT_DIR/chennai_wards_census2011.csv and the outline patch."""
import sys, os, re, csv, json, collections
os.environ.setdefault('REPO', os.getcwd()); sys.path.insert(0, os.path.join(os.environ['REPO'], 'core'))
import order_text as o
import shapefile, shapely
from shapely.geometry import shape, mapping, Polygon
from shapely.ops import unary_union
from shapely import make_valid
kml, crows, outd = sys.argv[1:4]
# 1. order lists
s = o.segment(o.tableA(o.state_slice('TAMIL')))
def ward_list(txt):
    m = re.search(r'Ward\s*No\.?\s*(.*)', txt, re.S)
    t = re.sub(r'\s+', ' ', re.split(r'DISTRICT', m.group(1))[0]).strip(); t = re.sub(r'\.?\s*\d+\s*[–-]\s*$', '', t); t = re.sub(r'(\d)\s+\d{3}$', r'\1', t).rstrip('. ')   # drop the next district's heading and a page number left at the end
    out = []
    for part in re.split(r',|\band\b', t):
        part = part.strip().rstrip('.')
        if not part: continue
        m2 = re.match(r'(\d+)\s*to\s*(\d+)$', part)
        out += list(range(int(m2.group(1)), int(m2.group(2)) + 1)) if m2 else [int(part)]
    return out
SEATS = {}
for k in range(11, 27):
    t = s[k]; nm = re.sub(r'\s+', ' ', t[:60]).split('Chennai')[0]; nm = re.sub(r'^\d+\.?\s*', '', nm).strip()
    SEATS[k] = (nm, ward_list(t))
used = collections.Counter(w for _, ws in SEATS.values() for w in ws)
print('wards used more than once:', [w for w, c in used.items() if c > 1], ' missing from 1..155:', [w for w in range(1, 156) if w not in used])
# 2. Census ward rows
W = {}
for r in csv.reader(open(crows)):
    if r[6] == 'WARD': W[int(r[4])] = (int(r[10]), int(r[16]), int(r[19]))
assert len(W) == 155
# 3. polygons
t = open(kml, encoding='utf8').read(); P = {}
for pm in re.findall(r'<Placemark.*?</Placemark>', t, re.S):
    w = int(re.search(r'name="ward">(\d+)<', pm).group(1))
    polys = []
    for cs in re.findall(r'<outerBoundaryIs>.*?<coordinates>(.*?)</coordinates>', pm, re.S):
        polys.append(Polygon([tuple(map(float, c.split(',')[:2])) for c in cs.split()]))
    g = unary_union([make_valid(p) for p in polys]); P[w] = P[w].union(g) if w in P else g
print('ward polygons', len(P), 'missing', [w for w in range(1, 156) if w not in P])
# 4. outputs
os.makedirs(outd, exist_ok=True)
w_ = csv.writer(open(outd + '/chennai_wards_census2011.csv', 'w', newline='')); w_.writerow(['ward', 'people_2011', 'sc_2011', 'st_2011'])
for w in sorted(W): w_.writerow([w, *W[w]])
rows = []; feats = {}
for k, (nm, ws) in SEATS.items():
    p = sum(W[w][0] for w in ws); sc = sum(W[w][1] for w in ws); st = sum(W[w][2] for w in ws)
    g = unary_union([P[w] for w in ws if w in P]); g = make_valid(shapely.set_precision(make_valid(g.buffer(0.00004).buffer(-0.00004)), 1e-6)); feats[k] = g
    rows.append([k, nm, ' '.join(map(str, ws)), p, sc, st, round(100 * sc / p, 1), round(100 * st / p, 1)])
c = csv.writer(open(outd + '/chennai_city_seats_from_wards_2011.csv', 'w', newline=''))
c.writerow(['seat', 'name', 'wards_in_order', 'people_2011', 'sc_2011', 'st_2011', 'sc_pct', 'st_pct']); c.writerows(rows)
for r in rows: print(r[0], r[1], r[3], r[6], r[7])
print('total', sum(r[3] for r in rows))
# 5. patch: seats 11-26 take the ward shapes; DataMeet neighbours are trimmed so nothing overlaps
new = unary_union(list(feats.values())); rd = shapefile.Reader(os.environ['DM_AC']); F = [x[0] for x in rd.fields[1:]]
note = 'Shapes of seats 11-26 are unions of the 2008 Chennai ward polygons listed in the order (OpenCity, "Chennai GCC Ward Map - 2008", credit Arun Ganesh, CC BY-NC-SA 4.0); neighbouring seats trimmed by DataMeet shapes minus these'
out = []
for k, g in feats.items(): out.append({'type': 'Feature', 'properties': {'ST_NAME': 'TAMIL NADU', 'AC_NO': k, 'AC_NAME': SEATS[k][0], 'SOURCE': note}, 'geometry': mapping(g)})
trimmed = []
for sr in rd.iterShapeRecords():
    a = dict(zip(F, sr.record))
    if a['ST_NAME'] != 'TAMIL NADU' or 11 <= a['AC_NO'] <= 26: continue
    g = make_valid(shape(sr.shape.__geo_interface__))
    if g.intersects(new) and g.intersection(new).area > 1e-7:
        d = g.difference(new); trimmed.append((a['AC_NO'], round(g.intersection(new).area / g.area * 100, 1)))
        out.append({'type': 'Feature', 'properties': {'ST_NAME': 'TAMIL NADU', 'AC_NO': a['AC_NO'], 'AC_NAME': a['AC_NAME'], 'SOURCE': note}, 'geometry': mapping(d)})
print('neighbours trimmed (seat, % of its shape inside the ward area):', trimmed)
json.dump({'type': 'FeatureCollection', 'features': out}, open(outd + '/tn_chennai_11_26_wards_2008.geojson', 'w'))
