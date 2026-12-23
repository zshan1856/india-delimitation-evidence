"""Check that SHRUG 2011 village shapes join to Census 2011 village rows by code.

Usage: python3 core/census_join_check.py PCA_VILLAGE_CSV SHRUG_GEOJSONL STATE_CODE [STATE_CODE ...]
PCA_VILLAGE_CSV: the Population Finder village workbook ("Data" sheet) saved as CSV.
Join key: state, district, sub-district, town/village code (zero-padded 2/3/5/6).
"""
import csv, json, sys, collections
pca, shp, *states = sys.argv[1:]
cen = {}
with open(pca) as f:
    r = csv.reader(f); next(r)
    for row in r:
        if row[6] == 'VILLAGE':
            cen[(row[0], row[1], row[2], row[3])] = int(row[10])
hit = collections.Counter(); n = collections.Counter(); seen = set()
with open(shp) as f:
    for l in f:
        p = json.loads(l)['properties']; s = str(p['pc11_s_id']).zfill(2)
        if s not in states: continue
        k = (s, str(p['pc11_d_id']).zfill(3), str(p['pc11_sd_id']).zfill(5), str(p['pc11_tv_id']).zfill(6))
        n[s] += 1
        if k in cen: hit[s] += 1; seen.add(k)
print('state,census_villages,shapes,shapes_matched,pct_shapes_matched,pct_rural_people_covered')
for s in states:
    cv = [k for k in cen if k[0] == s]
    cp = sum(cen[k] for k in cv); mp = sum(cen[k] for k in cv if k in seen)
    print(f"{s},{len(cv)},{n[s]},{hit[s]},{100*hit[s]/n[s]:.1f},{100*mp/cp:.1f}")
