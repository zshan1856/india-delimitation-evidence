"""Add the Lok Sabha seats (2008 order, Table B) to each state's site data file.
Usage: python3 core/add_pcs_to_site.py   (run from the repo root, after build_site_data.py and build_pc_estimates.py)
Reads data/pc_2008/pc_estimates_2008.csv and writes a 'pcs' list into site/data/<code>.json.
Telangana PCs (listed under undivided code 28 in the table) go to site/data/36.json; seat numbers are the order's numbers."""
import csv,json,os,collections
rows=list(csv.DictReader(open('data/pc_2008/pc_estimates_2008.csv')))
by=collections.defaultdict(list)
for r in rows:
    code='36' if r['state']=='Telangana' else r['state_code'].zfill(2)
    f=lambda k:(None if r[k]=='' else float(r[k]))
    by[code].append({'pc':int(r['pc']),'name':r['name'],'res':r['reserved'],'seats':[int(x) for x in r['seats'].split()],
      'people':int(r['people_est']),'urban':f('urban_pct'),'sc':f('sc_pct'),'st':f('st_pct'),'hindu':f('hindu_pct'),'muslim':f('muslim_pct'),
      'christian':f('christian_pct'),'other':f('other_pct'),'relcov':f('religion_covers_pct'),'flags':r['flags']})
n=0
for code in sorted(by):
    p=f'site/data/{code}.json'
    if not os.path.exists(p): print('no site file',code); continue
    d=json.load(open(p)); d['pcs']=sorted(by[code],key=lambda x:x['pc'])
    json.dump(d,open(p,'w'),separators=(',',':'),ensure_ascii=False); n+=len(d['pcs'])
print(n,'Lok Sabha seats added to',len(by),'state files')

# Grid cross-check flags (core/grid_crosscheck.py): a seat whose estimate is more than 2x above or below the 1 km grid's people inside its outline
# (grid people at least 50,000) gets 'grid' = those grid people, which the explorer shows as a caution.
for code in sorted(os.listdir('states')):
    f=f'states/{code}/grid_crosscheck.csv'
    if not os.path.exists(f): continue
    flagged={int(r['seat']):int(r['grid_people']) for r in csv.DictReader(open(f)) if r['ratio']!='' and int(r['grid_people'])>=50000 and (float(r['ratio'])>2 or float(r['ratio'])<0.5)}
    for tgt in ([code,'36'] if code=='28' else [code]):
        p=f'site/data/{tgt}.json'
        if not os.path.exists(p): continue
        d=json.load(open(p)); k=0
        for s in d['seats']:
            if s['n'] in flagged: s['grid']=flagged[s['n']]; k+=1
        json.dump(d,open(p,'w'),separators=(',',':'),ensure_ascii=False)
        if k: print(tgt,k,'seats flagged by the grid cross-check')

# Seat notes from states/<code>/config.json ('seat_notes': {seat number: text}), shown as a caution on the seat's panel.
for code in sorted(os.listdir('states')):
    cf=f'states/{code}/config.json'; p=f'site/data/{code}.json'
    if not (os.path.exists(cf) and os.path.exists(p)): continue
    sn=json.load(open(cf)).get('seat_notes')
    if not sn: continue
    d=json.load(open(p))
    for s in d['seats']:
        if str(s['n']) in sn: s['snote']=sn[str(s['n'])]
    json.dump(d,open(p,'w'),separators=(',',':'),ensure_ascii=False); print(code,len(sn),'seat notes added')
