"""Gujarat city seats (Ahmedabad 44-56, Surat 159-167) built from Census 2011 ward tables, with no boundary file.
Usage: build_gujarat_city_seats.py WARD_CSV OUT_CSV     (WARD_CSV: Census 2011 Population Finder rows for Gujarat wards, as in pca_ward_gj.csv)
The 2008 order lists each city seat as Municipal Corporation ward numbers (states/24/order_city_seats_wards_2008.csv, plus Surat East
159 read from the order's text: wards 1,2,3,5,8,9,10,11,12,30). Census 2011 uses the same numbers for Ahmedabad wards 1-43 and Surat
wards 1-66 (check: the order's lists use every one of those numbers exactly once, and seat sums sit near the state average).
People, SC and ST are exact Census counts of the listed wards. Not included: villages and the outgrowth ward the order adds to seats
54, 55 and 56 (the Census puts them in wards 44-57, which no source lets us split), and Ahmedabad Cantonment, added to seat 47 here."""
import csv, re, sys, collections
ward_csv, out = sys.argv[1], sys.argv[2]
W = {}; CB = None
for r in csv.reader(open(ward_csv)):
    if r[6] == 'WARD':
        m = re.match(r'(Ahmadabad|Surat) \(M Corp\.[^)]*\) WARD NO\.-0*(\d+)', r[7])
        if m: W[(m.group(1), int(m.group(2)))] = (int(r[10]), int(r[16]), int(r[19]))
    elif r[6] == 'TOWN' and r[7].startswith('Ahmadabad Cantonment'): CB = (int(r[10]), int(r[16]), int(r[19]))
seats = []
for r in csv.DictReader(open('states/24/order_city_seats_wards_2008.csv')):
    seats.append((int(r['seat']), r['name'], r['city'], [int(x) for x in r['municipal_wards_in_order'].split(',')], r['extra']))
seats.append((159, 'Surat East', 'Surat', [1, 2, 3, 5, 8, 9, 10, 11, 12, 30], ''))
seats.sort()
for city, n in (('Ahmedabad', 43), ('Surat', 66)):
    used = collections.Counter(w for s in seats if s[2] == city for w in s[3])
    print(city, 'ward numbers used more than once:', [w for w, c in used.items() if c > 1], ' missing from 1..%d:' % n, [w for w in range(1, n + 1) if w not in used])
rows = []
for no, name, city, ws, extra in seats:
    key = 'Ahmadabad' if city == 'Ahmedabad' else 'Surat'
    p = sc = st = 0
    for w in ws:
        a = W[(key, w)]; p += a[0]; sc += a[1]; st += a[2]
    note = []
    if 'Cantonment' in extra and CB: p += CB[0]; sc += CB[1]; st += CB[2]; note.append('includes Ahmedabad Cantonment')
    if 'villages' in extra or 'OG' in extra: note.append('lower bound: the order also adds villages or an outgrowth ward that the Census files do not separate')
    rows.append([no, name, city, ' '.join(map(str, ws)), p, sc, st, round(100 * sc / p, 1), round(100 * st / p, 1), '; '.join(note)])
w = csv.writer(open(out, 'w', newline=''))
w.writerow(['seat', 'name', 'city', 'wards_in_order', 'people_2011', 'sc_2011', 'st_2011', 'sc_pct', 'st_pct', 'note'])
w.writerows(rows)
for r in rows: print(r[0], r[1], r[4], r[7], r[8], r[9][:20])
