"""Self-test of core/evaluate_new_map.py: feed it Bihar's seats in force as the "proposal" and the pre-2008 Bihar seats as the base map. The tool's numbers must equal
the published before/after row for Bihar (docs/BEFORE_AFTER_2008_summary.csv). Needs work/old/10.geojson (made by core/run_before_2008.py). Output goes to scenarios/test_bihar_2008/.
Usage (repo root): python3 core/test_new_map_tool.py"""
import os,sys,json,csv,glob,subprocess,shapefile
os.makedirs('scenarios',exist_ok=True)
rd=shapefile.Reader(os.environ.get('DM_AC','inputs/datameet/India_AC')); F=[f[0] for f in rd.fields[1:]]
b={}
for sr in rd.iterShapeRecords():
    a=dict(zip(F,sr.record))
    if a['ST_NAME']=='BIHAR' and a['AC_NO']>0: b.setdefault(int(a['AC_NO']),[]).append({'type':'Feature','properties':{'AC_NO':int(a['AC_NO']),'AC_NAME':a['AC_NAME']},'geometry':sr.shape.__geo_interface__})
for pf in sorted(glob.glob('data/outlines/patches/*.geojson')):
    for ft in json.load(open(pf))['features']:
        if ft['properties']['ST_NAME']=='BIHAR': b[ft['properties']['AC_NO']]=[{'type':'Feature','properties':{'AC_NO':ft['properties']['AC_NO'],'AC_NAME':ft['properties'].get('AC_NAME','')},'geometry':ft['geometry']}]
json.dump({'type':'FeatureCollection','features':[f for v in b.values() for f in v]},open('scenarios/bihar_now_input.geojson','w'))
r=subprocess.run(['python3','-I','core/evaluate_new_map.py','--state','10','--new','scenarios/bihar_now_input.geojson','--base','work/old/10.geojson','--name','test_bihar_2008','--reps','5'],capture_output=True,text=True)
if r.returncode: sys.exit(r.stderr[-800:] or r.stdout[-800:])
S=json.load(open('scenarios/test_bihar_2008/summary.json')); row=[x for x in csv.DictReader(open('docs/BEFORE_AFTER_2008_summary.csv')) if x['code']=='10'][0]
bad=[]
for k in ('cv','over30','muslim_dissim','hindu_dissim','sc_dissim','st_dissim','muslim_over50'):
    for side,key in (('base_metrics','before_'),('new_metrics','after_')):
        if abs(float(S[side][k])-float(row[key+k]))>1e-9: bad.append((side,k,S[side][k],row[key+k]))
if bad: sys.exit('MISMATCH with the published before/after row for Bihar: %s'%bad)
print('new-map tool test passed: Bihar before/after numbers reproduced (%d checks)'%14)
