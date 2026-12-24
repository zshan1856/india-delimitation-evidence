"""Equal-size comparison for the before/after-2008 numbers .
Question: is the group concentration of the 2008 seats (dissimilarity index) unusual for seats of equal size, or what equal-size compact seats give anyway?
Units: SHRUG villages (Census 2011 people, SC and ST exact, religion mix of their sub-district, rural C-01) and town shapes (people, SC, ST exact; district urban mix), each town cut into small sample points inside its shape so it can fall in several seats. A village belongs to the seat that holds its centre.
Three maps on the same villages: the pre-2008 seats, the 2008 seats, and N random equal-population compact maps (N = number of seats), two kinds:
  A: statewide, weighted balanced k-means (compact, no district rule)
  B: same inside each district, seats shared out by population (the Commission's rule that seats stay inside districts, approximately)
Numbers differ a little from docs/BEFORE_AFTER_2008_summary.csv (towns are spread by points, not the 1 km grid).
Usage (repo root): python3 core/null_model_2008.py [reps] [state codes...]   -> docs/NULL_MODEL_2008_summary.csv"""
import sys,os,csv,json,glob,collections,statistics,gzip
import numpy as np, shapely, shapefile
from shapely.geometry import shape
from shapely.ops import transform,unary_union
from shapely.strtree import STRtree
from shapely.validation import make_valid
from pyproj import Transformer
import warnings; warnings.filterwarnings('ignore')
REPS=int(sys.argv[1]) if len(sys.argv)>1 else 20
ONLY=sys.argv[2:]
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
MIX={}; MIXU={}
with open('data/census2011/c01_religion_2011_subdistrict.csv') as f:
    r=csv.reader(f); next(r)
    for x in r:
        if x[4]=='Urban' and x[2]=='00000' and x[1]!='000':
            v=[int(y) for y in x[5:14]]; t=v[0]
            if t>0: MIXU[(x[0],x[1])]=[v[1]/t,v[2]/t,v[3]/t]
        if x[4]=='Rural' and x[2]!='00000':
            v=[int(y) for y in x[5:14]]; t=v[0]
            if t>0: MIX[(x[0],x[1],x[2])]=[v[1]/t,v[2]/t,v[3]/t]
def load_villages(st,nseats):
    vil={}
    with open('inputs/census/pca_village.csv') as f:
        r=csv.reader(f); next(r)
        for x in r:
            if x[0]==st and x[6]=='VILLAGE': vil[(x[1],x[2],x[3])]=(int(x[10]),int(x[16]),int(x[19]))
    _tw={}
    with open('inputs/census/pca_town.csv') as f:
        r=csv.reader(f); next(r)
        for x in r:
            if x[0]==st and x[6]=='TOWN' and x[8]=='Urban': _tw.setdefault((x[1],x[2],x[3]),[]).append((x[7],int(x[10]),int(x[16]),int(x[19])))
    twn={}
    for k,rs in _tw.items():
        use=[y for y in rs if '+ OG' in y[0]] or rs; twn[k]=tuple(sum(y[i] for y in use) for i in (1,2,3))
    TDT={(a,c):(a,b,c) for (a,b,c) in twn if b=='99999'}
    tot=sum(v[0] for v in vil.values())+sum(v[0] for v in twn.values()); unit=tot/nseats/6
    rng=np.random.default_rng(11)
    xs=[];ps=[];dist=[];grp=[]
    with open('inputs/shrug-village-pc11.geojsonl') as f:
        for l in f:
            if '"pc11_s_id": "%s"'%st not in l[:80]: continue
            d=json.loads(l); p=d['properties']
            k=(str(p['pc11_d_id']).zfill(3),str(p['pc11_sd_id']).zfill(5),str(p['pc11_tv_id']).zfill(6))
            if k not in vil and k not in twn and (k[0],k[2]) in TDT: k=TDT[(k[0],k[2])]
            if k in twn:
                pop,sc,stt=twn[k]
                if pop<=0: continue
                g=shape(d['geometry'])
                if g.is_empty: continue
                m=MIXU.get((st,k[0]),[np.nan]*3); mm=int(min(60,max(1,np.ceil(pop/unit)))); x0,y0,x1,y1=g.bounds; pts=[]; tries=0
                while len(pts)<mm and tries<4000:
                    tries+=1; q=shapely.Point(rng.uniform(x0,x1),rng.uniform(y0,y1))
                    if g.contains(q): pts.append((q.x,q.y))
                if not pts: c=g.representative_point(); pts=[(c.x,c.y)]
                for a,b in pts:
                    xs.append((a,b)); ps.append(pop/len(pts)); dist.append(k[0]); grp.append([pop/len(pts)*m[0],pop/len(pts)*m[1],pop/len(pts)*m[2],sc/len(pts),stt/len(pts)])
                continue
            if k not in vil: continue
            pop,sc,stt=vil[k]
            if pop<=0: continue
            g=shape(d['geometry']);
            if g.is_empty: continue
            c=g.representative_point(); xs.append((c.x,c.y))
            m=MIX.get((st,k[0],k[1]))
            if m is None: m=[np.nan]*3
            grp.append([pop*m[0],pop*m[1],pop*m[2],sc,stt]); ps.append(pop); dist.append(k[0])
    xy=np.array([T(a,b) for a,b in xs]); return xy,np.array(ps,float),np.array(dist),np.array(grp,float)
