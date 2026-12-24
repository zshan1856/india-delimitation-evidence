"""Seat-level estimate of Census 2011 population mix over the current DataMeet seat outlines (village join).
Usage: estimate_seats.py STATE_CODE DATAMEET_STATE_NAME OUT_CSV  (env: CENSUS_DIR, SHRUG, DM_AC)
Method: each SHRUG village polygon carries its Census village population, SC and ST counts and takes its
sub-district's RURAL religion mix (C-01). Each town polygon takes its district's URBAN mix (town-level C-01 not
available, flagged). People are split across seats by polygon area overlap. Estimates are ranges, not counts."""
import sys,os,csv,json,collections
import shapefile
from shapely.geometry import shape
from shapely.strtree import STRtree
from shapely.affinity import translate
from shapely import make_valid
import warnings; warnings.filterwarnings('ignore')
import numpy as np, shapely
_GRIDCODE={'01':'jk','02':'hp','03':'pb','05':'uk','06':'hr','07':'dl','08':'rj','09':'up','10':'br','11':'sk','12':'ar','13':'nl','14':'mn','15':'mz','16':'tr','17':'ml','18':'as','19':'wb','20':'jh','21':'od','22':'cg','23':'mp','24':'gj','27':'mh','28':'ap','29':'ka','30':'ga','32':'kl','33':'tn','34':'py','36':'ap'}
TOWN_GRID=os.environ.get('TOWN_GRID','')
if not TOWN_GRID and os.environ.get('TOWN_GRID_DIR') and sys.argv[1] in _GRIDCODE:   # TOWN_GRID_DIR: folder holding the CIESIN state GeoTIFFs (india-spatial-india-census-2011_population-xx.tif)
    TOWN_GRID=os.path.join(os.environ['TOWN_GRID_DIR'],'india-spatial-india-census-2011_population-%s.tif'%_GRIDCODE[sys.argv[1]])   # optional: path to the CIESIN/SEDAC 1 km 2011 population GeoTIFF of the state; towns that touch several seats are split by the grid's people instead of by area (docs/TOWN_GRID_TEST.md)
TOWN_BUF=float(os.environ.get('TOWN_GRID_BUFFER_M','8000') or 0)   # metres a town shape may grow to find the people the grid places around it; 0 = no growth
TOWN_K=float(os.environ.get('TOWN_SPREAD','0') or 0)   # 0 = even spread (default, the published method)
from shapely.ops import transform,unary_union
from pyproj import Transformer
st,dm,out=sys.argv[1:4]
CD=os.environ.get('CENSUS_DIR','/home/claude/census'); RE=os.environ.get('REPO','/home/claude/india-delimitation-evidence')
SH=os.environ.get('SHRUG','/home/claude/dl.bd4rDm/data/shrug-village-pc11.geojsonl')
AC=os.environ.get('DM_AC','/home/claude/dm/m/assembly-constituencies/India_AC')
G=['hindu','muslim','christian','other']
def grp(r): # total,hindu,muslim,christian,sikh,buddhist,jain,other,ns
    t,h,m,c=r[0],r[1],r[2],r[3]; return [h,m,c,t-h-m-c]
mix={}
with open(RE+'/data/census2011/c01_religion_2011_subdistrict.csv') as f:
    rd=csv.reader(f); next(rd)
    for r in rd:
        if r[0]!=st: continue
        v=[int(x) for x in r[5:14]]
        mix[(r[1],r[2],r[4])]=grp(v)
HAS_REL=bool(mix)
def share(k):
    g=mix.get(k); 
    if not g: return None
    t=sum(g)
    if t<=0: return None   # a row with no people has no mix
    return [x/t for x in g]
vil={};twn={};_tw={}
with open(CD+'/pca_village.csv') as f:
    rd=csv.reader(f); next(rd)
    for r in rd:
        if r[0]==st and r[6]=='VILLAGE': vil[(r[1],r[2],r[3])]=(int(r[10]),int(r[16]),int(r[19]))
