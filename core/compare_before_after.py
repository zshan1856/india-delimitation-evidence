"""Before and after the 2008 delimitation, on the same 2011 Census people.
Reads states/<code>/before_2008/ (core/run_before_2008.py) and the current estimates. Writes
  states/<code>/before_after_2008.csv   per current seat: people now, people in its main old seat, share of its AREA that lies in the main old seat, old seats with 10%+ of its area
  docs/BEFORE_AFTER_2008_summary.csv    per state: seat-size spread and group concentration before and after
Group concentration: dissimilarity index (0 = every seat has the state's mix, 1 = complete separation) and the number of seats where the group is over 50%.
All numbers use the 2011 Census on both maps (the Commission used the 2001 Census), so a change in size spread is not the Commission's own test.
Usage (repo root): python3 core/compare_before_after.py"""
import csv,json,glob,os,collections,statistics,shapefile
from shapely.geometry import shape
from shapely.ops import unary_union,transform
from shapely.validation import make_valid
from shapely.strtree import STRtree
from pyproj import Transformer
T=Transformer.from_crs(4326,'+proj=aea +lat_1=12 +lat_2=28 +lat_0=20 +lon_0=78 +datum=WGS84 +units=m',always_xy=True).transform
cfg={}
for f in glob.glob('states/*/config.json'):
    c=json.load(open(f)); cfg[c['state_code']]=c
DM={'10':'BIHAR','24':'GUJARAT','27':'MAHARASHTRA','29':'KARNATAKA','32':'KERALA'}
rd=shapefile.Reader(os.environ.get('DM_AC','inputs/datameet/India_AC')); F=[f[0] for f in rd.fields[1:]]
NEW=collections.defaultdict(lambda:collections.defaultdict(list))
for sr in rd.iterShapeRecords():
    a=dict(zip(F,sr.record))
    if a['AC_NO']>0: NEW[a['ST_NAME']][int(a['AC_NO'])].append(shape(sr.shape.__geo_interface__))
def new_outlines(code):
    name=cfg[code].get('datameet_name') or DM.get(code) or ('ANDHRA PRADESH' if code in('28','36') else None)
    by={k:list(v) for k,v in NEW[name].items()}
    for pf in sorted(glob.glob('data/outlines/patches/*.geojson')):
        for ft in json.load(open(pf))['features']:
            if ft['properties']['ST_NAME']==name: by[ft['properties']['AC_NO']]=[shape(ft['geometry'])]
    return {k:transform(T,make_valid(unary_union(v))) for k,v in by.items()}
def old_outlines(code):
    return {f['properties']['AC_NO']:transform(T,make_valid(shape(f['geometry']))) for f in json.load(open(f'work/old/{code}.geojson'))['features']}
def load(path):
    out={}
    for r in csv.DictReader(open(path)):
        if r['covers_seats']: continue
        out[int(r['seat'])]=r
    return out
def metrics(rows):
    empty=sum(1 for r in rows if float(r['people_est'])<=0); rows=[r for r in rows if float(r['people_est'])>0]
    P=[float(r['people_est']) for r in rows]; tot=sum(P); mean=tot/len(P)
    m=dict(seats=len(P),people=round(tot),cv=round(statistics.pstdev(P)/mean,3),over30=sum(1 for p in P if abs(p/mean-1)>.30),maxmin=round(max(P)/min(x for x in P if x>0),2),empty_seats=empty)
    for g in('muslim','hindu','christian','sc','st'):
        k=g+'_pct'
        if k not in rows[0] or rows[0][k]=='': continue
        gs=[p*float(r[k])/100 for p,r in zip(P,rows)]; G=sum(gs)
        if G<=0 or G>=tot: continue
        m[g+'_over50']=sum(1 for p,x in zip(P,gs) if x/p>.5); m[g+'_dissim']=round(.5*sum(abs(x/G-(p-x)/(tot-G)) for p,x in zip(P,gs)),3)
    return m
summ=[]; groups=[(('28','36'),'Andhra Pradesh and Telangana'),]+[((c,),cfg[c]['name']) for c in sorted(cfg) if c not in('28','36')]
for codes,name in groups:
    if codes==('24',): continue   # Gujarat: 20 city seats (Ahmedabad, Surat) have no shapes in the current set, so the two sides do not cover the same people; not comparable yet
    if not all(os.path.exists(f'states/{c}/before_2008/seat_estimates_census2011_on_pre2008_map.csv') for c in codes): continue
    old={};new={}
    for c in codes:
        old.update({(c,k):v for k,v in load(f'states/{c}/before_2008/seat_estimates_census2011_on_pre2008_map.csv').items()})
        new.update({(c,k):v for k,v in load(glob.glob(f'states/{c}/seat_estimates_*.csv')[0]).items()})
    mo=metrics(list(old.values())); mn=metrics(list(new.values()))
    row=dict(state=name,code='+'.join(codes))
    for k in mn: row['before_'+k]=mo.get(k,''); row['after_'+k]=mn[k]
    # lineage by area
    try:
        oo=old_outlines('28' if codes[0]=='28' else codes[0]); nn=new_outlines(codes[0])
        ot=list(oo.values()); ok=list(oo.keys()); tree=STRtree(ot); lin=[]
        for k,g in nn.items():
            if g.is_empty or g.area==0: continue
            parts=[]
            for i in tree.query(g):
                a=g.intersection(ot[i]).area
                if a>0: parts.append((a/g.area,ok[i]))
            parts.sort(reverse=True); lin.append((k,parts))
        top=[p[0][0] for k,p in lin if p]; row['after_median_area_share_in_main_old_seat']=round(statistics.median(top),3); row['after_seats_with_70pct_in_one_old_seat']=sum(1 for t in top if t>=.7)
        for c in codes:
            newc=load(glob.glob(f'states/{c}/seat_estimates_*.csv')[0])
            with open(f'states/{c}/before_after_2008.csv','w',newline='') as f:
                w=csv.writer(f); w.writerow(['seat','name','people_now','main_old_seat','main_old_seat_name','area_share_from_main_old_seat','old_seats_with_10pct_of_area','people_main_old_seat'])
                oldn={k[1]:v for k,v in old.items()}
                for k,p in lin:
                    if k not in newc or not p: continue
                    o=p[0][1]; ov=oldn.get(o)
                    w.writerow([k,newc[k]['name'],newc[k]['people_est'],o,ov['name'] if ov else '',round(p[0][0],3),sum(1 for s,_ in p if s>=.1),ov['people_est'] if ov else ''])
    except Exception as e: print('lineage failed',name,e)
    summ.append(row); print(name,'CV',mo['cv'],'->',mn['cv'],'| seats >30% from mean',mo['over30'],'->',mn['over30'],'| Muslim dissim',mo.get('muslim_dissim'),'->',mn.get('muslim_dissim'),'| median area share kept',row.get('after_median_area_share_in_main_old_seat'),flush=True)
cols=[]
for r in summ:
    for k in r:
        if k not in cols: cols.append(k)
with open('docs/BEFORE_AFTER_2008_summary.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=cols); w.writeheader(); w.writerows(summ)
