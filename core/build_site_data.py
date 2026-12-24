"""Build the explorer's per-state data files: simplified seat outlines as SVG paths plus the seat tables.
Usage: build_site_data.py  (reads states/*/, the DataMeet outline file; writes site/data/<code>.json and site/data/index.json)"""
import os,re,json,csv,glob,collections
import shapefile
from shapely.geometry import shape,mapping
from shapely import make_valid
from shapely.ops import unary_union
import math
RE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AC=os.environ.get('DM_AC','inputs/datameet/India_AC')
NAMES={'10':'BIHAR','24':'GUJARAT','27':'MAHARASHTRA','29':'KARNATAKA','32':'KERALA'}
for _f in sorted(glob.glob(RE+'/states/*/config.json')):
    _c=json.load(open(_f))
    if _c.get('datameet_name'): NAMES[_c['state_code']]=_c['datameet_name']
rd=shapefile.Reader(AC); F=[f[0] for f in rd.fields[1:]]
geo=collections.defaultdict(lambda:collections.defaultdict(list)); meta={}
for sr in rd.iterShapeRecords():
    a=dict(zip(F,sr.record))
    for code,nm in NAMES.items():
        if a['ST_NAME']==nm and a['AC_NO']>0:
            geo[code][a['AC_NO']].append(make_valid(shape(sr.shape.__geo_interface__))); meta[(code,a['AC_NO'])]=a
for _f in sorted(glob.glob(RE+'/states/*/config.json')):   # states whose outlines come from their own GeoJSON (Jammu and Kashmir 2022)
    _c=json.load(open(_f))
    if _c.get('outline_file'):
        for ft in json.load(open(RE+'/'+_c['outline_file']))['features']:
            pr=ft['properties']; geo[_c['state_code']][pr['AC_NO']].append(make_valid(shape(ft['geometry'])))
            meta[(_c['state_code'],pr['AC_NO'])]=dict(AC_NAME=pr['AC_NAME']+(' ('+pr['RESERVED']+')' if pr.get('RESERVED') in('SC','ST') else ''))
for _pf in sorted(glob.glob(RE+'/data/outlines/patches/*.geojson')):   # per-seat patches, see data/outlines/SOURCE.md
    for _ft in json.load(open(_pf))['features']:
        _p=_ft['properties']
        for _code,_nm in NAMES.items():
            if _nm==_p['ST_NAME'] and (_code,_p['AC_NO']) in meta: geo[_code][_p['AC_NO']]=[make_valid(shape(_ft['geometry']))]
def paths(g,k,tol):
    g=g.simplify(tol,preserve_topology=True); out=[]
    polys=[g] if g.geom_type=='Polygon' else [p for p in getattr(g,'geoms',[]) if p.geom_type=='Polygon']
    for p in polys:
        for ring in [p.exterior]+list(p.interiors):
            pts=[(round(x*k[0],3),round(-y,3)) for x,y in ring.coords]
            out.append('M'+'L'.join(f'{x} {y}' for x,y in pts)+'Z')
    return ''.join(out)
