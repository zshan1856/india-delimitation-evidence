"""Adds the electors check (states/<code>/electors_check.csv, from core/electors_test.py) to site/data/<code>.json: per seat `el`=[electors, election year, deviation]."""
import csv,json,glob,os
for p in sorted(glob.glob('site/data/[0-9][0-9].json')):
    code=os.path.basename(p)[:2]; f=f'states/{code}/electors_check.csv'
    if not os.path.exists(f): continue
    E={int(r['seat']):[int(r['electors']),int(r['election_year']),round(float(r['deviation']),3)] for r in csv.DictReader(open(f))}
    d=json.load(open(p))
    for s in d['seats']: s['el']=E.get(s['n'])
    json.dump(d,open(p,'w'),separators=(',',':'))
    print(code,len(E),'seats with electors')
