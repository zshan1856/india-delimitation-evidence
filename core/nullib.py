"""Shared pieces of the equal-size random-seat comparison (used by core/null_model_2008.py and core/evaluate_new_map.py).
Units: SHRUG villages (people, SC, ST exact; religion = sub-district rural mix) and towns cut into sample points inside their shapes (people, SC, ST exact; district urban mix).
Random maps: recursive weighted bisection into equal-population compact seats, statewide (A) or inside districts (B)."""
import sys,os,csv,json,glob,collections
import numpy as np, shapely
from shapely.geometry import shape
from shapely.ops import transform,unary_union
from shapely.strtree import STRtree
from shapely.validation import make_valid
from pyproj import Transformer
import warnings; warnings.filterwarnings('ignore')
T=Transformer.from_crs(4326,'+proj=aea +lat_1=12 +lat_2=28 +lat_0=20 +lon_0=78 +datum=WGS84 +units=m',always_xy=True).transform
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

def run_null(xy,w,dist,grp,lo,ln,reps,seed=2008):
    """Metrics of the base map (labels lo), the proposed map (labels ln) and `reps` random equal-size maps of each kind (A statewide, B inside districts) on the same units."""
    _,lo=np.unique(lo,return_inverse=True); _,ln=np.unique(ln,return_inverse=True); ko=lo.max()+1; kn=ln.max()+1
    mo=metrics(lo,w,grp,ko); mn=metrics(ln,w,grp,kn)
    rng=np.random.default_rng(seed); A=[];B=[]
    for r in range(reps):
        A.append(metrics(balanced(xy,w,kn,rng),w,grp,kn))
        lab=-np.ones(len(w),int); base=0; spd=seats_per_district(dist,w,kn)
        for d,kk in spd.items():
            m=np.where(dist==d)[0]
            lab[m]=base+(balanced(xy[m],w[m],kk,rng) if kk>1 else 0); base+=kk
        B.append(metrics(lab,w,grp,base))
    return ko,kn,mo,mn,A,B