with open(CD+'/pca_town.csv') as f:
    rd=csv.reader(f); next(rd)
    for r in rd:
        if r[0]==st and r[6]=='TOWN' and r[8]=='Urban': _tw.setdefault((r[1],r[2],r[3]),[]).append((r[7],int(r[10]),int(r[16]),int(r[19])))
# Rows named "(M Corp. + OG)" or "(M + OG)" already contain the town's plain row plus its outgrowths. Where one exists for a
# town in a sub-district, use it alone; otherwise sum the plain rows. This makes the town rows add up to the state urban total
# in every state (Kerala was 2.14 million over before); see docs/ORDER_CHECKS.md.
for _k,_rs in _tw.items():
    _use=[x for x in _rs if '+ OG' in x[0]] or _rs
    twn[_k]=tuple(sum(x[i] for x in _use) for i in (1,2,3))
import gzip
LG={}  # (level,district,area) -> {code:(name,total,rural,urban)}
with gzip.open(RE+'/data/census2011/c16_mother_tongue_2011.csv.gz','rt') as f:
    rd=csv.reader(f); next(rd)
    for r in rd:
        if r[1]!=st or r[5].endswith('000'): continue
        LG.setdefault((r[0],r[2],r[3]),{})[r[5]]=(r[6],int(r[7]),int(r[8]),int(r[9]))
stt=collections.Counter()
for (lv,d,a),m in LG.items():
    if lv=='subdistrict' and d=='000' and a=='00000':
        for c,(n,tt,ru,ur) in m.items(): stt[c]+=tt
LNAME={}
for m in LG.values():
    for c,(n,*_) in m.items(): LNAME[c]=n
STT=sum(stt.values()) or 1
LANGS=sorted([c for c,v in stt.items() if v/STT>=0.001])
def lshare(key,col):
    m=LG.get(key)
    if not m: return None
    v=[m[c][col] if c in m else 0 for c in LANGS]
    tot=sum(x[col] for x in m.values())
    return [x/tot for x in v] if tot>0 else None
if TOWN_GRID:
    import rasterio; _r=rasterio.open(TOWN_GRID); TG_A=_r.read(1).astype(float); TG_A[TG_A>2e9]=0; TG_A[TG_A<0]=0; TG_T=_r.transform
    TG_INV=Transformer.from_crs('+proj=aea +lat_1=12 +lat_2=28 +lat_0=20 +lon_0=78 +datum=WGS84 +units=m',4326,always_xy=True).transform
T=Transformer.from_crs(4326,'+proj=aea +lat_1=12 +lat_2=28 +lat_0=20 +lon_0=78 +datum=WGS84 +units=m',always_xy=True).transform
def outlines():
    # DataMeet shapefile, or a GeoJSON with AC_NO and AC_NAME for one state (set DM_AC to its path), e.g. data/outlines/jk_assembly_2022.geojson
    if AC.endswith('.geojson'):
        for f in json.load(open(AC))['features']:
            p=f['properties']; yield dict(ST_NAME=dm,AC_NO=p['AC_NO'],AC_NAME=p['AC_NAME']),f['geometry']
    else:
        rd=shapefile.Reader(AC); F=[f[0] for f in rd.fields[1:]]
        for sr in rd.iterShapeRecords(): yield dict(zip(F,sr.record)),sr.shape.__geo_interface__
by=collections.defaultdict(list); nm={}
for a,gj in outlines():
    if a['ST_NAME']==dm and a['AC_NO']>0: by[a['AC_NO']].append(make_valid(shape(gj))); nm[a['AC_NO']]=a['AC_NAME']
import glob   # per-seat outline patches (data/outlines/patches/*.geojson): a listed seat's shape replaces the base layer's, see data/outlines/SOURCE.md
for _pf in sorted(glob.glob(os.path.join(os.environ.get('REPO','.'),'data/outlines/patches/*.geojson'))):
    for _ft in json.load(open(_pf))['features']:
        _p=_ft['properties']
        if _p['ST_NAME']==dm: by[_p['AC_NO']]=[make_valid(shape(_ft['geometry']))]; nm.setdefault(_p['AC_NO'],_p.get('AC_NAME',str(_p['AC_NO'])))
