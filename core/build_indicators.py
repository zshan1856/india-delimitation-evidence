"""Indicators that can signal a gerrymandered or badly drawn map, for every state (2011 Census people on the seat outlines in force).
Like the Assam pilot, these are reading aids, not findings: a signal is a reason to look, never proof of intent, and a pattern can have an ordinary cause
(rivers, hills, district borders, reservation, growth since the 2001 counts the 2008 order used).

Per seat (states/<code>/indicators_seats.csv):
  size       people, deviation from the state mean (reliable seats only), whether the size is reliable
  shape      area, convex-hull fill (area / convex hull area; 1 = no indentation), Polsby-Popper, hull-fill percentile in the state
  neighbours seat's people against the mean of the seats it touches (a very small seat among big ones, or the reverse)
  districts  main Census district, share of the seat's people in it, number of districts holding at least 10%
  reservation SC and ST share, its rank among the state's seats, and whether a reserved seat sits low in that ranking
  signals    SIZE (30% or more from the state mean), SHAPE (hull fill under 0.55 and in the lowest tenth of the state), NEIGHBOUR (under half or over twice the mean of
             the seats it touches), RESERVED_LOW (reserved seat whose SC or ST share is below the state median; not used where over half the seats are reserved),
             SPANS_DISTRICTS (10% or more of the seat's people in three or more districts). A list, empty for most seats.
Per state and district (states/<code>/indicators_groups.csv): for each group (Muslim, Hindu, Christian, SC, ST) its share, a dissimilarity index
  (0 = spread like everyone else, 1 = never sharing a seat), the number of seats where the group is above 50% and the number there would be if it were
  spread evenly (more than that suggests packing, fewer suggests the group is split across seats).
Per state (states/<code>/indicators_state.csv): spread of seat sizes, reserved-seat check, districts' seats against their share of people.
Lok Sabha: data/pc_2008/indicators_pc.csv (size against the state's mean Lok Sabha seat).
Usage: build_indicators.py [CODE ...]   (run from the repo root; env DM_AC = DataMeet India_AC path as for estimate_seats.py)"""
import os,sys,csv,json,glob,collections,statistics,math
import numpy as np
import shapefile
from shapely.geometry import shape
from shapely import make_valid
from shapely.ops import unary_union,transform
from shapely.strtree import STRtree
from pyproj import Transformer
AC=os.environ.get('DM_AC','/home/claude/dm/m/assembly-constituencies/India_AC')
PR=Transformer.from_crs(4326,'+proj=aea +lat_1=12 +lat_2=28 +lat_0=20 +lon_0=78 +datum=WGS84 +units=m',always_xy=True).transform
NAMES={'10':'BIHAR','24':'GUJARAT','27':'MAHARASHTRA','29':'KARNATAKA','32':'KERALA','28':'ANDHRA PRADESH'}
cfg={}
for f in sorted(glob.glob('states/*/config.json')):
    c=json.load(open(f)); cfg[c['state_code']]=c
    if c.get('datameet_name'): NAMES[c['state_code']]=c['datameet_name']
rd=shapefile.Reader(AC); F=[f[0] for f in rd.fields[1:]]; base=[(dict(zip(F,sr.record)),sr.shape.__geo_interface__) for sr in rd.iterShapeRecords()]
patches=[ft for pf in sorted(glob.glob('data/outlines/patches/*.geojson')) for ft in json.load(open(pf))['features']]
def outlines(code):
    nm=NAMES.get(code); by=collections.defaultdict(list)
    if cfg[code].get('outline_file'):
        for f in json.load(open(cfg[code]['outline_file']))['features']: by[f['properties']['AC_NO']].append(make_valid(shape(f['geometry'])))
    else:
        for a,g in base:
            if a['ST_NAME']==nm and a['AC_NO']>0: by[a['AC_NO']].append(make_valid(shape(g)))
        for ft in patches:
            p=ft['properties']
            if p['ST_NAME']==nm: by[p['AC_NO']]=[make_valid(shape(ft['geometry']))]
    return {k:make_valid(transform(PR,unary_union(v))) for k,v in by.items()}
DN={}
for r in csv.DictReader(open('data/census2011/c01_religion_2011_subdistrict.csv')):
    if r['subdistrict']=='00000' and r['district']!='000' and r['tru']=='Total': DN[(r['state'],r['district'])]=r['name'].replace('District - ','')
