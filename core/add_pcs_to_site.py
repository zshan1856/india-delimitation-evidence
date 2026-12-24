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