GN=['hindu','muslim','christian','sc','st']
def metrics(lab,w,grp,k):
    ok=lab>=0; lab=lab[ok]; w=w[ok]; g=grp[ok]
    P=np.bincount(lab,w,k); keep=P>0; Pk=P[keep]; tot=Pk.sum(); out=dict(cv=Pk.std()/Pk.mean())
    for j,n in enumerate(GN):
        vals=np.nan_to_num(g[:,j]); ratio=1.0
        # villages without a religion mix are left out of that group's totals on both sides
        if j<3:
            m=~np.isnan(g[:,j]); P2=np.bincount(lab[m],w[m],k)[keep]; G=np.bincount(lab[m],g[m,j],k)[keep]
        else:
            P2=Pk; G=np.bincount(lab,vals,k)[keep]
        T2=P2.sum(); GG=G.sum()
        if GG<=0 or GG>=T2: out[n]=np.nan; continue
        out[n]=0.5*np.abs(G/GG-(P2-G)/(T2-GG)).sum()
    return out
def balanced(xy,w,k,rng):
    """Equal-population compact seats by recursive weighted bisection: the points are cut along their long axis (turned by a random angle up to 35 degrees) at the population quantile k1/k, then each part is cut again until k seats are left."""
    lab=np.zeros(len(w),int); nxt=[0]
    def rec(idx,k):
        if k==1: lab[idx]=nxt[0]; nxt[0]+=1; return
        P=xy[idx]; W=w[idx]; mu=(P*W[:,None]).sum(0)/W.sum(); C=np.cov((P-mu).T,aweights=W) if len(idx)>2 else np.eye(2)
        ev,vec=np.linalg.eigh(C); ang=np.arctan2(vec[1,1],vec[0,1])+rng.uniform(-0.61,0.61); u=np.array([np.cos(ang),np.sin(ang)])
        k1=k//2 if (k%2==0 or rng.random()<.5) else k//2+1
        o=np.argsort(P@u); cw=np.cumsum(W[o]); cut=int(np.searchsorted(cw,cw[-1]*k1/k)); cut=min(max(cut,1),len(idx)-1)
        rec(idx[o[:cut]],k1); rec(idx[o[cut:]],k-k1)
    rec(np.arange(len(w)),k); return lab
def seats_per_district(dist,w,k):
    ds=sorted(set(dist)); P=np.array([w[dist==d].sum() for d in ds]); q=P/P.sum()*k; n=np.maximum(np.floor(q).astype(int),1)
    while n.sum()<k: n[np.argmax(q-n)]+=1
    while n.sum()>k: n[np.argmax(n-q)]-=1
    return dict(zip(ds,n))
