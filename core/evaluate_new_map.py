"""Evaluate a proposed (or any alternative) seat map for one state with the same pipeline as the published estimates.
Give it a GeoJSON of the seats; it estimates 2011 Census people, SC, ST, religion and language inside them, computes the reading-aid indicators,
compares with a base map (default: the seats in force, i.e. states/<code>/), traces each new seat back to the base seats by area, and checks the group
concentration against random equal-size compact maps. Nothing in states/, site/ or data/ is touched: everything goes to scenarios/<name>/.

Usage (repo root):
  python3 core/evaluate_new_map.py --state 10 --new proposal.geojson --name bihar_draft [--base other.geojson]
        [--seat-field AC_NO] [--name-field AC_NAME] [--reserved-field RESERVED] [--reps 40] [--no-null]
Inputs: the same as the rest of the pipeline (docs/REPRODUCE.md: inputs/census, inputs/shrug-village-pc11.geojsonl, optional inputs/grid).
The GeoJSON must be in lon/lat (WGS 84). Seats with the same number are joined. Reserved seats: a field holding SC, ST or anything else (general).
Not supported yet: Andhra Pradesh and Telangana (Census code 28 covers both; run the undivided map as state 28 and read the result as one).
Outputs in scenarios/<name>/: new_map.geojson (normalised), new_seat_estimates.csv, seat_indicators.csv, lineage.csv, summary.json, REPORT.md.
All numbers use the 2011 Census on every map, so growth since 2001 is in both sides; a flag is a reason to look, never proof of intent (docs/INDICATORS.md)."""
import os,sys,csv,json,glob,math,argparse,subprocess,collections,statistics
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import shapefile
from shapely.geometry import shape,mapping
from shapely.ops import transform,unary_union
from shapely.strtree import STRtree
from shapely.validation import make_valid
import nullib
from nullib import T
ap=argparse.ArgumentParser()
ap.add_argument('--state',required=True); ap.add_argument('--new',required=True); ap.add_argument('--name',required=True)
ap.add_argument('--base'); ap.add_argument('--seat-field',default='AC_NO'); ap.add_argument('--name-field',default='AC_NAME'); ap.add_argument('--reserved-field')
ap.add_argument('--reps',type=int,default=40); ap.add_argument('--no-null',action='store_true')
a=ap.parse_args(); code=a.state; R=os.getcwd()
cfg={}
for f in glob.glob('states/*/config.json'):
    c=json.load(open(f)); cfg[c['state_code']]=c
if code not in cfg: sys.exit('unknown state code '+code)
if code in ('28','36'): sys.exit('Andhra Pradesh and Telangana: run the undivided map as state 28 is not supported yet')
OUT=f'scenarios/{a.name}'; os.makedirs(OUT,exist_ok=True)
def normalise(path,label):
    d=json.load(open(path)); fs=[]; auto=0
    for f in d['features']:
        p=f.get('properties') or {}; auto+=1
        k=p.get(a.seat_field if label=='new' else 'AC_NO',p.get('AC_NO',auto)); k=int(k)
        nm=str(p.get(a.name_field if label=='new' else 'AC_NAME',p.get('AC_NAME',f'Seat {k}')))
        rv=p.get(a.reserved_field,'') if (a.reserved_field and label=='new') else p.get('RESERVED','')
        fs.append({'type':'Feature','properties':{'AC_NO':k,'AC_NAME':nm,'RESERVED':str(rv or '')},'geometry':f['geometry']})
    return {'type':'FeatureCollection','features':fs}
newmap=normalise(a.new,'new'); json.dump(newmap,open(f'{OUT}/new_map.geojson','w'))
if a.base:
    basemap=normalise(a.base,'base'); json.dump(basemap,open(f'{OUT}/base_map.geojson','w'))
