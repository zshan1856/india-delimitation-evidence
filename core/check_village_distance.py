"""For village names in an order list matched to SHRUG villages, report how far (km, approx.) each village's interior point lies from the seat the order lists it under.
Usage: check_village_distance.py PC11_STATE_ID "DATAMEET ST_NAME" LISTS.txt   (env SHRUG, DM_AC). Prints shares inside / within 5 / 10 / 25 km / further, and in no seat at all."""
import sys,os,re,json,collections,difflib,statistics
import shapefile
from shapely.geometry import shape
from shapely import make_valid
from shapely.strtree import STRtree
sid,stname,lists=sys.argv[1:4]
norm=lambda s:re.sub(r'[^a-z]','',(s or '').lower())
byname=collections.defaultdict(list)
for l in open(os.environ['SHRUG']):
    f=json.loads(l);p=f['properties']
    if p['pc11_s_id']==sid: byname[norm(p['tv_name'])].append(shape(f['geometry']))
rd=shapefile.Reader(os.environ['DM_AC']);F=[f[0] for f in rd.fields[1:]];seats={}
for sr in rd.iterShapeRecords():
    a=dict(zip(F,sr.record))
    if a['ST_NAME']==stname and a['AC_NO']>0: seats[a['AC_NO']]=make_valid(shape(sr.shape.__geo_interface__))
names=list(byname);D=[];none=0
allu=None
for l in open(lists):
    s,u=l.strip().split('|',1);s=int(s)
    if s not in seats: continue
    for x in u.split(';'):
        k=norm(x);m=[k] if k in byname else difflib.get_close_matches(k,names,1,0.88)
        if m and len(byname[m[0]])==1:
            c=byname[m[0]][0].representative_point()
            if not any(g.contains(c) for g in seats.values()): none+=1
            D.append(seats[s].distance(c)*111)
n=len(D);print('matched',n,'in no seat at all',none)
for lim in (0.001,5,10,25): print('within %s km of the listed seat: %.1f%%'%(lim,100*sum(d<=lim for d in D)/n))
print('median distance km %.1f'%statistics.median(D))
