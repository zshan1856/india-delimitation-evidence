"""Truth test for the share estimates (SC, ST, Hindu, Muslim, Christian) from the delimitation order's own unit lists.
For a seat whose order text lists only whole Census sub-districts (tehsil/taluk/block/mandal) and where none of those units is listed
for another seat, the rural population of the seat is the sum of the Census rows of those units: an exact answer, independent of our
outlines. The seat's estimate also holds towns, so only seats with an estimated urban share <= URBAN_MAX are compared, and the
comparison is made on shares (percentage points). A seat is used only when the unit sum is within 25% to 33% of the estimated rural people (otherwise the order lists part of a unit or a name was matched wrongly). Output: states/<code>/truth_units_check.csv and docs/TRUTH_UNITS_summary.csv.
Usage (repo root): python3 core/truth_units.py [STATE_CODE ...]"""
import csv,re,sys,os,glob,collections,difflib,gzip
URBAN_MAX=float(os.environ.get('URBAN_MAX','10'))
COMPLETE=(float(os.environ.get('COMPLETE_LO','0.75')),float(os.environ.get('COMPLETE_HI','1.33')))   # truth rural people / estimated rural people must lie in this band: otherwise the order lists only PART of a unit or a name was matched to the wrong unit
norm=lambda s:re.sub(r'[^a-z]','',re.sub(r'\(.*?\)','',s.lower()).replace('sub-district','').replace('district','').replace('tehsil','').replace('taluk','').replace('block','').replace('mandal',''))
CENSUS=os.environ.get('CENSUS_DIR','inputs/census')
# rural sub-district rows: totals, SC, ST
SD={}   # (state,district,subdistrict) -> dict
for r in csv.DictReader(open(CENSUS+'/pca_village.csv')):
    if r['Level']=='SUB-DISTRICT' and r['TRU']=='Rural':
        SD[(r['State'],r['District'],r['Subdistt'])]=dict(name=r['Name'],tot=int(r['TOT_P']),sc=int(r['P_SC']),st=int(r['P_ST']))
REL={}
for r in csv.DictReader(open('data/census2011/c01_religion_2011_subdistrict.csv')):
    if r['tru']=='Rural' and r['subdistrict']!='00000':
        REL[(r['state'],r['district'],r['subdistrict'])]={k:int(r[k] or 0) for k in('total','hindu','muslim','christian','sikh','buddhist','jain','other','not_stated')}
DREL={}
for r in csv.DictReader(open('data/census2011/c01_religion_2011_subdistrict.csv')):
    if r['tru']=='Rural' and r['subdistrict']=='00000' and r['district']!='000' and int(r['total'] or 0):
        t=int(r['total']); DREL[(r['state'],r['district'])]={g:int(r[g] or 0)/t*100 for g in('hindu','muslim','christian')}
