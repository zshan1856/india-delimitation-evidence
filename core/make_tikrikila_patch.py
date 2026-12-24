"""Meghalaya: Tikrikila C.D. Block villages that the DataMeet outline puts in seat 40 (Bajengdoba) are given to seats 44 or 45,
as the 2008 order lists the block under 44 and 45 only. Which of the two is decided by the nearest village whose name the order
lists (matched by name inside the block): approximate at village level, certain at block level.
Usage: make_tikrikila_patch.py ORDER_VILLAGES_44_45.txt OUT.geojson   (env SHRUG, DM_AC)"""
import sys,os,re,json,difflib,collections
import shapefile,shapely
from shapely.geometry import shape,mapping
from shapely.ops import unary_union
from shapely import make_valid
lists,out=sys.argv[1:3]
norm=lambda s:re.sub(r'[^a-z]','',(s or '').lower())
V=[]
for l in open(os.environ['SHRUG']):
    f=json.loads(l);p=f['properties']
    if p['pc11_s_id']=='17' and p['pc11_d_id']=='293' and p['pc11_sd_id']=='01964': V.append((norm(p['tv_name']),make_valid(shape(f['geometry']))))
rd=shapefile.Reader(os.environ['DM_AC']);F=[x[0] for x in rd.fields[1:]];S={};N={}
for sr in rd.iterShapeRecords():
    a=dict(zip(F,sr.record))
    if a['ST_NAME']=='MEGHALAYA' and a['AC_NO'] in (40,44,45): S[a['AC_NO']]=make_valid(shape(sr.shape.__geo_interface__));N[a['AC_NO']]=a['AC_NAME']
def seat(g):
    c=g.representative_point()
    for k,s in S.items():
        if s.contains(c): return k
anch=[]
for l in open(lists):
    s,u=l.strip().split('|',1)
    if s not in('44','45'): continue
    for x in u.split(';'):
        k=norm(x)
        for n,g in V:
            if n==k or (len(k)>4 and difflib.SequenceMatcher(None,k,n).ratio()>=0.88): anch.append((int(s),g.representative_point()))
move={44:[],45:[]}
for n,g in V:
    if seat(g)==40:
        c=g.representative_point(); s=min(anch,key=lambda a:a[1].distance(c))[0]; move[s].append(g)
print('villages moved out of seat 40: to 44',len(move[44]),'to 45',len(move[45]))
def close(gs): return unary_union(gs).buffer(0.01).buffer(-0.01)
m44,m45=close(move[44]),close(move[45]) if move[45] else None
new40=S[40].difference(unary_union([m for m in (m44,m45) if m is not None]))
new44=unary_union([S[44],m44]).buffer(0.0005).buffer(-0.0005)
new45=unary_union([S[45]]+([m45] if m45 is not None else [])).buffer(0.0005).buffer(-0.0005)
def clean(g):
    g=make_valid(shapely.set_precision(make_valid(g),1e-5))
    if g.geom_type=='GeometryCollection': g=unary_union([x for x in g.geoms if x.geom_type in('Polygon','MultiPolygon')])
    return g
note='Tikrikila block villages moved from Bajengdoba (40) to Raksamgre (44) / Tikrikila (45) following the 2008 Delimitation Order (ECI), Schedule XIX; village shapes SHRUG (CC BY-NC-SA 4.0); split between 44 and 45 by nearest order-listed village (approximate)'
feats=[{'type':'Feature','properties':{'ST_NAME':'MEGHALAYA','AC_NO':k,'AC_NAME':N[k],'SOURCE':note},'geometry':mapping(clean(g))} for k,g in ((40,new40),(44,new44),(45,new45))]
json.dump({'type':'FeatureCollection','features':feats},open(out,'w'))
