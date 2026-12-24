"""Adds past results (data/results/results_by_seat.csv, from core/build_results.py) to site/data/<code>.json: per seat `rs` = [[year, winning party, margin % of valid votes, turnout %], ...], newest first."""
import csv,json,glob,os,collections
R=collections.defaultdict(lambda:collections.defaultdict(list))
for r in csv.DictReader(open('data/results/results_by_seat.csv')):
    R[r['code']][int(r['seat'])].append([int(r['year']),r['winner_party'],float(r['margin_pct']) if r['margin_pct'] else None,float(r['turnout_pct']) if r['turnout_pct'] else None])
for p in sorted(glob.glob('site/data/[0-9][0-9].json')):
    code=os.path.basename(p)[:2]; d=json.load(open(p)); n=0
    for s in d['seats']:
        v=sorted(R[code].get(s['n'],[]),reverse=True); s['rs']=v or None; n+=bool(v)
    json.dump(d,open(p,'w'),separators=(',',':')); print(code,n,'seats with results')
