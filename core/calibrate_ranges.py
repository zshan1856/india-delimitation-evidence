"""Sets the working error ranges in states/<code>/config.json from measured errors (replaces the placeholders of 23 Dec 2026).
Ranges are in percentage points and say how far a seat's share is usually from the truth: the 90th percentile of absolute errors.
Rural-class seats (estimated urban share < 30%)
  SC, ST   : p90 of |estimate - truth| over the seats of the state in core/truth_units.py (seats made of whole Census units listed by the order),
             rounded up. A state with 15 or more tested seats uses its own p90; with 5 to 14 seats the larger of its own and the pooled p90;
             with fewer the pooled p90.
  religion : the same rule on the error of a district-level rural mix (column proxy_*): a coarser method than ours, so an upper-side stand-in for
             the error of seats that split a sub-district, which cannot be tested directly (no village-level religion exists). Our own method's
             measured error on whole-unit seats is reported next to it (docs/RANGES.md).
Urban-class seats (>= 30% urban)
  SC       : at least URBAN_SC (Chennai test: 16 seats built from Census wards, raw estimator, p90 12.3 points, see core/truth_cities.py).
  ST       : at least URBAN_ST (same test, p90 0.2; thin evidence).
  religion : no truth exists (ward-level religion is not published): keeps the 23 Dec placeholder, labelled untested.
Usage (repo root): python3 core/calibrate_ranges.py"""
import csv,glob,json,math,collections
URBAN_SC,URBAN_ST=13,1
def p90(x): x=sorted(x); return x[min(len(x)-1,int(.9*len(x)))] if x else None
E=collections.defaultdict(lambda:collections.defaultdict(list)); A=collections.defaultdict(list)
for p in glob.glob('states/*/truth_units_check.csv'):
    c=p.split('/')[1]
    for r in csv.DictReader(open(p)):
        for g in('sc','st'):
            if r.get('truth_'+g) not in(None,'') and r.get('est_'+g) not in(None,''): E[c][g].append(abs(float(r['truth_'+g])-float(r['est_'+g])))
        for g in('hindu','muslim','christian'):
            if r.get('truth_'+g) not in(None,'') and r.get('proxy_'+g) not in(None,''): E[c]['rel'].append(abs(float(r['truth_'+g])-float(r['proxy_'+g])))
            if r.get('truth_'+g) not in(None,'') and r.get('est_'+g) not in(None,''): E[c]['rel_est'].append(abs(float(r['truth_'+g])-float(r['est_'+g])))
POOL={m:[v for c in E for v in E[c][m]] for m in('sc','st','rel','rel_est')}
POOLP={m:p90(POOL[m]) for m in POOL}
def rule(c,m,placeholder,cap):
    x=E[c][m]; n=len(x)//3 if m.startswith('rel') else len(x)
    own=p90(x)
    if n>=15: v,b=own,'own (%d seats)'%n
    elif n>=5: v,b=max(own,POOLP[m]),'larger of own and pooled (%d seats)'%n
    else: return placeholder,'untested, placeholder kept (%d seats in this state)'%n,n,own
    return min(max(1,math.ceil(v)),cap),b,n,own
EST={}
for p in glob.glob('states/*/seat_estimates_*.csv'):
    r=list(csv.DictReader(open(p))); EST[p.split('/')[1]]={g:max(float(x[g+'_pct'] or 0) for x in r) for g in('sc','st')}
rows=[]
for cf in sorted(glob.glob('states/*/config.json')):
    code=cf.split('/')[1]; cfg=json.load(open(cf))
    if cfg.get('range_religion') is None and cfg.get('range_sc_st') is None: continue
    if 'range_religion_urban' not in cfg: cfg['range_religion_urban']=cfg.get('range_religion')   # keep the placeholder for urban seats, untested
    if 'range_placeholder_sc_st' not in cfg: cfg['range_placeholder_sc_st']=cfg.get('range_sc_st')
    cap=lambda g:max(2,math.ceil(0.5*EST.get(code,{}).get(g,100)))   # a range larger than half the largest seat share of the group would say nothing
    ph=cfg['range_placeholder_sc_st']
    sc,bsc,nsc,_=rule(code,'sc',ph,cap('sc')); st,bst,nst,_=rule(code,'st',ph,cap('st'))
    cfg['range_sc']=sc; cfg['range_st']=st; cfg['range_sc_urban']=max(sc,URBAN_SC); cfg['range_st_urban']=max(st,URBAN_ST); cfg['range_sc_st']=max(sc,st)
    if cfg.get('range_religion_urban') is not None:
        rl,brl,nrl,_=rule(code,'rel',cfg['range_religion_urban'],100); cfg['range_religion']=rl; cfg['range_religion_urban']=max(rl,cfg['range_religion_urban'])
    else: rl,brl=None,''
    cfg['range_basis']='measured 24 Dec 2026, see docs/RANGES.md: SC %s; ST %s; religion %s'%(bsc,bst,brl)
    json.dump(cfg,open(cf,'w'),indent=1,ensure_ascii=False); open(cf,'a').write('\n')
    rows.append(dict(code=code,name=cfg['name'],tested_seats=nsc,range_sc=sc,range_st=st,range_sc_urban=cfg['range_sc_urban'],range_st_urban=cfg['range_st_urban'],range_religion=cfg.get('range_religion'),range_religion_urban=cfg.get('range_religion_urban'),
      placeholder_sc_st=cfg['range_placeholder_sc_st'],basis_sc=bsc,basis_st=bst,basis_religion=brl,
      own_method_religion_p90=(round(p90(E[code]['rel_est']),1) if E[code]['rel_est'] else '')))
with open('docs/RANGES_summary.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print('pooled p90:',{k:round(v,2) for k,v in POOLP.items()},'tested seats pooled:',len(POOL['sc']))
for r in rows: print(r['code'],r['name'][:14],'SC',r['range_sc'],'ST',r['range_st'],'rel',r['range_religion'],'urban SC/ST/rel',r['range_sc_urban'],r['range_st_urban'],r['range_religion_urban'],'|',r['basis_st'])