def label_by(polys,xy):
    ks=list(polys); tree=STRtree([polys[a] for a in ks]); lab=-np.ones(len(xy),int)
    pts=shapely.points(xy[:,0],xy[:,1])
    i,j=tree.query(pts,predicate='within')
    lab[i]=j; return lab,len(ks)
rows=[]
groups=[('28','Andhra Pradesh and Telangana')]+[(c,cfg[c]['name']) for c in sorted(cfg)]
summ={r['code']:r for r in csv.DictReader(open('docs/BEFORE_AFTER_2008_summary.csv'))}
for code,name in groups:
    cs=['28','36'] if code=='28' else [code]
    if code=='36' or name=='Andhra Pradesh': continue
    key='28+36' if code=='28' else code
    if key not in summ: continue
    if ONLY and code not in ONLY: continue
    xy_all=[];w_all=[];d_all=[];g_all=[];lo_all=[];ln_all=[];off=0;noff=0;nseat=0
    # AP and Telangana: one pool, villages from census code 28 only; Telangana's old/new seats pooled by outline
    st='28' if code=='28' else code
    old=old_outlines(code); new=new_outlines(code)
    xy,w,dist,grp=load_villages(st,len(new))
    lo,ko=label_by(old,xy); ln,kn=label_by(new,xy)
    both=(lo>=0)&(ln>=0); print(name,len(w),'villages; on both maps',int(both.sum()),flush=True)
    xy,w,dist,grp,lo,ln=xy[both],w[both],dist[both],grp[both],lo[both],ln[both]
    # relabel to consecutive
    _,lo=np.unique(lo,return_inverse=True); _,ln=np.unique(ln,return_inverse=True); ko=lo.max()+1; kn=ln.max()+1
    mo=metrics(lo,w,grp,ko); mn=metrics(ln,w,grp,kn)
    rng=np.random.default_rng(2008); A=[];B=[]
    for r in range(REPS):
        A.append(metrics(balanced(xy,w,kn,rng),w,grp,kn))
        lab=-np.ones(len(w),int); base=0; spd=seats_per_district(dist,w,kn)
        for d,kk in spd.items():
            m=np.where(dist==d)[0]
            lab[m]=base+(balanced(xy[m],w[m],kk,rng) if kk>1 else 0); base+=kk
        B.append(metrics(lab,w,grp,base))
    row=dict(state=name,code=key,villages=len(w),seats_new=kn,seats_old=ko,cv_old=round(mo['cv'],3),cv_new=round(mn['cv'],3),cv_null_A=round(np.mean([a['cv'] for a in A]),3),cv_null_B=round(np.mean([b['cv'] for b in B]),3))
    for n in GN:
        for nm,L in(('A',A),('B',B)):
            v=np.array([x[n] for x in L]); 
            row[f'{n}_null{nm}_mean']=round(float(np.nanmean(v)),3); row[f'{n}_null{nm}_p5']=round(float(np.nanpercentile(v,5)),3); row[f'{n}_null{nm}_p95']=round(float(np.nanpercentile(v,95)),3)
            row[f'{n}_new_above_null{nm}']=round(float((v<mn[n]).mean()),2)
        row[f'{n}_old']=round(float(mo[n]),3); row[f'{n}_new']=round(float(mn[n]),3)
    rows.append(row); print(' CV old/new/nullA/nullB',row['cv_old'],row['cv_new'],row['cv_null_A'],row['cv_null_B'],'| Muslim old/new/A/B',row['muslim_old'],row['muslim_new'],row['muslim_nullA_mean'],row['muslim_nullB_mean'],flush=True)
cols=[]
for r in rows:
    for k in r:
        if k not in cols: cols.append(k)
out='docs/NULL_MODEL_2008_summary.csv' if not ONLY else 'work/null_partial.csv'
os.makedirs('work',exist_ok=True)
with open(out,'w',newline='') as f:
    w_=csv.DictWriter(f,fieldnames=cols); w_.writeheader(); w_.writerows(rows)