codes=sys.argv[1:] or sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob('states/*/order_extents_2008_*.csv'))
summ=[]
for code in codes:
    CC='28' if code in('28','36') else code   # Andhra Pradesh and Telangana are one Census state
    est=glob.glob(f'states/{code}/seat_estimates_*.csv'); ext=f'states/{code}/order_extents_2008_units.csv'
    if not os.path.exists(ext): ext=f'states/{code}/order_extents_2008_mandals.csv'
    sdf=f'states/{code}/seat_districts_census2011.csv'
    if not est or not os.path.exists(ext) or not os.path.exists(sdf): continue
    E={int(r['seat']):r for r in csv.DictReader(open(est[0]))}
    U={int(r['seat']):[norm(u) for u in (r.get('units_listed_in_order') or r['mandals_listed_in_order']).split(';') if norm(u)] for r in csv.DictReader(open(ext))}
    # districts of each seat with >= 10% of its people
    D=collections.defaultdict(dict)
    for r in csv.DictReader(open(sdf)): D[int(r['seat'])][r['district']]=float(r['people'])
    SDN=collections.defaultdict(list)   # (district) -> [(subdistrict, normname)]
    for (s,d,sd),v in SD.items():
        if s==CC and sd!='00000': SDN[d].append((sd,norm(v['name'])))
    match={}   # seat -> list of (district,subdistrict) or None if any unit unmatched
    for seat,us in U.items():
        tot=sum(D[seat].values()) or 1; ds=[d for d,p in D[seat].items() if p/tot>=0.10]
        got=[]; ok=bool(us)
        for u in us:
            hit=[(d,sd) for d in ds for sd,n in SDN[d] if n==u]
            if not hit and len(u)>=6:
                for d in ds:
                    names=[n for sd,n in SDN[d]]; b=difflib.get_close_matches(u,names,n=1,cutoff=0.9)
                    if b: hit+= [(d,sd) for sd,n in SDN[d] if n==b[0]]
            if len(set(hit))!=1: ok=False; break
            got.append(hit[0])
        match[seat]=got if ok else None
    uses=collections.Counter(k for v in match.values() if v for k in set(v))
    out=[]; dropped=0; n_all=len(U); n_match=sum(1 for v in match.values() if v)
    for seat,v in sorted(match.items()):
        if not v or seat not in E or any(uses[k]>1 for k in v): continue
        e=E[seat]
        if float(e['urban_pct'])>URBAN_MAX: continue
        t=sum(SD[(CC,)+k]['tot'] for k in v if (CC,)+k in SD)
        if t<=0 or any((CC,)+k not in SD for k in v): continue
        er=float(e['people_est'])*(1-float(e['urban_pct'])/100)
        if not (COMPLETE[0]<=t/er<=COMPLETE[1]): dropped+=1; continue
        sc=sum(SD[(CC,)+k]['sc'] for k in v)/t*100; st=sum(SD[(CC,)+k]['st'] for k in v)/t*100
        rl=[REL.get((CC,)+k) for k in v]; row={'seat':seat,'name':e['name'],'units':len(v),'truth_rural_people':t,'est_people':e['people_est'],'est_urban_pct':e['urban_pct'],
            'truth_sc':round(sc,1),'est_sc':e['sc_pct'],'truth_st':round(st,1),'est_st':e['st_pct']}
        if all(rl):
            tt=sum(r['total'] for r in rl)
            tp=sum(D[seat].values()) or 1
            for g in('hindu','muslim','christian'):
                row['truth_'+g]=round(sum(r[g] for r in rl)/tt*100,1); row['est_'+g]=e.get(g+'_pct','')
                if all((CC,d) in DREL for d in D[seat]): row['proxy_'+g]=round(sum(D[seat][d]*DREL[(CC,d)][g] for d in D[seat])/tp,1)   # what a district-level rural mix would give (coarser than our estimate)
        out.append(row)
    if not out: print(code,'no testable seats'); continue
    cols=[]
    for o in out: cols+=list(o.keys())
    with open(f'states/{code}/truth_units_check.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(cols)),extrasaction='ignore'); w.writeheader(); w.writerows(out)
    def pct(x,q):
        x=sorted(x); return x[min(len(x)-1,int(q*len(x)))] if x else ''
    row={'code':code,'seats_in_order':n_all,'seats_all_units_matched':n_match,'seats_dropped_incomplete':dropped,'seats_tested':len(out)}
    for g in('sc','st','hindu','muslim','christian'):
        d=[abs(float(r['truth_'+g])-float(r['est_'+g])) for r in out if r.get('truth_'+g) not in (None,'') and r.get('est_'+g) not in (None,'')]
        row[g+'_n']=len(d); row[g+'_median']=round(pct(d,.5),2) if d else ''; row[g+'_p90']=round(pct(d,.9),2) if d else ''; row[g+'_max']=round(max(d),1) if d else ''
    summ.append(row); print(row)
if len(sys.argv)==1 and summ:
    with open('docs/TRUTH_UNITS_summary.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(summ[0].keys())); w.writeheader(); w.writerows(summ)
