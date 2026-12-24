"""Estimates 2011 Census people, SC, ST, religion and mother tongue on the PRE-2008 assembly seats (the maps before the 2008 delimitation),
state by state, with the same method and settings as core/run_all_states.py. Writes states/<code>/before_2008/ (numbers only: no outlines are stored).
Input (not stored; research use with attribution, see data/outlines/SOURCE_PRE2008.md): inputs/old_ac/AC_All_Final.shp, the corrected pre-2008
assembly map of Sandip Sukhtankar and Manasa Patnam, 4,109 seats in the 1976 framework. Its State column is unreliable; ST_CODE is used.
Not run for Arunachal, Assam, Manipur, Nagaland, Jharkhand (not redrawn in 2008) or J&K (the file holds 76 of its seats).
Usage (repo root): python3 core/run_before_2008.py [CODE ...]"""
import os,sys,json,glob,subprocess,shutil,shapefile
WORK='work/old'; os.makedirs(WORK,exist_ok=True)
R=os.getcwd()
SC={'S01':'28','S04':'10','S05':'30','S06':'24','S07':'06','S08':'02','S10':'29','S11':'32','S12':'23','S13':'27','S15':'17','S16':'15','S18':'21','S19':'03','S20':'08','S21':'11','S22':'33','S23':'16','S24':'09','S25':'19','S26':'22','S28':'05','U05':'07','U07':'34'}
cfg={}
for f in sorted(glob.glob('states/*/config.json')):
    c=json.load(open(f)); cfg[c['state_code']]=c
want=sys.argv[1:] or [c for c in SC.values()]
rd=shapefile.Reader('inputs/old_ac/AC_All_Final',encoding='latin-1'); F=[f[0] for f in rd.fields[1:]]
feats={}
for sr in rd.iterShapeRecords():
    a=dict(zip(F,sr.record)); code=SC.get(a['ST_CODE'])
    if code and int(a['AC_NO'])>0: feats.setdefault(code,[]).append({'type':'Feature','properties':{'AC_NO':int(a['AC_NO']),'AC_NAME':a['AC_NAME'].strip().title(),'DIST':a['DIST_NAME']},'geometry':sr.shape.__geo_interface__})
for code,fs in feats.items(): json.dump({'type':'FeatureCollection','features':fs},open(f'{WORK}/{code}.geojson','w'))
env=dict(os.environ,REPO=R)
if 'TOWN_GRID_DIR' not in env and os.path.isdir('inputs/grid'): env['TOWN_GRID_DIR']=os.path.abspath('inputs/grid')
NO_GRID={'14','15'}
def run(code):
    e=dict(env); e['DM_AC']=os.path.abspath(f'{WORK}/{code}.geojson')
    if code in NO_GRID: e.pop('TOWN_GRID_DIR',None)
    if cfg[code].get('pool_all_towns'): e['TOWN_POOL']='all'; e['TOWN_GRID_N']='200'
    tmp=f'{WORK}/run_{code}.csv'; e['DIST_OUT']=f'{WORK}/run_{code}_districts.csv'
    r=subprocess.run(['python3','-I','core/estimate_seats.py',code,'PRE2008_'+code,tmp],env=e,capture_output=True,text=True)
    print(code,cfg[code]['name'],r.stdout.strip().splitlines()[-1][:140] if r.stdout.strip() else r.stderr[-300:],flush=True)
    return tmp,tmp.replace('.csv','_languages.csv')
import csv,collections
TGD={str(x) for x in range(532,542)}   # Census 2011 district codes of the ten Telangana districts (undivided Andhra Pradesh code 28)
def put(code,rows_src,lang_src,dists,keep=None):
    d=f'states/{code}/before_2008'; os.makedirs(d,exist_ok=True)
    for src,name in ((rows_src,'seat_estimates_census2011_on_pre2008_map.csv'),(lang_src,'seat_languages_census2011_on_pre2008_map.csv')):
        rows=list(csv.reader(open(src))); w=csv.writer(open(f'{d}/{name}','w',newline='')); w.writerow(rows[0])
        for r in rows[1:]:
            if keep is None or r[0] in keep: w.writerow(r)
    w=csv.writer(open(f'{d}/seat_districts_census2011.csv','w',newline='')); w.writerow(['district','seat','people'])
    for r in list(csv.reader(open(dists)))[1:]:
        if keep is None or r[1] in keep: w.writerow(r)
for code in want:
    if code=='36': continue
    a,b=run(code); dst=f'{WORK}/run_{code}_districts.csv'
    if code=='28':
        main=collections.defaultdict(lambda:collections.defaultdict(float))
        for r in list(csv.reader(open(dst)))[1:]: main[r[1]][r[0]]+=float(r[2])
        tg={s for s,dd in main.items() if max(dd,key=dd.get) in TGD}
        allseats={r[0] for r in list(csv.reader(open(a)))[1:]}
        put('36',a,b,dst,tg); put('28',a,b,dst,allseats-tg); print('Telangana seats',len(tg),'Andhra Pradesh seats',len(allseats-tg))
    else: put(code,a,b,dst)