env=dict(os.environ,REPO=R)
if 'TOWN_GRID_DIR' not in env and os.path.isdir('inputs/grid'): env['TOWN_GRID_DIR']=os.path.abspath('inputs/grid')
def estimate(geojson,tag):
    e=dict(env); e['DM_AC']=os.path.abspath(geojson)
    if code in ('14','15'): e.pop('TOWN_GRID_DIR',None)
    if cfg[code].get('pool_all_towns'): e['TOWN_POOL']='all'; e['TOWN_GRID_N']='200'
    tmp=f'{OUT}/{tag}_estimates.csv'; e['DIST_OUT']=f'{OUT}/{tag}_districts.csv'
    r=subprocess.run(['python3','-I','core/estimate_seats.py',code,'SCENARIO_'+a.name,tmp],env=e,capture_output=True,text=True)
    if r.returncode or not os.path.exists(tmp): sys.exit('estimator failed: '+r.stderr[-500:])
    print(tag,r.stdout.strip().splitlines()[-1][:150],flush=True); return tmp,e['DIST_OUT']
new_est_path,new_dist_path=estimate(f'{OUT}/new_map.geojson','new')
def read_est(p): return {int(r['seat']):r for r in csv.DictReader(open(p)) if not r['covers_seats']}
NEW=read_est(new_est_path)
if a.base:
    base_est_path,base_dist_path=estimate(f'{OUT}/base_map.geojson','base'); BASE=read_est(base_est_path); base_label='the base map you supplied'
    BO={f['properties']['AC_NO']:[] for f in basemap['features']}
    for f in basemap['features']: BO[f['properties']['AC_NO']].append(make_valid(shape(f['geometry'])))
    BO={k:transform(T,make_valid(unary_union(v))) for k,v in BO.items()}
else:
    BASE=read_est(glob.glob(f'states/{code}/seat_estimates_*.csv')[0]); base_label='the seats in force (states/%s)'%code
    DMN=cfg[code].get('datameet_name') or {'10':'BIHAR','24':'GUJARAT','27':'MAHARASHTRA','29':'KARNATAKA','32':'KERALA'}.get(code)
    by=collections.defaultdict(list)
    if cfg[code].get('outline_file'):
        for f in json.load(open(cfg[code]['outline_file']))['features']: by[f['properties']['AC_NO']].append(make_valid(shape(f['geometry'])))
    else:
        rd=shapefile.Reader(os.environ.get('DM_AC','inputs/datameet/India_AC')); F=[x[0] for x in rd.fields[1:]]
        for sr in rd.iterShapeRecords():
            at=dict(zip(F,sr.record))
            if at['ST_NAME']==DMN and at['AC_NO']>0: by[int(at['AC_NO'])].append(make_valid(shape(sr.shape.__geo_interface__)))
        for pf in sorted(glob.glob('data/outlines/patches/*.geojson')):
            for ft in json.load(open(pf))['features']:
                if ft['properties']['ST_NAME']==DMN: by[ft['properties']['AC_NO']]=[make_valid(shape(ft['geometry']))]
    BO={k:transform(T,make_valid(unary_union(v))) for k,v in by.items()}
NO={}
_t=collections.defaultdict(list)
for f in newmap['features']: _t[f['properties']['AC_NO']].append(make_valid(shape(f['geometry'])))
NO={k:transform(T,make_valid(unary_union(v))) for k,v in _t.items()}
RES={f['properties']['AC_NO']:f['properties']['RESERVED'].upper() for f in newmap['features']}
GR=['muslim','hindu','christian','sc','st']
def metrics(est):
    rows=[r for r in est.values() if float(r['people_est'])>0]; P=[float(r['people_est']) for r in rows]; tot=sum(P); mean=tot/len(P)
    m=dict(seats=len(P),people=round(tot),mean=round(mean),cv=round(statistics.pstdev(P)/mean,3),over30=sum(1 for p in P if abs(p/mean-1)>.30),max_over_min=round(max(P)/min(P),2),empty_seats=len(est)-len(rows))
    for g in GR:
        k=g+'_pct'
        if rows[0].get(k,'')=='': continue
        gs=[p*float(r[k])/100 for p,r in zip(P,rows)]; G=sum(gs)
        if G<=0 or G>=tot: continue
        m[g+'_dissim']=round(.5*sum(abs(x/G-(p-x)/(tot-G)) for p,x in zip(P,gs)),3); m[g+'_over50']=sum(1 for p,x in zip(P,gs) if x/p>.5); m[g+'_share']=round(100*G/tot,1)
    return m
