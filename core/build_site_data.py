"""Build the explorer's per-state data files: simplified seat outlines as SVG paths plus the seat tables.
Usage: build_site_data.py  (reads states/*/, the DataMeet outline file; writes site/data/<code>.json and site/data/index.json)"""
import os,re,json,csv,glob,collections
import shapefile
from shapely.geometry import shape,mapping
from shapely import make_valid
from shapely.ops import unary_union
import math
RE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AC=os.environ.get('DM_AC','/home/claude/dm/m/assembly-constituencies/India_AC')
NAMES={'10':'BIHAR','24':'GUJARAT','27':'MAHARASHTRA','29':'KARNATAKA','32':'KERALA'}
rd=shapefile.Reader(AC); F=[f[0] for f in rd.fields[1:]]
geo=collections.defaultdict(lambda:collections.defaultdict(list)); meta={}
for sr in rd.iterShapeRecords():
    a=dict(zip(F,sr.record))
    for code,nm in NAMES.items():
        if a['ST_NAME']==nm and a['AC_NO']>0:
            geo[code][a['AC_NO']].append(make_valid(shape(sr.shape.__geo_interface__))); meta[(code,a['AC_NO'])]=a
def paths(g,k,tol):
    g=g.simplify(tol,preserve_topology=True); out=[]
    polys=[g] if g.geom_type=='Polygon' else [p for p in getattr(g,'geoms',[]) if p.geom_type=='Polygon']
    for p in polys:
        for ring in [p.exterior]+list(p.interiors):
            pts=[(round(x*k[0],3),round(-y,3)) for x,y in ring.coords]
            out.append('M'+'L'.join(f'{x} {y}' for x,y in pts)+'Z')
    return ''.join(out)
index=[]
for code,nm in NAMES.items():
    cfg=json.load(open(f'{RE}/states/{code}/config.json'))
    est={r['seat']:r for r in csv.DictReader(open(f'{RE}/states/{code}/seat_estimates_census2011_on_datameet_map.csv'))}
    lan={r['seat']:r for r in csv.DictReader(open(f'{RE}/states/{code}/seat_languages_census2011_on_datameet_map.csv'))}
    allg=unary_union([g for v in geo[code].values() for g in v]); minx,miny,maxx,maxy=allg.bounds
    k=(math.cos(math.radians((miny+maxy)/2)),); tol=0.004 if (maxx-minx)<8 else 0.01
    seats=[]
    for no,gl in sorted(geo[code].items()):
        e=est.get(str(no)); l=lan.get(str(no))
        if not e: continue
        tags=re.search(r'\((SC|ST)',meta[(code,no)]['AC_NAME'].upper())
        langs=[(h,float(v)) for h,v in l.items() if h not in('seat','name','all_other_mother_tongues_pct') and float(v)>=1] if l else []
        langs=sorted(langs,key=lambda x:-x[1])[:4]
        seats.append(dict(n=no,name=meta[(code,no)]['AC_NAME'].strip(),res=tags.group(1) if tags else '',d=paths(unary_union(gl),k,tol),
          people=int(float(e['people_est'])),urban=float(e['urban_pct']),sc=float(e['sc_pct']),st=float(e['st_pct']),
          hindu=float(e['hindu_pct']),muslim=float(e['muslim_pct']),christian=float(e['christian_pct']),other=float(e['other_pct']),
          covers=e.get('covers_seats',''),langs=langs))
    vb=[round(minx*k[0],3),round(-maxy,3),round((maxx-minx)*k[0],3),round(maxy-miny,3)]
    tot=sum(s['people'] for s in seats)
    ref={g:round(sum(s['people']*s[g] for s in seats)/tot,1) for g in('urban','sc','st','hindu','muslim','christian','other')}
    json.dump(dict(code=code,name=cfg['name'],seats_expected=cfg['assembly_seats'],range_religion=cfg['range_religion'],range_sc_st=cfg['range_sc_st'],viewBox=vb,ref=ref,seats=seats,note=cfg.get('notes','')),open(f'{RE}/site/data/{code}.json','w'),separators=(',',':'))
    index.append(dict(code=code,name=cfg['name'],seats=len(seats)))
    print(code,cfg['name'],len(seats),'seats',os.path.getsize(f'{RE}/site/data/{code}.json')//1024,'KB')
json.dump(index,open(f'{RE}/site/data/index.json','w'))