DX,DY=[float(x) for x in os.environ.get('SHIFT_M','0,0').split(',')]  # test only: move outlines
keys=sorted(by); seats=[translate(transform(T,unary_union(by[k])),DX,DY) for k in keys]; tree=STRtree(seats)
LA={k:[0.0]*len(LANGS) for k in sorted(by)}
acc={k:dict(pop=0.0,sc=0.0,st=0.0,rel=[0.0]*4,rural=0.0,urban=0.0,fallback=0.0) for k in keys}
TDT={(a,c):(a,b,c) for (a,b,c) in twn if b=='99999' or b=='00000' or True}
TDT={}
for (a,b,c) in twn:
    if b=='99999': TDT.setdefault((a,c),(a,b,c))
DDA=collections.defaultdict(lambda:collections.defaultdict(float))
SDA=collections.defaultdict(lambda:collections.defaultdict(float))   # (district,sub-district) -> seat -> rural people (written when SD_OUT is set)
used=collections.Counter(); lost=collections.Counter(); snapped=collections.Counter(); nomix=collections.Counter(); seen=set()
# Towns of one district that share a base name ("DMC (U) (Part)"; "Vijayawada (M Corp.)" with "Vijayawada (M Corp. + OG) (Part)") and together hold 100,000 people or more are pooled:
# the Census rows and the 2011 shapes of such towns do not always match one to one (Vijayawada's 1.02 million row sits on a tiny shape inside Gannavaram), so the people are summed,
# the shapes are joined, and the pool is split by the grid like any other town. TOWN_POOL=0 switches this off.
import re
POOL={}; GRP=collections.defaultdict(lambda:dict(gs=[],sh=[0.0]*4,ls=None,w=0.0))
if os.environ.get('TOWN_POOL','1') in ('1','all'):
    _bg=collections.defaultdict(list)
    for _k,_rs in _tw.items():
        _use=[x for x in _rs if '+ OG' in x[0]] or _rs; _bg[(_k[0],re.sub(r'\s*\(.*$','',_use[0][0]).strip().lower())].append(_k)
    for _gk,_ks in _bg.items():
        if len(_ks)>=2 and sum(twn[x][0] for x in _ks)>=100000:
            for x in _ks: POOL[x]=_gk
if os.environ.get('TOWN_POOL')=='all':   # one pool for every town of the state (Delhi: its town shapes overlap and do not match the Census rows, docs/GRID_CROSSCHECK.md)
    POOL={x:('all',) for x in twn}
GIDOF=lambda x: POOL.get(x,x)
TOWN_FILL=float(os.environ.get('TOWN_GRID_FILL','0.95'))   # share of its Census people the grid must hold inside a grown town shape before growth stops
TOWN_CONT=float(os.environ.get('TOWN_CONTAINER','3') or 0)
def _gm(g):   # people the 1 km grid holds inside a shape (nearest cell at 40 x 40 sample points)
    x0,y0,x1,y1=g.bounds; gx,gy=np.meshgrid(x0+(np.arange(40)+.5)*(x1-x0)/40,y0+(np.arange(40)+.5)*(y1-y0)/40); gx=gx.ravel(); gy=gy.ravel()
    m=shapely.contains_xy(g,gx,gy)
    if m.sum()<5: return 0.0
    lon,lat=TG_INV(gx[m],gy[m]); ci=((lon-TG_T.c)/TG_T.a).astype(int); ri=((lat-TG_T.f)/TG_T.e).astype(int)
    ok=(ci>=0)&(ci<TG_A.shape[1])&(ri>=0)&(ri<TG_A.shape[0]); v=np.zeros(m.sum()); v[ok]=TG_A[ri[ok],ci[ok]]
    cell=(abs(TG_T.a)*111320*np.cos(np.radians(lat.mean())))*(abs(TG_T.e)*110570)
    return float(v.mean()*g.area/cell)
