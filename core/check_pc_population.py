"""Vintage check: Lok Sabha seats drawn in 2008 hold roughly equal people (on 2001 counts; 2011 drift is expected).
Groups our seat estimates by the parliamentary seat (PC_NO) in the DataMeet outline file and reports the spread.
Usage: check_pc_population.py DM_AC_PATH   (run from repo root)"""
import sys,shapefile,collections,csv,json,glob
rd=shapefile.Reader(sys.argv[1]); F=[f[0] for f in rd.fields[1:]]
acpc={}; 
for r in rd.iterRecords():
    a=dict(zip(F,r))
    if a['AC_NO']>0: acpc[(a['ST_NAME'],a['AC_NO'])]=(a['PC_NO'],a['PC_NAME'])
NM={'10':'BIHAR','24':'GUJARAT','27':'MAHARASHTRA','29':'KARNATAKA','32':'KERALA'}
print('state,pcs,min_pct,max_pct,within20,largest,smallest')
for f in sorted(glob.glob('states/*/config.json')):
    cf=json.load(open(f)); c=cf['state_code']; dmn=cf.get('datameet_name') or NM[c]
    tot=collections.Counter(); nm={}
    for r in csv.DictReader(open(f'states/{c}/seat_estimates_census2011_on_datameet_map.csv')):
        if r.get('covers_seats'): continue
        k=(dmn,int(r['seat']))
        if k in acpc: tot[acpc[k][0]]+=float(r['people_est']); nm[acpc[k][0]]=acpc[k][1]
    if len(tot)<3: continue
    m=sum(tot.values())/len(tot); dev={k:100*(v/m-1) for k,v in tot.items()}
    hi=max(dev,key=dev.get); lo=min(dev,key=dev.get)
    print('%s,%d,%.0f,%.0f,%d,%s %.0f,%s %.0f'%(cf['name'],len(tot),dev[lo],dev[hi],sum(abs(d)<=20 for d in dev.values()),nm[hi],dev[hi],nm[lo],dev[lo]))
