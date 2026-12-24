"""Per-seat patch from the Susewind 2014 assembly layer (Raphael Susewind, CC BY-NC-SA 4.0).
Seats in SEATS take the Susewind shape; seats in TRIM keep their DataMeet shape minus the new shapes (so nothing overlaps).
Usage: make_susewind_patch.py "Madhya Pradesh" "MADHYA PRADESH" 204,205,206,207,208 203,210,211 OUT.geojson   (env SUSEWIND, DM_AC)"""
import sys,os,json
import shapefile,shapely
from shapely.geometry import shape,mapping
from shapely.ops import unary_union
from shapely import make_valid
sw_state,dm_state,seats,trim,out=sys.argv[1:6]
seats=[int(x) for x in seats.split(',')]; trim=[int(x) for x in trim.split(',') if x]
SW={};NM={};SWN={}
for l in open(os.environ['SUSEWIND']):
    f=json.loads(l);p=f['properties']
    if p['state']==sw_state and p['ac'] in seats: SW[p['ac']]=make_valid(shape(f['geometry'])); SWN[p['ac']]=p['ac_name'].title()
rd=shapefile.Reader(os.environ['DM_AC']);F=[x[0] for x in rd.fields[1:]];DM={}
for sr in rd.iterShapeRecords():
    a=dict(zip(F,sr.record))
    if a['ST_NAME']==dm_state and a['AC_NO'] in seats+trim: DM[a['AC_NO']]=make_valid(shape(sr.shape.__geo_interface__)); NM[a['AC_NO']]=a['AC_NAME']
new=unary_union(list(SW.values()))
def clean(g):
    g=make_valid(shapely.set_precision(make_valid(g),1e-5))
    if g.geom_type=='GeometryCollection': g=unary_union([x for x in g.geoms if x.geom_type in('Polygon','MultiPolygon')])
    return g
note='Shapes of seats %s: Raphael Susewind, "Where to Vote" constituency boundaries (2014), Bielefeld University, CC BY-NC-SA 4.0; neighbouring seats %s trimmed by DataMeet shapes minus these'%(','.join(map(str,seats)),','.join(map(str,trim)))
feats=[]
for k in seats:
    nm=NM.get(k) or SWN[k]
    feats.append({'type':'Feature','properties':{'ST_NAME':dm_state,'AC_NO':k,'AC_NAME':nm,'SOURCE':note},'geometry':mapping(clean(SW[k]))})
for k in trim:
    feats.append({'type':'Feature','properties':{'ST_NAME':dm_state,'AC_NO':k,'AC_NAME':NM[k],'SOURCE':note},'geometry':mapping(clean(DM[k].difference(new)))})
json.dump({'type':'FeatureCollection','features':feats},open(out,'w'))
print({f['properties']['AC_NO']:round(shape(f['geometry']).area*1e4,1) for f in feats})
