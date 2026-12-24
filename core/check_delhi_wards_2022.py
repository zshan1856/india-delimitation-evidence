"""Compare a Delhi ward file (2022 MCD wards with AC_No and TotalPop, e.g. bharatlas 'wards_delhi.geojson') with the DataMeet Delhi seats.
Usage: check_delhi_wards_2022.py WARDS.geojson   (env DM_AC)
Prints: share of wards whose interior point lies in the seat named by their AC_No label, and how many misses are neighbouring seats.
The ward file is NOT stored in this repo (licence unknown); results are summarised in docs/ORDER_CHECKS.md."""
import sys,os,json,collections
import shapefile
from shapely.geometry import shape
from shapely import make_valid
from shapely.strtree import STRtree
d=json.load(open(sys.argv[1]))
rd=shapefile.Reader(os.environ.get('DM_AC','/home/claude/dm/m/assembly-constituencies/India_AC'));F=[x[0] for x in rd.fields[1:]];S={}
for sr in rd.iterShapeRecords():
    a=dict(zip(F,sr.record))
    if a['ST_NAME']=='DELHI' and a['AC_NO']>0: S[a['AC_NO']]=make_valid(shape(sr.shape.__geo_interface__))
ks=sorted(S);T=STRtree([S[k] for k in ks]);ok=n=adj=0
for f in d['features']:
    p=f['properties']
    if p.get('AC_No') is None: continue
    c=make_valid(shape(f['geometry'])).representative_point();r=None
    for i in T.query(c):
        if S[ks[i]].contains(c): r=ks[i]
    n+=1
    if r==p['AC_No']: ok+=1
    elif r and S[r].distance(S[p['AC_No']])<0.002: adj+=1
print('wards',n,'inside labelled seat',ok,'%.1f%%'%(100*ok/n),'misses in a neighbouring seat',adj,'of',n-ok)
