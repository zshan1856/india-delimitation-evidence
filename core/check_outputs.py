"""Checks that need only the repository (no external inputs); run in CI and at the end of core/reproduce.sh.
 - every core script compiles and none contains a workspace path
 - every state folder has a valid config, an estimates file with the full column set, indicator files, and a site data file that parses
 - credit files do not name the assistant as an author (project rule)
Usage: python3 core/check_outputs.py   (from the repo root; stdlib only)"""
import os,sys,csv,json,glob,re
bad=[]
def fail(m): bad.append(m); print('FAIL',m)
for f in sorted(glob.glob('core/*.py')):
    if f.endswith('check_outputs.py'): continue
    try: compile(open(f).read(),f,'exec')
    except SyntaxError as e: fail(f'{f} does not compile: {e}')
    if re.search(r'/home/claude|/mnt/user-data',open(f).read()): fail(f'{f} contains a workspace path')
for cf in sorted(glob.glob('states/*/config.json')):
    d=os.path.dirname(cf); code=os.path.basename(d)
    try: cfg=json.load(open(cf))
    except Exception as e: fail(f'{cf} is not valid JSON'); continue
    es=glob.glob(d+'/seat_estimates_*.csv')
    if not es: fail(f'{d}: no seat estimates'); continue
    rows=list(csv.DictReader(open(es[0]))); cols=rows[0].keys() if rows else []
    need=['seat','name','people_est','urban_pct','sc_pct','st_pct']+(['hindu_pct','muslim_pct','christian_pct','other_pct'] if 'hindu_pct' in cols or code in ('10','24','27','29','32') else [])
    for c in need:
        if c not in cols: fail(f'{es[0]}: column {c} missing')
    if not rows or not all(r['people_est'] for r in rows): fail(f'{es[0]}: empty or blank people_est')
    for fn in ('indicators_seats.csv','indicators_groups.csv','indicators_state.csv')+(() if code=='36' else ('grid_crosscheck.csv',)):
        if not os.path.exists(f'{d}/{fn}'): fail(f'{d}/{fn} missing')
    sj=f'site/data/{code}.json'
    if not os.path.exists(sj): fail(f'{sj} missing')
    else:
        try:
            def _bad(x): raise ValueError('NaN/Infinity is not valid JSON: '+x)
            s=json.load(open(sj),parse_constant=_bad)
            if len(s['seats'])<1 or 'ind' not in s: fail(f'{sj}: no seats or no indicators')
        except Exception as e: fail(f'{sj} does not parse')
for f in ('CITATION.cff','CREDITS.md','LICENSE','DATA_LICENSE.md'):
    if os.path.exists(f) and re.search(r'claude|anthropic',open(f).read(),re.I): fail(f'{f} names the assistant')
print('checks done:',len(bad),'problem(s)'); sys.exit(1 if bad else 0)
