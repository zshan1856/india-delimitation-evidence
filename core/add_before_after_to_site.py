"""Adds the before/after 2008 comparison to site/data/<code>.json: `ba` (state block from docs/BEFORE_AFTER_2008_summary.csv) and per seat `bf`
= [main old seat name, share of this seat's area from it, number of old seats with 10%+ of its area, people of the main old seat]."""
import csv,json,glob,os
S={}
for r in csv.DictReader(open('docs/BEFORE_AFTER_2008_summary.csv')):
    for c in r['code'].split('+'): S[c]=r
NM={}
if os.path.exists('docs/NULL_MODEL_2008_summary.csv'):
    for r in csv.DictReader(open('docs/NULL_MODEL_2008_summary.csv')):
        for c in r['code'].split('+'): NM[c]=r
for p in sorted(glob.glob('site/data/[0-9][0-9].json')):
    code=os.path.basename(p)[:2]; d=json.load(open(p))
    if code in S:
        r=S[code]; keep={k:(float(v) if v not in('',None) else None) for k,v in r.items() if k not in('state','code')}
        d['ba']=dict(name=r['state'],combined=('+' in r['code']),**keep)
        if code in NM:   # equal-size comparison (core/null_model_2008.py): old, new, mean and 5-95% range of 40 random equal-size compact maps (kept inside districts), per group
            n=NM[code]; d['ba']['nm']={g:[float(n[g+'_old']),float(n[g+'_new']),float(n[g+'_nullB_mean']),float(n[g+'_nullB_p5']),float(n[g+'_nullB_p95'])] for g in('muslim','hindu','christian','sc','st') if n.get(g+'_old') not in('',None) and n.get(g+'_old')!='nan' and float(n[g+'_old'])==float(n[g+'_old'])}; d['ba']['nm_cv']=[float(n['cv_old']),float(n['cv_new']),float(n['cv_null_B'])]
    f=f'states/{code}/before_after_2008.csv'
    if os.path.exists(f):
        B={int(x['seat']):x for x in csv.DictReader(open(f))}
        for s in d['seats']:
            b=B.get(s['n']); s['bf']=[b['main_old_seat_name'],float(b['area_share_from_main_old_seat']),int(b['old_seats_with_10pct_of_area']),int(float(b['people_main_old_seat'])) if b['people_main_old_seat'] else None] if b else None
    json.dump(d,open(p,'w'),separators=(',',':')); print(code,'ba' in d)
