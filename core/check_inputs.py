"""Check that the external inputs are in place (inputs/ in the repo root, or the paths in the environment variables) and, with --hash,
that they are byte-identical to the files the published outputs were built from (data/INPUTS_SHA256.txt).
Usage: python3 core/check_inputs.py [--hash]      Exit code 1 if something is missing or different. See docs/REPRODUCE.md."""
import os,sys,hashlib
census=os.environ.get('CENSUS_DIR','inputs/census'); shrug=os.environ.get('SHRUG','inputs/shrug-village-pc11.geojsonl'); ac=os.environ.get('DM_AC','inputs/datameet/India_AC')
grid=os.environ.get('TOWN_GRID_DIR','inputs/grid')
need={'Census village counts':census+'/pca_village.csv','Census town counts':census+'/pca_town.csv','SHRUG village shapes':shrug,
      'DataMeet outlines (.shp)':ac+'.shp','DataMeet outlines (.dbf)':ac+'.dbf'}
bad=0
for k,p in need.items():
    ok=os.path.exists(p); bad+=not ok; print(('ok      ' if ok else 'MISSING ')+k+': '+p)
for q in ('inputs/electors/inrolls_AE_2023_2026.csv.gz','inputs/electors/tcpd_All_States_AE.csv.gz'):
    ok=os.path.exists(q); print(('ok      ' if ok else 'MISSING ')+'electors (only for core/build_electors.py): '+q)
ok=os.path.exists('inputs/old_ac/AC_All_Final.shp'); print(('ok      ' if ok else 'MISSING ')+'pre-2008 seats (only for core/run_before_2008.py): inputs/old_ac/AC_All_Final.shp')
n=len([f for f in os.listdir(grid) if f.endswith('.tif')]) if os.path.isdir(grid) else 0
print(('ok      ' if n>=30 else 'MISSING ')+f'CIESIN 1 km grid GeoTIFFs: {n} in {grid} (without them towns are split by area: estimates will differ)'); bad+=n<30
if '--hash' in sys.argv:
    root=os.path.dirname(os.path.commonpath([census,shrug,ac+'.shp',grid])) if False else None
    for line in open('data/INPUTS_SHA256.txt'):
        h,rel=line.split(None,1); rel=rel.strip()
        cands=[os.path.join('inputs',rel)]+([os.path.join(census,rel.split('/',1)[1])] if rel.startswith('census/') else [])+([shrug] if rel.startswith('shrug') else [])+([ac+os.path.splitext(rel)[1]] if rel.startswith('datameet/') else [])+([os.path.join(grid,rel.split('/',1)[1])] if rel.startswith('grid/') else [])+([os.path.join('inputs',rel)] if rel.startswith(('electors/','old_ac/')) else [])
        p=next((c for c in cands if os.path.exists(c)),None)
        if p is None: print('MISSING',rel); bad+=1; continue
        d=hashlib.sha256()
        with open(p,'rb') as f:
            for b in iter(lambda:f.read(1<<24),b''): d.update(b)
        if d.hexdigest()!=h: print('DIFFERENT',rel); bad+=1
    print('hash check done' if not bad else 'hash check: problems found')
sys.exit(1 if bad else 0)