GROUPS=[('muslim','Muslim','estimate'),('hindu','Hindu','estimate'),('christian','Christian','estimate'),('sc','Scheduled Caste','counted'),('st','Scheduled Tribe','counted')]
def num(x):
    try: return float(x)
    except (TypeError,ValueError): return None
def gini(v):
    v=sorted(v); n=len(v); s=sum(v)
    return (2*sum((i+1)*x for i,x in enumerate(v))/(n*s)-(n+1)/n) if n and s else 0
def dissim(g,t):   # g: group people per unit, t: total people per unit
    G=sum(g); T=sum(t)
    if G<=0 or G>=T: return None
    return 0.5*sum(abs(a/G-(b-a)/(T-G)) for a,b in zip(g,t))
def pct_rank(vals,x):   # share of values at or below x
    return sum(v<=x for v in vals)/len(vals)
summary=[]
for code in sorted(c for c in cfg if not sys.argv[1:] or c in sys.argv[1:]):
    sd=f'states/{code}'
    est={int(r['seat']):r for r in csv.DictReader(open(glob.glob(sd+'/seat_estimates_*.csv')[0]))}
    res={}
    if os.path.exists(sd+'/order_seats_2008.csv'): res={int(r['seat']):r['reserved'] for r in csv.DictReader(open(sd+'/order_seats_2008.csv'))}
    for k,r in est.items():
        if k not in res: res[k]='SC' if '(SC' in r['name'].upper() else 'ST' if '(ST' in r['name'].upper() else 'GEN'
    grid={}
    if os.path.exists(sd+'/grid_crosscheck.csv'):
        for r in csv.DictReader(open(sd+'/grid_crosscheck.csv')): grid[int(r['seat'])]=(num(r['ratio']),num(r['grid_people']))
    dist=collections.defaultdict(lambda:collections.defaultdict(float))
    if os.path.exists(sd+'/seat_districts_census2011.csv'):
        for r in csv.DictReader(open(sd+'/seat_districts_census2011.csv')):
            if int(r['seat']) in est: dist[int(r['seat'])][r['district']]+=float(r['people'])
    O=outlines(code) if (cfg[code].get('outline_file') or NAMES.get(code)) else {}
    pairs=set(s for p in cfg[code].get('apportion_pairs',[]) for s in p['seats'])
    # size reliability: seats made of several seats, split by electors, or far from the 1 km grid are left out of the size statistics
    def reliable(k):
        r=est[k]
        if r['covers_seats'] or k in pairs: return False
        if code in ('14','15') and (num(r['urban_pct']) or 0)>=50: return False   # Imphal and Aizawl: town spread by area over tiny seats (states/14/README.md)
        g=grid.get(k)
        return not (g and g[0] is not None and g[1]>=50000 and (g[0]>2 or g[0]<0.5))
    keys=sorted(est); people={k:float(est[k]['people_est']) for k in keys}
    rel=[k for k in keys if reliable(k)]
    mean=statistics.mean(people[k] for k in rel) if rel else 0
    # shapes
    shp={}
    for k in keys:
        g=O.get(k)
        if g is None or g.is_empty or g.area<=0: continue
        hull=g.convex_hull; shp[k]=dict(area=g.area/1e6,hull=g.area/hull.area if hull.area>0 else None,pp=4*math.pi*g.area/(g.length**2) if g.length>0 else None)
    hf=[v['hull'] for v in shp.values() if v['hull'] is not None]
    # neighbours (outlines within 150 m of each other)
    nb=collections.defaultdict(set)
    ks=[k for k in keys if k in shp]; geoms=[O[k] for k in ks]
    if geoms:
        tr=STRtree(geoms)
        for i,k in enumerate(ks):
            for j in tr.query(geoms[i].buffer(150)):
                if ks[j]!=k and geoms[i].distance(geoms[j])<=150: nb[k].add(ks[j])
    # reservation ranks
    share={g:{k:num(est[k][g+'_pct']) for k in keys} for g,_,_ in GROUPS}
    rank={}
    for g in ('sc','st'):
        vals=[(share[g][k],k) for k in keys if share[g][k] is not None]
        for i,(v,k) in enumerate(sorted(vals,reverse=True)): rank[(g,k)]=i+1
    nres={g:sum(1 for k in keys if res[k]==g.upper()) for g in ('sc','st')}
    rows=[]
    for k in keys:
        r=est[k]; sg=[]
        dv=(people[k]/mean-1)*100 if (mean and reliable(k)) else None
        d=dist.get(k,{}); tot=sum(d.values()) or 1
        main=max(d,key=d.get) if d else ''
        nd=sum(1 for v in d.values() if v/tot>=0.10)
        s=shp.get(k,{}); nbs=[x for x in nb.get(k,[]) if reliable(x)]
        nbm=statistics.mean(people[x] for x in nbs) if len(nbs)>=2 else None
        nbr=people[k]/nbm if (nbm and reliable(k)) else None
        sc_rank=rank.get(('sc',k)); st_rank=rank.get(('st',k)); rl=None
        if res[k]=='SC' and nres['sc']<=0.5*len(keys) and share['sc'][k] is not None: rl=share['sc'][k]<statistics.median(v for v in share['sc'].values() if v is not None)
        if res[k]=='ST' and nres['st']<=0.5*len(keys) and share['st'][k] is not None: rl=share['st'][k]<statistics.median(v for v in share['st'].values() if v is not None)
        if dv is not None and abs(dv)>=30: sg.append('SIZE')
        if s.get('hull') is not None and len(hf)>=10 and s['hull']<0.55 and pct_rank(hf,s['hull'])<=0.10: sg.append('SHAPE')
        if nbr is not None and (nbr<0.5 or nbr>2): sg.append('NEIGHBOUR')
        if rl: sg.append('RESERVED_LOW')
        if nd>=3: sg.append('SPANS_DISTRICTS')
        rows.append([k,r['name'],res[k],round(people[k]),int(reliable(k)),'' if dv is None else round(dv,1),
            '' if not s else round(s['area'],1),'' if s.get('hull') is None else round(s['hull'],3),'' if s.get('pp') is None else round(s['pp'],3),'' if s.get('hull') is None else round(100*pct_rank(hf,s['hull'])),
            len(nb.get(k,[])),'' if nbr is None else round(nbr,2),DN.get((cfg[code]['census_state_id'] if 'census_state_id' in cfg[code] else code,main),main),'' if not d else round(100*d[main]/tot),nd,
            r['sc_pct'],r['st_pct'],sc_rank or '',st_rank or '',';'.join(sg)])
    w=csv.writer(open(sd+'/indicators_seats.csv','w',newline=''))
    w.writerow(['seat','name','reserved','people','size_reliable','size_dev_pct_from_state_mean','area_km2','hull_fill','polsby_popper','hull_fill_percentile','touching_seats','people_vs_neighbour_mean','main_district','main_district_pct','districts_with_10pct','sc_pct','st_pct','sc_rank','st_rank','signals'])
    w.writerows(rows)
    # groups: state level and district level (seats assigned to their main district)
    gw=csv.writer(open(sd+'/indicators_groups.csv','w',newline=''))
    gw.writerow(['scope','district','group','basis','group_share_pct','seats','dissimilarity','seats_over_half','seats_over_half_if_even','highest_seat_share_pct'])
    main_of={k:(max(dist[k],key=dist[k].get) if dist.get(k) else '') for k in keys}
    scopes=[('state','',[k for k in keys if not est[k]['covers_seats']])]
    byd=collections.defaultdict(list)
    for k in keys:
        if main_of[k] and not est[k]['covers_seats']: byd[main_of[k]].append(k)
    scopes+=[('district',d,v) for d,v in sorted(byd.items()) if len(v)>=2]
    nsig={}
    for scope,dd,sk in scopes:
        for g,lab,basis in GROUPS:
            ok=[k for k in sk if share[g][k] is not None]
            if len(ok)<2: continue
            if basis=='estimate' and scope=='district' and any(est[k]['name'] and k in pairs for k in ok): continue
            t=[people[k] for k in ok]; gp=[people[k]*share[g][k]/100 for k in ok]
            sh=100*sum(gp)/sum(t); ds=dissim(gp,t)
            over=sum(1 for k in ok if share[g][k]>50); ev=len(ok) if sh>50 else 0
            gw.writerow([scope,DN.get((cfg[code].get('census_state_id',code),dd),dd) if dd else '',lab,basis,round(sh,1),len(ok),'' if ds is None else round(ds,3),over,ev,round(max(share[g][k] for k in ok),1)])
            nsig[(scope,dd,g)]=(sh,ds,over,ev,len(ok))
    # state summary
    sv=[people[k] for k in rel]; sm=[]
    def add(key,val,note=''): sm.append([key,val,note])
    add('seats',len(keys)); add('seats_with_reliable_size',len(rel),'left out: city seats the outline file does not separate, seats split by electors, seats more than 2 times from the 1 km grid')
    if sv:
        add('mean_people',round(mean)); add('smallest_people',round(min(sv))); add('largest_people',round(max(sv))); add('largest_over_smallest',round(max(sv)/min(sv),2))
        add('coefficient_of_variation_pct',round(100*statistics.pstdev(sv)/mean,1)); add('gini',round(gini(sv),3))
        for t in (10,20,30): add(f'seats_outside_{t}pct_of_mean',sum(1 for x in sv if abs(x/mean-1)*100>t),'2011 people on a map drawn from 2001 counts: growth since then explains part of any spread')
    for g in ('sc','st'):
        if nres[g]:
            rk=[rank[(g,k)] for k in keys if res[k]==g.upper() and (g,k) in rank]
            top=sum(1 for x in rk if x<=nres[g]); low=sum(1 for k in keys if res[k]==g.upper() and any(a=='RESERVED_LOW' for a in []))
            add(f'reserved_{g}_seats',nres[g]); add(f'reserved_{g}_in_top_{nres[g]}_by_share',top,'rank of the seat\'s share among all seats of the state; the rule asks for the larger shares, not strictly the top')
            add(f'reserved_{g}_median_rank',statistics.median(rk) if rk else '', f'out of {len(keys)} seats; 1 = highest share')
    # districts' seats against their people
    tp=sum(sum(d.values()) for k,d in dist.items())
    if tp and len(keys)>1:
        per=tp/len(keys); dp=collections.defaultdict(float)
        for k,d in dist.items():
            for dd,v in d.items(): dp[dd]+=v
        cnt=collections.Counter(main_of[k] for k in keys if main_of[k])
        dw=csv.writer(open(sd+'/indicators_districts.csv','w',newline=''))
        dw.writerow(['district','people','seats_by_main_district','seats_by_population','difference'])
        for dd in sorted(dp,key=lambda x:-dp[x]):
            dw.writerow([DN.get((cfg[code].get('census_state_id',code),dd),dd),round(dp[dd]),cnt.get(dd,0),round(dp[dd]/per,2),round(cnt.get(dd,0)-dp[dd]/per,2)])
    w=csv.writer(open(sd+'/indicators_state.csv','w',newline='')); w.writerow(['key','value','note']); w.writerows(sm)
    flagged=collections.Counter(s for r in rows for s in r[-1].split(';') if s)
    summary.append([code,cfg[code]['name'],len(keys),len(rel),*(flagged.get(x,0) for x in ('SIZE','SHAPE','NEIGHBOUR','RESERVED_LOW','SPANS_DISTRICTS'))])
    print(code,cfg[code]['name'],len(keys),'seats; signals',dict(flagged),flush=True)
if not sys.argv[1:]:
    w=csv.writer(open('docs/INDICATORS_summary.csv','w',newline='')); w.writerow(['code','state','seats','reliable_size','SIZE','SHAPE','NEIGHBOUR','RESERVED_LOW','SPANS_DISTRICTS']); w.writerows(summary)
    # Lok Sabha seats: size against the state's mean
    R=list(csv.DictReader(open('data/pc_2008/pc_estimates_2008.csv'))); by=collections.defaultdict(list)
    for r in R: by[r['state']].append(r)
    with open('data/pc_2008/indicators_pc.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow(['state','pc','name','reserved','people','size_dev_pct_from_state_mean','flags'])
        for s,v in by.items():
            m=statistics.mean(float(r['people_est']) for r in v)
            for r in v: w.writerow([s,r['pc'],r['name'],r['reserved'],r['people_est'],round((float(r['people_est'])/m-1)*100,1),r['flags']])