TOWNK=[]; TOWNG=[]; TTREE=None   # the state's town shapes, so that a town grown to find its people (TOWN_GRID_BUFFER_M) never takes cells that belong to another town
if TOWN_GRID and TOWN_BUF>0:
    with open(SH) as f:
        for l in f:
            if '"pc11_s_id": "%s"'%st not in l[:80]: continue
            d=json.loads(l); p=d['properties']
            k=(str(p['pc11_d_id']).zfill(3),str(p['pc11_sd_id']).zfill(5),str(p['pc11_tv_id']).zfill(6))
            if k not in vil and k not in twn and (k[0],k[2]) in TDT: k=TDT[(k[0],k[2])]
            if k in twn:
                _g=make_valid(transform(T,shape(d['geometry'])))
                if _g.is_empty: continue
                # A small town whose shape holds many times its people in the grid (Dehu Road cantonment's shape contains Pimpri Chinchwad) is a container, not a town:
                # it must not block other towns from growing into it (TOWN_CONTAINER = grid people / Census people, default 3; 0 = keep every shape).
                if TOWN_CONT>0 and _gm(_g)>TOWN_CONT*max(twn[k][0],1) and _gm(_g)>100000: continue
                TOWNK.append(k); TOWNG.append(_g)
    TTREE=STRtree(TOWNG) if TOWNG else None
