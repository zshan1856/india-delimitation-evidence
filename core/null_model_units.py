"""Whole-unit comparison for the before/after-2008 numbers (follow-up to core/null_model_2008.py).
The equal-size null in null_model_2008.py cuts seats freely through villages; real seats are built from whole Census sub-districts (tehsils/blocks) and towns. Here the random maps are built from whole units too: each sub-district's villages, and each town, is one block that cannot be split, unless it is bigger than half a seat, in which case it is cut into equal compact pieces (a seat cannot be smaller than its block). Cuts fall at block edges, so random seats are lumpy like real ones.
Same villages, same two kinds of random map (A statewide, B inside districts), same numbers per group. Compare with docs/NULL_MODEL_2008_summary.csv.
Usage (repo root): python3 core/null_model_units.py [reps] [state codes...]   -> docs/NULL_MODEL_UNITS_summary.csv"""
import sys,os,csv,json,glob,collections,statistics,gzip
import numpy as np, shapely, shapefile
from shapely.geometry import shape
from shapely.ops import transform,unary_union
from shapely.strtree import STRtree
from shapely.validation import make_valid
from pyproj import Transformer
import warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nullib import *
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
    xy,w,dist,grp,sd=load_villages(st,len(new),return_sd=True)
    lo,ko=label_by(old,xy); ln,kn=label_by(new,xy)
    both=(lo>=0)&(ln>=0); print(name,len(w),'villages; on both maps',int(both.sum()),flush=True)
    xy,w,dist,grp,lo,ln,sd=xy[both],w[both],dist[both],grp[both],lo[both],ln[both],sd[both]
    _,lo=np.unique(lo,return_inverse=True); _,ln=np.unique(ln,return_inverse=True); ko=lo.max()+1; kn=ln.max()+1
    mo=metrics(lo,w,grp,ko); mn=metrics(ln,w,grp,kn)
    nu,A,B=run_null_units(xy,w,dist,grp,sd,kn,REPS)
    row=dict(state=name,code=key,villages=len(w),blocks=nu,seats_new=kn,seats_old=ko,cv_old=round(mo['cv'],3),cv_new=round(mn['cv'],3),cv_null_A=round(np.mean([a['cv'] for a in A]),3),cv_null_B=round(np.mean([b['cv'] for b in B]),3))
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
out='docs/NULL_MODEL_UNITS_summary.csv' if not ONLY else 'work/null_units_partial.csv'
os.makedirs('work',exist_ok=True)
with open(out,'w',newline='') as f:
    w_=csv.DictWriter(f,fieldnames=cols); w_.writeheader(); w_.writerows(rows)
