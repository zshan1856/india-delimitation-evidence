"""Proof of join per state: how cleanly do SHRUG 2011 village polygons nest inside the DataMeet seat outlines.
Usage: join_test.py STATE_ID DATAMEET_NAME STEP  -> appends a row to /home/claude/audit/join_results.csv
STEP: use every STEP-th village (1 = all)."""
import sys,json,shapefile,collections,csv
from shapely.geometry import shape
from shapely.strtree import STRtree
from shapely import make_valid
from shapely.ops import transform,unary_union
from pyproj import Transformer
sid,dm,step=sys.argv[1],sys.argv[2],int(sys.argv[3])
T=Transformer.from_crs(4326,'+proj=aea +lat_1=12 +lat_2=28 +lat_0=20 +lon_0=78 +datum=WGS84 +units=m',always_xy=True).transform
rd=shapefile.Reader('/home/claude/dm/m/assembly-constituencies/India_AC'); F=[f[0] for f in rd.fields[1:]]
by=collections.defaultdict(list)
for sr in rd.iterShapeRecords():
    a=dict(zip(F,sr.record))
    if a['ST_NAME']==dm and a['AC_NO']>0: by[a['AC_NO']].append(make_valid(shape(sr.shape.__geo_interface__)))
keys=list(by); seats=[transform(T,unary_union(by[k])) for k in keys]; tree=STRtree(seats)
n=clean90=clean99=0; area=a90=out=0.0; seen=0
with open('/home/claude/dl.bd4rDm/data/shrug-village-pc11.geojsonl') as f:
    for i,l in enumerate(f):
        if '"pc11_s_id": "%s"'%sid not in l[:80]: continue
        seen+=1
        if seen%step: continue
        g=make_valid(transform(T,shape(json.loads(l)['geometry'])))
        if g.is_empty or g.area<=0: continue
        ar=g.area; best=0.0; tot=0.0
        for j in tree.query(g,predicate='intersects'):
            x=g.intersection(seats[j]).area; tot+=x; best=max(best,x)
        n+=1; area+=ar; out+=max(0,ar-tot)
        if best/ar>=0.9: clean90+=1; a90+=ar
        if best/ar>=0.99: clean99+=1
sa=sum(s.area for s in seats)
row=[dm,sid,seen,n,len(keys),round(100*clean90/n,1),round(100*clean99/n,1),round(100*a90/area,1),round(100*out/area,1),round(area/1e6),round(sa/1e6)]
with open('/home/claude/audit/join_results.csv','a',newline='') as o: csv.writer(o).writerow(row)
print(row)