def process(kind,k,pop,sc,stt,sh,ls,g,gid):
    if g.is_empty or g.area<=0: lost[kind]+=pop; return
    ar=g.area; tot=0.0; parts=[]
    for j in tree.query(g,predicate='intersects'):
        x=g.intersection(seats[j]).area
        if x>0: parts.append((keys[j],x)); tot+=x
    if kind=='urban' and TOWN_GRID and len(parts)>1:
        # split the town among seats by the 1 km census population grid (nearest cell at 40 x 40 sample points inside the town); even split if the grid has no people there
        # Grow the town shape (up to TOWN_BUF metres, in 1 km steps) until the grid inside it holds at least 90% of the town's Census people:
        # a 2011 town shape that is smaller than the built-up area would otherwise leave out seats at the edge of the city.
        N=int(os.environ.get('TOWN_GRID_N','40')); steps=[0.0]+[1000.0*i for i in range(1,int(TOWN_BUF//1000)+1)]
        for _b in steps:
            gb=g.buffer(_b) if _b>0 else g
            if _b>0 and TTREE is not None:
                _ot=[TOWNG[i] for i in TTREE.query(gb,predicate='intersects') if GIDOF(TOWNK[i])!=gid]
                if _ot: gb=unary_union([g,gb.difference(unary_union(_ot))])
            x0,y0,x1,y1=gb.bounds
            gx,gy=np.meshgrid(x0+(np.arange(N)+.5)*(x1-x0)/N,y0+(np.arange(N)+.5)*(y1-y0)/N); gx=gx.ravel(); gy=gy.ravel()
            ins=shapely.contains_xy(gb,gx,gy)
            if ins.sum()<20: continue
            _gx=gx[ins]; _gy=gy[ins]; lon,lat=TG_INV(_gx,_gy); ci=((lon-TG_T.c)/TG_T.a).astype(int); ri=((lat-TG_T.f)/TG_T.e).astype(int)
            ok=(ci>=0)&(ci<TG_A.shape[1])&(ri>=0)&(ri<TG_A.shape[0]); wt=np.zeros(len(_gx)); wt[ok]=TG_A[ri[ok],ci[ok]]
            _cell=(abs(TG_T.a)*111320*np.cos(np.radians(lat.mean())))*(abs(TG_T.e)*110570)
            if wt.mean()*gb.area/_cell>=TOWN_FILL*pop: break
        if ins.sum()>=20:
            gx=_gx; gy=_gy
            owner=np.full(len(gx),-1)
            for j in tree.query(gb,predicate='intersects'):
                m=shapely.contains_xy(seats[j],gx,gy); owner[m&(owner<0)]=j
            tw=collections.defaultdict(float)
            for o,ww in zip(owner,wt):
                if o>=0: tw[keys[o]]+=ww
            T_=sum(tw.values())
            if T_>0:
                B_=float(os.environ.get('TOWN_GRID_BLEND','1'))   # share of the split taken from the grid; the rest stays the area split
                bl=collections.defaultdict(float)   # not 'mix': that name holds the Census religion table
                for sk,v in tw.items(): bl[sk]+=B_*v/T_
                for sk,v in parts: bl[sk]+=(1-B_)*v/tot
                parts=list(bl.items()); tot=sum(bl.values())
    elif kind=='urban' and TOWN_K and len(parts)>1:
        # optional test: people thin out from the town's centre (Gaussian, scale TOWN_K x the town's equal-area radius)
        # instead of being spread evenly over its polygon. Falls back to the even split if the grid misses a seat.
        x0,y0,x1,y1=g.bounds; N=40
        gx,gy=np.meshgrid(x0+(np.arange(N)+.5)*(x1-x0)/N,y0+(np.arange(N)+.5)*(y1-y0)/N); gx=gx.ravel(); gy=gy.ravel()
        ins=shapely.contains_xy(g,gx,gy)
        if ins.sum()>=20:
            gx=gx[ins]; gy=gy[ins]; c=g.centroid; R=(ar/np.pi)**.5*TOWN_K
            wt=np.exp(-((gx-c.x)**2+(gy-c.y)**2)/(2*R*R)); owner=np.full(len(gx),-1)
            for j in tree.query(g,predicate='intersects'):
                m=shapely.contains_xy(seats[j],gx,gy); owner[m&(owner<0)]=j
            tw=collections.defaultdict(float)
            for o,ww in zip(owner,wt):
                if o>=0: tw[keys[o]]+=ww
            T_=sum(tw.values())
            if T_>0: parts=[(sk,v) for sk,v in tw.items()]; tot=T_
    if tot<=0:
        # polygon touches no seat (coastal or island fragments the outline file does not cover): give it to the nearest seat within 15 km
        _n=tree.query_nearest(g,max_distance=15000,all_matches=False)
        if len(_n): parts=[(keys[int(_n[0])],1.0)]; tot=1.0; snapped[kind]+=pop
    if tot<=0: lost[kind]+=pop; return
    for s,x in parts:
        w=x/tot; a=acc[s]
        if kind=='rural': SDA[(k[0],k[1])][s]+=pop*w
        DDA[k[0]][s]+=pop*w   # all people (rural and urban) by district and seat, written when DIST_OUT is set
        a['pop']+=pop*w; a['sc']+=sc*w; a['st']+=stt*w; a[kind]+=pop*w
        for i in range(4): a['rel'][i]+=pop*w*sh[i]
        for i,x in enumerate(ls): LA[s][i]+=pop*w*x
    used[kind]+=pop
with open(SH) as f:
    for l in f:
        if '"pc11_s_id": "%s"'%st not in l[:80]: continue
        d=json.loads(l); p=d['properties']
        k=(str(p['pc11_d_id']).zfill(3),str(p['pc11_sd_id']).zfill(5),str(p['pc11_tv_id']).zfill(6))
        if k not in vil and k not in twn and (k[0],k[2]) in TDT:
            k=TDT[(k[0],k[2])]
            if ('urban',k) in seen: continue
        if k in vil: pop,sc,stt=vil[k]; kind='rural'; sh=share((k[0],k[1],'Rural')) or share((k[0],'00000','Rural'))
        elif k in twn: pop,sc,stt=twn[k]; kind='urban'; sh=share((k[0],'00000','Urban'))
        else: continue
        seen.add((kind,k))
        if kind=='rural': ls=lshare(('subdistrict',k[0],k[1]),2) or lshare(('subdistrict',k[0],'00000'),2)
        else: ls=lshare(('town',k[0],k[2]),1) or lshare(('subdistrict',k[0],'00000'),3)
        if ls is None: ls=[0.0]*len(LANGS); nomix['lang_'+kind]+=1

        if not HAS_REL: sh=[0.0]*4
        elif sh is None: sh=share(('000','00000','Total')) or [0.25]*4; nomix[kind]+=1
        g=make_valid(transform(T,shape(d['geometry'])))
        if kind=='urban' and k in POOL:   # same-name towns in one district are pooled and handled once, after the loop (see TOWN_POOL)
            PG=GRP[POOL[k]]; PG['gs'].append(g); wm=twn[k][0]; PG['w']+=wm
            for i in range(4): PG['sh'][i]+=wm*sh[i]
            PG['ls']=[a+wm*c for a,c in zip(PG['ls'] or [0.0]*len(LANGS),ls)]
            continue
        process(kind,k,pop,sc,stt,sh,ls,g,GIDOF(k))
for gk,PG in GRP.items():   # not 'G': that name holds the religion group names
    ks=[k for k in POOL if POOL[k]==gk]; wsum=PG['w'] or 1.0
    process('urban',ks[0],sum(twn[k][0] for k in ks),sum(twn[k][1] for k in ks),sum(twn[k][2] for k in ks),[x/wsum for x in PG['sh']],[x/wsum for x in PG['ls']],unary_union(PG['gs']) if PG['gs'] else shapely.Polygon(),gk)
cenpop={'rural':sum(v[0] for v in vil.values()),'urban':sum(v[0] for v in twn.values())}
w=csv.writer(open(out,'w',newline=''))
_cf=RE+'/states/%s/config.json'%st
MERGED=json.load(open(_cf)).get('merged_shapes',{}) if os.path.exists(_cf) else {}
w.writerow(['seat','name','covers_seats','people_est','urban_pct','sc_pct','st_pct']+[g+'_pct' for g in G])
for s in keys:
    a=acc[s]; P=a['pop'] or 1
    w.writerow([s,nm[s],('%d-%d'%(MERGED[str(s)][0],MERGED[str(s)][-1])) if str(s) in MERGED else '',round(a['pop']),round(100*a['urban']/P,1),round(100*a['sc']/P,1),round(100*a['st']/P,1)]+([round(100*x/(sum(a['rel']) or 1),1) for x in a['rel']] if HAS_REL else ['']*4))
if os.environ.get('DIST_OUT'):
    wd=csv.writer(open(os.environ['DIST_OUT'],'w',newline='')); wd.writerow(['district','seat','people'])
    for d,m in sorted(DDA.items()):
        for s,v in sorted(m.items()): wd.writerow([d,s,round(v)])
if os.environ.get('SD_OUT'):
    ws=csv.writer(open(os.environ['SD_OUT'],'w',newline='')); ws.writerow(['district','subdistrict','seat','rural_people'])
    for (d,sd),m in sorted(SDA.items()):
        for s,v in sorted(m.items()): ws.writerow([d,sd,s,round(v)])
print('rural people placed %.2f%% of census villages; urban placed %.2f%% of census towns'%(100*used['rural']/cenpop['rural'],100*used['urban']/max(cenpop['urban'],1)),
      '| lost',dict(lost),'| snapped to nearest seat',dict(snapped),'| used default mix',dict(nomix),'| seats',len(keys),'| total placed',round(sum(a['pop'] for a in acc.values())))

if not LANGS: sys.exit(0)
wl=csv.writer(open(out.replace('.csv','_languages.csv'),'w',newline=''))
wl.writerow(['seat','name']+[LNAME[c] for c in LANGS]+['all_other_mother_tongues_pct'])
for s in keys:
    P=acc[s]['pop'] or 1; sh=[100*x/P for x in LA[s]]
    wl.writerow([s,nm[s]]+[round(x,1) for x in sh]+[round(max(0,100-sum(sh)),1)])