mb=metrics(BASE); mn=metrics(NEW)
# districts
dist=collections.defaultdict(lambda:collections.defaultdict(float))
for r in csv.DictReader(open(new_dist_path)): dist[int(r['seat'])][r['district']]+=float(r['people'])
# seat indicators
keys=sorted(NEW); people={k:float(NEW[k]['people_est']) for k in keys}; mean=mb and mn['mean']
hull={}
for k in keys:
    g=NO.get(k)
    if g is None or g.is_empty or g.area<=0: continue
    h=g.convex_hull; hull[k]=(g.area/1e6,g.area/h.area if h.area>0 else None,4*math.pi*g.area/(g.length**2) if g.length>0 else None)
hf=sorted(v[1] for v in hull.values() if v[1] is not None)
ks=[k for k in keys if k in hull]; geoms=[NO[k] for k in ks]; nb=collections.defaultdict(set)
if geoms:
    tr=STRtree(geoms)
    for i,k in enumerate(ks):
        for j in tr.query(geoms[i].buffer(150)):
            if ks[j]!=k and geoms[i].distance(geoms[j])<=150: nb[k].add(ks[j])
shares={g:{k:(float(NEW[k][g+'_pct']) if NEW[k].get(g+'_pct','')!='' else None) for k in keys} for g in ('sc','st')}
rank={}
for g in ('sc','st'):
    for i,(v,k) in enumerate(sorted(((v,k) for k,v in shares[g].items() if v is not None),reverse=True)): rank[(g,k)]=i+1
nres={g:sum(1 for k in keys if RES.get(k)==g.upper()) for g in ('sc','st')}
# lineage by area
bt=list(BO.values()); bk=list(BO.keys()); btree=STRtree(bt); lin={}; rev=collections.defaultdict(list)
for k,g in NO.items():
    if g.is_empty or g.area<=0: continue
    parts=[]
    for i in btree.query(g):
        x=g.intersection(bt[i]).area
        if x>0: parts.append((x/g.area,bk[i],x/bt[i].area if bt[i].area>0 else 0))
    parts.sort(reverse=True); lin[k]=parts
    for sh,b,bs in parts:
        if bs>=0.1: rev[b].append(k)
rows=[]
for k in keys:
    sg=[]; dv=(people[k]/mean-1)*100 if mean else None; s=hull.get(k); d=dist.get(k,{}); tot=sum(d.values()) or 1
    nbs=[x for x in nb.get(k,[])]; nbm=statistics.mean(people[x] for x in nbs) if len(nbs)>=2 else None; nbr=people[k]/nbm if nbm else None
    if dv is not None and abs(dv)>=30: sg.append('SIZE')
    if s and s[1] is not None and len(hf)>=10 and s[1]<0.55 and sum(v<=s[1] for v in hf)/len(hf)<=0.10: sg.append('SHAPE')
    if nbr is not None and (nbr<0.5 or nbr>2): sg.append('NEIGHBOUR')
    for g in ('sc','st'):
        if RES.get(k)==g.upper() and nres[g]<=0.5*len(keys) and shares[g][k] is not None and shares[g][k]<statistics.median(v for v in shares[g].values() if v is not None): sg.append('RESERVED_LOW'); break
    if sum(1 for v in d.values() if v/tot>=.10)>=3: sg.append('SPANS_DISTRICTS')
    p=lin.get(k,[]); main=p[0] if p else None
    if main and main[0]<0.5: sg.append('NEW_AREA')   # under half of the seat's area comes from any one base seat
    rows.append([k,NEW[k]['name'],RES.get(k,''),round(people[k]),'' if dv is None else round(dv,1),'' if not s else round(s[0],1),'' if not s or s[1] is None else round(s[1],3),'' if not s or s[2] is None else round(s[2],3),
      NEW[k]['sc_pct'],NEW[k]['st_pct'],NEW[k]['muslim_pct'],NEW[k]['hindu_pct'],NEW[k]['christian_pct'],
      '' if not main else (BASE[main[1]]['name'] if main[1] in BASE else main[1]),'' if not main else round(main[0],3),sum(1 for x in p if x[0]>=.1),';'.join(sg)])
