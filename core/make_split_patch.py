"""Move one Census sub-district from one outline seat to another, using SHRUG village shapes, and write a patch.
Usage: make_split_patch.py PC11_STATE_ID "DATAMEET ST_NAME" PC11_DISTRICT PC11_SUBDISTRICT FROM_SEAT TO_SEAT SOURCE_NOTE OUT.geojson
(env SHRUG, DM_AC). The sub-district's villages are joined (closing buffer 0.01 deg), cut out of FROM_SEAT and added to TO_SEAT.
Output holds the two changed seats, with properties ST_NAME, AC_NO, AC_NAME, SOURCE. Use only where the order text clearly gives the unit to TO_SEAT."""
import sys,os,json
import shapefile
import shapely
from shapely.geometry import shape,mapping
from shapely.ops import unary_union
from shapely import make_valid
sid,st,d,sd,fa,ta,note,out=sys.argv[1:9]; fa=int(fa); ta=int(ta)
vs=[]
for l in open(os.environ['SHRUG']):
    f=json.loads(l);p=f['properties']
    if p['pc11_s_id']==sid and p['pc11_d_id']==d and p['pc11_sd_id']==sd: vs.append(make_valid(shape(f['geometry'])))
print('villages',len(vs))
P=unary_union(vs).buffer(0.01).buffer(-0.01)
rd=shapefile.Reader(os.environ['DM_AC']);F=[f[0] for f in rd.fields[1:]];S={};N={}
for sr in rd.iterShapeRecords():
    a=dict(zip(F,sr.record))
    if a['ST_NAME']==st and a['AC_NO'] in (fa,ta): S[a['AC_NO']]=make_valid(shape(sr.shape.__geo_interface__));N[a['AC_NO']]=a['AC_NAME']
cut=P.intersection(S[fa])
print('moved area share of FROM seat: %.1f%%'%(100*cut.area/S[fa].area))
newf=make_valid(S[fa].difference(cut)); newt=make_valid(unary_union([S[ta],cut]).buffer(0.0005).buffer(-0.0005))
def clean(g):
    g=shapely.set_precision(make_valid(g),1e-5); g=make_valid(g)
    if g.geom_type=='GeometryCollection': g=unary_union([x for x in g.geoms if x.geom_type in ('Polygon','MultiPolygon')])
    return g
newf,newt=clean(newf),clean(newt)
feats=[{'type':'Feature','properties':{'ST_NAME':st,'AC_NO':k,'AC_NAME':N[k],'SOURCE':note},'geometry':mapping(g)} for k,g in ((fa,newf),(ta,newt))]
json.dump({'type':'FeatureCollection','features':feats},open(out,'w'))
