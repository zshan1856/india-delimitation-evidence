"""Compare village lists in a delimitation order with the outlines, by village name.
Usage: check_villages_by_name.py PC11_STATE_ID "DATAMEET ST_NAME" LISTS.txt OUT.csv   (env: SHRUG, DM_AC)
LISTS.txt lines: seat|Village1;Village2;...  A listed name is matched to a SHRUG village polygon of the state (exact
or fuzzy ratio >= 0.88) only when the name is unique in the state; the polygon's interior point is then located in the
outline seats. OUT.csv gives, per seat, the matched names and how many fall in the seat the order lists them under.
Small counts per seat: read as a coarse check, not a measurement."""
import sys,os,re,json,csv,collections,difflib
import shapefile
from shapely.geometry import shape
from shapely import make_valid
from shapely.strtree import STRtree
sid,stname,lists,out=sys.argv[1:5]
SHRUG=os.environ.get('SHRUG','/home/claude/dl.bd4rDm/data/shrug-village-pc11.geojsonl')
AC=os.environ.get('DM_AC','/home/claude/dm/m/assembly-constituencies/India_AC')
norm=lambda s:re.sub(r'[^a-z]','',(s or '').lower())
byname=collections.defaultdict(list)
for l in open(SHRUG):
    f=json.loads(l); p=f['properties']
    if p['pc11_s_id']==sid: byname[norm(p['tv_name'])].append(shape(f['geometry']))
rd=shapefile.Reader(AC); F=[f[0] for f in rd.fields[1:]]; seats={}
for sr in rd.iterShapeRecords():
    a=dict(zip(F,sr.record))
    if a['ST_NAME']==stname and a['AC_NO']>0: seats[a['AC_NO']]=make_valid(shape(sr.shape.__geo_interface__))
keys=sorted(seats); tree=STRtree([seats[k] for k in keys]); names=list(byname)
def seat_of(g):
    c=g.representative_point()
    for i in tree.query(c):
        if seats[keys[i]].contains(c): return keys[i]
w=csv.writer(open(out,'w',newline='')); w.writerow(['seat','names_listed','names_matched','matched_inside_listed_seat','pct'])
T=K=0
for l in open(lists):
    s,u=l.strip().split('|'); s=int(s); L=[x for x in u.split(';') if norm(x)]; m=g=0
    for x in L:
        k=norm(x); c=[k] if k in byname else difflib.get_close_matches(k,names,1,0.88)
        if c and len(byname[c[0]])==1: m+=1; g+=(seat_of(byname[c[0]][0])==s)
    w.writerow([s,len(L),m,g,round(100*g/m,1) if m else '']); T+=m; K+=g
print('matched names',T,'inside the listed seat',K,'%.1f%%'%(100*K/max(T,1)))
