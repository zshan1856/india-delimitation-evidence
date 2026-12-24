"""Why does a seat's estimate differ from the 1 km grid inside its outline? Lists the Census units (towns first) that touch the seat:
their people, the share of the unit's shape that lies in the seat, and the grid's people inside that overlap.
Usage: inspect_seat_grid.py STATE_CODE DATAMEET_NAME SEAT_NO   (env CENSUS_DIR, SHRUG, DM_AC, TOWN_GRID_DIR, REPO as for estimate_seats.py)"""
import sys,os,csv,json,glob
import numpy as np, rasterio, shapefile
from rasterio.features import geometry_mask
from shapely.geometry import shape,mapping
from shapely import make_valid
from shapely.ops import unary_union
st,dm,seat=sys.argv[1],sys.argv[2],int(sys.argv[3])
CD=os.environ.get('CENSUS_DIR','/home/claude/census'); SH=os.environ['SHRUG']; AC=os.environ['DM_AC']
GC={'07':'dl','28':'ap','29':'ka','01':'jk','27':'mh'}
r=rasterio.open(os.environ['TOWN_GRID_DIR']+'/india-spatial-india-census-2011_population-%s.tif'%GC[st]); A=r.read(1).astype(float); A[A>2e9]=0; A[A<0]=0
geom=None
if AC.endswith('.geojson'):
    for f in json.load(open(AC))['features']:
        if f['properties']['AC_NO']==seat: geom=make_valid(shape(f['geometry']))
else:
    rd=shapefile.Reader(AC); F=[f[0] for f in rd.fields[1:]]; gs=[]
    for sr in rd.iterShapeRecords():
        a=dict(zip(F,sr.record))
        if a['ST_NAME']==dm and a['AC_NO']==seat: gs.append(make_valid(shape(sr.shape.__geo_interface__)))
    geom=unary_union(gs)
for pf in sorted(glob.glob(os.path.join(os.environ.get('REPO','.'),'data/outlines/patches/*.geojson'))):
    for ft in json.load(open(pf))['features']:
        if ft['properties']['ST_NAME']==dm and ft['properties']['AC_NO']==seat: geom=make_valid(shape(ft['geometry']))
def gsum(g):
    if g.is_empty: return 0
    return float(A[geometry_mask([mapping(g)],out_shape=A.shape,transform=r.transform,invert=True)].sum())
print('seat',seat,'area km2 (deg^2 x 10^4 approx)',round(geom.area*1e4,1),'grid in outline',round(gsum(geom)))
vil={};twn={}
for x in list(csv.reader(open(CD+'/pca_village.csv')))[1:]:
    if x[0]==st and x[6]=='VILLAGE': vil[(x[1],x[2],x[3])]=int(x[10])
tw={}
for x in list(csv.reader(open(CD+'/pca_town.csv')))[1:]:
    if x[0]==st and x[6]=='TOWN' and x[8]=='Urban': tw.setdefault((x[1],x[2],x[3]),[]).append((x[7],int(x[10])))
TDT={(a,c):(a,b,c) for (a,b,c) in tw if b=='99999'}
rows=[]; vp=0; vg=0
for l in open(SH):
    if '"pc11_s_id": "%s"'%st not in l[:80]: continue
    d=json.loads(l); p=d['properties']; k=(str(p['pc11_d_id']).zfill(3),str(p['pc11_sd_id']).zfill(5),str(p['pc11_tv_id']).zfill(6))
    if k not in vil and k not in tw and (k[0],k[2]) in TDT: k=TDT[(k[0],k[2])]
    g=shape(d['geometry'])
    if not g.intersects(geom): continue
    g=make_valid(g); inter=g.intersection(geom); fr=inter.area/g.area if g.area else 0
    if k in tw:
        use=[x for x in tw[k] if '+ OG' in x[0]] or tw[k]; rows.append((sum(x[1] for x in use),use[0][0],fr,gsum(inter),gsum(g)))
    elif k in vil: vp+=vil[k]*fr; vg+=gsum(inter)
print('villages: people by area share',round(vp),'grid in their overlap',round(vg))
for pop,n,fr,gi,gt in sorted(rows,reverse=True)[:14]: print('town %-38s pop %9d  in-seat share %.2f  grid in overlap %8d  grid in whole shape %9d'%(n[:38],pop,fr,gi,gt))