index=[]
for code,nm in sorted(NAMES.items(),key=lambda x:json.load(open(f'{RE}/states/{x[0]}/config.json'))['name']):
    cfg=json.load(open(f'{RE}/states/{code}/config.json'))
    _ef=f'{RE}/states/{code}/seat_estimates_census2011_on_datameet_map.csv'
    if not os.path.exists(_ef): continue
    est={r['seat']:r for r in csv.DictReader(open(_ef))}
    has_rel=cfg.get('range_religion') is not None
    _lf=f'{RE}/states/{code}/seat_languages_census2011_on_datameet_map.csv'
    lan={r['seat']:r for r in csv.DictReader(open(_lf))} if os.path.exists(_lf) else {}
    geo[code]={n:g for n,g in geo[code].items() if str(n) in est}   # a state estimated together with another (Andhra Pradesh and Telangana) keeps only its own seats
    allg=unary_union([g for v in geo[code].values() for g in v]); minx,miny,maxx,maxy=allg.bounds
    k=(math.cos(math.radians((miny+maxy)/2)),); tol=0.004 if (maxx-minx)<8 else 0.01
    _of=f'{RE}/states/{code}/order_seats_2008.csv'
    order={int(r['seat']):r for r in csv.DictReader(open(_of))} if os.path.exists(_of) else {}
    ext={}   # extent check against the order's unit lists (states/<code>/extent_check_units.csv or extent_check_mandals.csv)
    for _n in (() if code in ('16','11') else ('extent_check_units.csv','extent_check_mandals.csv')):   # Tripura and Sikkim lists are not at Census-unit level: no usable check (docs/ORDER_CHECKS.md)
        _xf=f'{RE}/states/{code}/{_n}'
        if os.path.exists(_xf):
            for r in csv.DictReader(open(_xf)):
                if int(float(r.get('rural_people_in_matched_units') or r.get('rural_people_in_matched_mandals')))>=20000: ext[int(r['seat'])]=(float(r.get('pct_in_units_the_order_lists_for_this_seat') or r.get('pct_in_mandals_the_order_lists_for_this_seat')),int(float(r.get('rural_people_in_matched_units') or r.get('rural_people_in_matched_mandals'))))
    seats=[]
    for no,gl in sorted(geo[code].items()):
        e=est.get(str(no)); l=lan.get(str(no))
        if not e: continue
        tags=re.search(r'\((SC|ST)(\)|$)',meta[(code,no)]['AC_NAME'].upper().strip())
        od=order.get(no)   # the order's own name and SC/ST tag, where we have its text (states/<code>/order_seats_2008.csv)
        langs=[(h,float(v)) for h,v in l.items() if h not in('seat','name','all_other_mother_tongues_pct') and float(v)>=1] if l else []
        langs=sorted(langs,key=lambda x:-x[1])[:4]
        seats.append(dict(n=no,name=od['name'] if od else meta[(code,no)]['AC_NAME'].strip(),res=(od['reserved'] if od['reserved']!='GEN' else '') if od else (tags.group(1) if tags else ''),d=paths(unary_union(gl),k,tol),
          people=int(float(e['people_est'])),urban=float(e['urban_pct']),sc=float(e['sc_pct']),st=float(e['st_pct']),
          hindu=float(e['hindu_pct']) if has_rel else None,muslim=float(e['muslim_pct']) if has_rel else None,christian=float(e['christian_pct']) if has_rel else None,other=float(e['other_pct']) if has_rel else None,
          covers=e.get('covers_seats',''),langs=langs,ext=(round(ext[no][0],1) if no in ext else None),extp=(ext[no][1] if no in ext else None)))
    wseats=[]   # seats built from Census ward tables, no map shape (states/<code>/city_seats_from_wards_2011.csv)
    _wf=f'{RE}/states/{code}/city_seats_from_wards_2011.csv'
    if os.path.exists(_wf):
        for r in csv.DictReader(open(_wf)):
            od=order.get(int(r['seat'])); pp=int(r['people_2011'])
            wseats.append(dict(n=int(r['seat']),name=r['name'].replace(' (SC)','').replace(' (ST)',''),res=(od['reserved'] if od and od['reserved']!='GEN' else ''),city=r['city'],wards=r['wards_in_order'],people=pp,sc=round(100*int(r['sc_2011'])/pp,1),st=round(100*int(r['st_2011'])/pp,1),scn=int(r['sc_2011']),stn=int(r['st_2011']),note=r['note']))
    vb=[round(minx*k[0],3),round(-maxy,3),round((maxx-minx)*k[0],3),round(maxy-miny,3)]
    tot=sum(s['people'] for s in seats)
    ref={g:round(sum(s['people']*s[g] for s in seats)/tot,1) for g in(('urban','sc','st','hindu','muslim','christian','other') if has_rel else ('urban','sc','st'))}
    stress={}   # 90th percentile of the change in a seat's share when all outlines are moved 5 km (core/test_outline_shift.py): a stress test, not an error
    _sf=f'{RE}/states/{code}/TEST_outline_shift_5km.csv'
    if os.path.exists(_sf):
        _r=list(csv.DictReader(open(_sf)))
        _p=lambda v:(lambda x:round(x[min(len(x)-1,int(.9*len(x)))],1))(sorted(v)) if v else None
        stress=dict(sc=_p([float(r['max_abs_change_sc']) for r in _r]),st=_p([float(r['max_abs_change_st']) for r in _r]),rel=_p([max(float(r['max_abs_change_hindu']),float(r['max_abs_change_muslim'])) for r in _r]) if has_rel else None)
    json.dump(dict(code=code,name=cfg['name'],seats_expected=cfg['assembly_seats'],range_religion=cfg['range_religion'],has_rel=has_rel,range_sc_st=cfg['range_sc_st'],
        ranges=dict(rel=cfg.get('range_religion'),relu=cfg.get('range_religion_urban'),sc=cfg.get('range_sc',cfg['range_sc_st']),scu=cfg.get('range_sc_urban',cfg['range_sc_st']),st=cfg.get('range_st',cfg['range_sc_st']),stu=cfg.get('range_st_urban',cfg['range_sc_st']),basis=cfg.get('range_basis','')),stress=stress,viewBox=vb,ref=ref,has_ext=bool(ext),wseats=wseats,seats=seats,note=cfg.get('notes','')),open(f'{RE}/site/data/{code}.json','w'),separators=(',',':'))
    index.append(dict(code=code,name=cfg['name'],seats=len(seats),has_rel=has_rel))
    print(code,cfg['name'],len(seats),'seats',os.path.getsize(f'{RE}/site/data/{code}.json')//1024,'KB')
json.dump(index,open(f'{RE}/site/data/index.json','w'))