hdr=['seat','name','reserved','people','size_dev_pct_from_mean','area_km2','hull_fill','polsby_popper','sc_pct','st_pct','muslim_pct','hindu_pct','christian_pct','main_base_seat','area_share_from_main_base_seat','base_seats_with_10pct_of_area','signals']
w=csv.writer(open(f'{OUT}/seat_indicators.csv','w',newline='')); w.writerow(hdr); w.writerows(rows)
with open(f'{OUT}/lineage.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['seat','name','base_seat','base_seat_name','share_of_seat_area','share_of_base_seat_area'])
    for k in keys:
        for sh,b,bs in lin.get(k,[]):
            if sh>=0.02: w.writerow([k,NEW[k]['name'],b,BASE[b]['name'] if b in BASE else '',round(sh,3),round(bs,3)])
flag=collections.Counter(x for r in rows for x in r[-1].split(';') if x)
unchanged=sum(1 for k,p in lin.items() if p and p[0][0]>=.9 and p[0][2]>=.9)
split_base=sum(1 for b,v in rev.items() if len(v)>=3)
top=[p[0][0] for p in lin.values() if p]
S=dict(state=cfg[code]['name'],code=code,scenario=a.name,base=base_label,base_metrics=mb,new_metrics=mn,signals=dict(flag),lineage=dict(median_area_share_from_one_base_seat=round(statistics.median(top),3) if top else None,
  seats_nearly_unchanged=unchanged,base_seats_spread_over_3plus_new_seats=split_base,new_seats=len(keys),base_seats=len(BASE)))
if nres['sc'] or nres['st']:
    S['reserved']={g:dict(seats=nres[g],in_top_n_by_share=sum(1 for k in keys if RES.get(k)==g.upper() and rank.get((g,k),10**9)<=nres[g]),median_rank=statistics.median(rank[(g,k)] for k in keys if RES.get(k)==g.upper() and (g,k) in rank)) for g in ('sc','st') if nres[g]}
if not a.no_null:
    xy,wt,dd,gr=nullib.load_villages(code,len(NEW))
    lo,ko=nullib.label_by(BO,xy); ln,kn=nullib.label_by(NO,xy); both=(lo>=0)&(ln>=0)
    xy,wt,dd,gr,lo,ln=xy[both],wt[both],dd[both],gr[both],lo[both],ln[both]
    ko,kn,mo,mnn,A,B=nullib.run_null(xy,wt,dd,gr,lo,ln,a.reps)
    nl={'units_used':int(both.sum()),'cv':dict(base=round(float(mo['cv']),3),new=round(float(mnn['cv']),3),random_B=round(float(np.mean([b['cv'] for b in B])),3))}
    for g in nullib.GN:
        v=np.array([x[g] for x in B]); nl[g]=dict(base=round(float(mo[g]),3),new=round(float(mnn[g]),3),random_mean=round(float(np.nanmean(v)),3),random_p5=round(float(np.nanpercentile(v,5)),3),random_p95=round(float(np.nanpercentile(v,95)),3))
    S['random_equal_size']=nl
json.dump(S,open(f'{OUT}/summary.json','w'),indent=1)
shutil_copy=__import__('shutil').copy; shutil_copy(new_est_path,f'{OUT}/new_seat_estimates.csv')
# plain report
L=['# Evaluation of a proposed seat map: %s'%S['state'],'','Scenario `%s`, compared with %s. Everything uses the 2011 Census on both maps (people, SC and ST counted where whole units fall inside a seat, religion and language estimated), so growth since the counts the Commission uses is in both. A flag is a reason to look, not proof of intent. Method and limits: docs/INDICATORS.md, docs/RANGES.md, docs/NULL_MODEL_2008.md.'%(a.name,base_label),'',
 '## Seat sizes','','| | Base | Proposed |','|---|---|---|','| Seats | %d | %d |'%(mb['seats'],mn['seats']),'| Average people per seat | {:,} | {:,} |'.format(mb['mean'],mn['mean']),'| Spread of seat sizes (std. dev. / mean) | %s | %s |'%(mb['cv'],mn['cv']),'| Seats more than 30%% from the average | %d | %d |'%(mb['over30'],mn['over30']),'| Largest over smallest seat | %s | %s |'%(mb['max_over_min'],mn['max_over_min']),'']
L+=['## Groups (dissimilarity: 0 = every seat has the state mix, 1 = complete separation)','','| Group | Share | Base dissimilarity | Proposed | Seats over 50% base | proposed |','|---|---|---|---|---|---|']
for g,lab in [('muslim','Muslim'),('hindu','Hindu'),('christian','Christian'),('sc','Scheduled Caste'),('st','Scheduled Tribe')]:
    if g+'_dissim' in mn and g+'_dissim' in mb: L.append('| %s | %s%% | %s | %s | %s | %s |'%(lab,mn[g+'_share'],mb[g+'_dissim'],mn[g+'_dissim'],mb[g+'_over50'],mn[g+'_over50']))
if 'random_equal_size' in S:
    n=S['random_equal_size']; L+=['','## Against random equal-size seats','','Same villages and towns on each map; random maps are %d compact equal-population maps with the proposed seat count, kept inside districts.'%a.reps,'','| Group | Base | Proposed | Random mean (5th to 95th percentile) |','|---|---|---|---|']
    for g,lab in [('muslim','Muslim'),('hindu','Hindu'),('christian','Christian'),('sc','Scheduled Caste'),('st','Scheduled Tribe')]:
        if g in n: L.append('| %s | %s | %s | %s (%s to %s) |'%(lab,n[g]['base'],n[g]['new'],n[g]['random_mean'],n[g]['random_p5'],n[g]['random_p95']))
    L.append('| Seat size spread | %s | %s | %s |'%(n['cv']['base'],n['cv']['new'],n['cv']['random_B']))
    L+=['','Random seats are more equal in size than real maps and ignore unit lists, roads and rivers, so a gap of a few thousandths means little. This table places towns as points and leaves out people whose village or town has no shape inside the map, so its size spread can differ from the first table.']
L+=['','## Where the new seats come from','','- Typical new seat took %s of its area from one base seat.'%S['lineage']['median_area_share_from_one_base_seat'],'- Seats nearly unchanged (90%% or more of the area both ways): %d of %d.'%(unchanged,len(keys)),'- Base seats whose area is spread over three or more new seats: %d.'%split_base,'']
L+=['## Signals','','SIZE (30% or more from the average), SHAPE (very indented), NEIGHBOUR (under half or over twice its neighbours), RESERVED_LOW (reserved seat with a below-median SC or ST share), SPANS_DISTRICTS, NEW_AREA (under half of its area from any one base seat). Counts: '+(', '.join('%s %d'%x for x in sorted(flag.items())) or 'none')+'. Per seat: seat_indicators.csv.','']
if S.get('reserved'): L+=['## Reserved seats','']+['- %s: %d reserved; %d of them in the top %d seats by %s share; median rank %s.'%(g.upper(),v['seats'],v['in_top_n_by_share'],v['seats'],g.upper(),v['median_rank']) for g,v in S['reserved'].items()]+['']
L+=['## Limits','','City seats are approximate (towns spread by the 1 km grid, not wards). Religion and language are estimates with the state working ranges in states/%s/config.json. The base map and the proposal are compared by area, not by people. Not included: votes, caste, the Commission\'s reasons.'%code]
open(f'{OUT}/REPORT.md','w').write('\n'.join(L)+'\n')
print('done: %s/REPORT.md'%OUT)
