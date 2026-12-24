"""Independent check of every seat's people estimate against the CIESIN/SEDAC 1 km 2011 population grid.
For each seat outline the grid's people are summed (cells whose centre lies inside the outline) and compared with the seat's estimate.
The grid is a different disaggregation of the same Census, so a big gap points to a wrong outline, a wrong town shape or a method limit,
not to a different count. Very small seats are noisy (1 km cells). Not used in any estimate.
Usage: grid_crosscheck.py   (run from the repo root; env TOWN_GRID_DIR=<folder of the state GeoTIFFs>, DM_AC=<DataMeet India_AC>)
Writes states/<code>/grid_crosscheck.csv (seat, name, estimate, grid_people, ratio) and docs/GRID_CROSSCHECK_summary.csv."""
import os,sys,json,csv,glob,collections,statistics
import numpy as np, rasterio, shapefile
from rasterio.features import geometry_mask
from shapely.geometry import shape,mapping
from shapely import make_valid
from shapely.ops import unary_union
GC={'01':'jk','02':'hp','03':'pb','05':'uk','06':'hr','07':'dl','08':'rj','09':'up','10':'br','11':'sk','12':'ar','13':'nl','14':'mn','15':'mz','16':'tr','17':'ml','18':'as','19':'wb','20':'jh','21':'od','22':'cg','23':'mp','24':'gj','27':'mh','28':'ap','29':'ka','30':'ga','32':'kl','33':'tn','34':'py'}
GD=os.environ['TOWN_GRID_DIR']; AC=os.environ.get('DM_AC','/home/claude/dm/m/assembly-constituencies/India_AC'); RE=os.getcwd()
NAMES={'10':'BIHAR','24':'GUJARAT','27':'MAHARASHTRA','29':'KARNATAKA','32':'KERALA','28':'ANDHRA PRADESH'}
cfg={}
for f in sorted(glob.glob('states/*/config.json')):
    c=json.load(open(f)); cfg[c['state_code']]=c
    if c.get('datameet_name'): NAMES[c['state_code']]=c['datameet_name']
rd=shapefile.Reader(AC); F=[f[0] for f in rd.fields[1:]]; base=[(dict(zip(F,sr.record)),sr.shape.__geo_interface__) for sr in rd.iterShapeRecords()]
patches=[ft for pf in sorted(glob.glob('data/outlines/patches/*.geojson')) for ft in json.load(open(pf))['features']]
def outlines(code):
    nm=NAMES[code]; by=collections.defaultdict(list); names={}
    if cfg[code].get('outline_file'):
        for f in json.load(open(cfg[code]['outline_file']))['features']: p=f['properties']; by[p['AC_NO']].append(make_valid(shape(f['geometry']))); names[p['AC_NO']]=p['AC_NAME']
    else:
        for a,g in base:
            if a['ST_NAME']==nm and a['AC_NO']>0: by[a['AC_NO']].append(make_valid(shape(g))); names[a['AC_NO']]=a['AC_NAME']
        for ft in patches:
            p=ft['properties']
            if p['ST_NAME']==nm: by[p['AC_NO']]=[make_valid(shape(ft['geometry']))]; names.setdefault(p['AC_NO'],p.get('AC_NAME',''))
    return {k:unary_union(v) for k,v in by.items()},names
def estimates(code):
    E={}
    for c in ([code,'36'] if code=='28' else [code]):
        for r in csv.DictReader(open(glob.glob(f'states/{c}/seat_estimates_*.csv')[0])): E[int(r['seat'])]=int(r['people_est'])
    return E
summ=[]
for code in sorted(c for c in cfg if c!='36'):
    r=rasterio.open(f"{GD}/india-spatial-india-census-2011_population-{GC[code]}.tif"); A=r.read(1).astype(float); A[A>2e9]=0; A[A<0]=0
    O,names=outlines(code); E=estimates(code); rows=[]
    for k in sorted(O):
        if k not in E: continue
        m=geometry_mask([mapping(O[k])],out_shape=A.shape,transform=r.transform,invert=True); g=float(A[m].sum())
        rows.append((k,names.get(k,''),E[k],round(g),round(E[k]/g,2) if g>0 else ''))
    w=csv.writer(open(f'states/{code}/grid_crosscheck.csv','w',newline='')); w.writerow(['seat','name','estimate','grid_people','ratio']); w.writerows(rows)
    big=[x for x in rows if x[3]>=50000 and x[4]!='']
    off=[x for x in big if x[4]>2 or x[4]<0.5]
    med=statistics.median(abs(x[4]-1) for x in big) if big else 0
    summ.append((code,cfg[code]['name'],len(rows),round(med,3),len(off),sum(x[2] for x in rows),sum(x[3] for x in rows)))
    print(code,cfg[code]['name'],len(rows),'median |ratio-1|',round(med,3),'seats off by 2x:',len(off),flush=True)
w=csv.writer(open('docs/GRID_CROSSCHECK_summary.csv','w',newline='')); w.writerow(['code','state','seats_checked','median_abs_ratio_minus_1','seats_off_by_2x','estimate_total','grid_total']); w.writerows(summ)
