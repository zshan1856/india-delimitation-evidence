"""Replace people, SC and ST in a state's seat estimate file with exact Census ward counts for seats built from whole wards.
Usage: apply_exact_city_counts.py SEAT_ESTIMATES_CSV EXACT_CSV   (EXACT_CSV columns: seat, people_2011, sc_2011, st_2011)
Religion and language columns are left as the estimator made them (the city's own mix; Census has no religion table by ward)."""
import csv, sys
est, ex = sys.argv[1:3]
E = {int(r['seat']): r for r in csv.DictReader(open(ex))}
rows = list(csv.DictReader(open(est))); fn = list(rows[0].keys()); n = 0
for r in rows:
    e = E.get(int(r['seat']))
    if not e: continue
    p = int(e['people_2011']); r['people_est'] = str(p); r['urban_pct'] = '100.0'
    r['sc_pct'] = '%.1f' % (100 * int(e['sc_2011']) / p); r['st_pct'] = '%.1f' % (100 * int(e['st_2011']) / p); n += 1
w = csv.DictWriter(open(est, 'w', newline=''), fieldnames=fn); w.writeheader(); w.writerows(rows); print('seats replaced:', n)
