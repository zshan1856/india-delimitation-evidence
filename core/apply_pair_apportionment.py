"""Re-split the people of two seats whose outlines are known to be wrong but whose joint total is sound.
Usage: apply_pair_apportionment.py STATE_CODE   (reads 'apportion_pairs' in states/<code>/config.json; edits the state's seat_estimates and seat_languages CSVs in place)
Each pair lists two seat numbers and two weights (here registered electors). The pair's people are pooled and divided in the ratio of the weights;
the percentage columns (urban, SC, ST, religion, mother tongue) become the pooled people-weighted shares, the same for both seats.
Used only where a single Census row (a municipal corporation) lies across both seats and no boundary for the real split exists."""
import sys,csv,json,glob
code=sys.argv[1]; cfg=json.load(open(f'states/{code}/config.json'))
fe=glob.glob(f'states/{code}/seat_estimates_*.csv')[0]; fl=glob.glob(f'states/{code}/seat_languages_*.csv')[0]
E=list(csv.DictReader(open(fe))); L=list(csv.DictReader(open(fl)))
for pr in cfg.get('apportion_pairs',[]):
    a,b=[str(x) for x in pr['seats']]; wa,wb=pr['weights']
    ra=next(r for r in E if r['seat']==a); rb=next(r for r in E if r['seat']==b); pa,pb=int(ra['people_est']),int(rb['people_est']); tot=pa+pb
    cols=[c for c in E[0] if c.endswith('_pct')]
    for c in cols: ra[c]=rb[c]=str(round((float(ra[c])*pa+float(rb[c])*pb)/tot,1))
    ra['people_est']=str(round(tot*wa/(wa+wb))); rb['people_est']=str(tot-int(ra['people_est']))
    la=next(r for r in L if r['seat']==a); lb=next(r for r in L if r['seat']==b)
    for c in L[0]:
        if c not in('seat','name'): la[c]=lb[c]=str(round((float(la[c])*pa+float(lb[c])*pb)/tot,1))
    print('seats',a,b,'pooled',tot,'->',ra['people_est'],rb['people_est'])
csv.DictWriter(open(fe,'w',newline=''),E[0].keys()).writeheader(); w=csv.DictWriter(open(fe,'a',newline=''),E[0].keys()); w.writerows(E)
csv.DictWriter(open(fl,'w',newline=''),L[0].keys()).writeheader(); w=csv.DictWriter(open(fl,'a',newline=''),L[0].keys()); w.writerows(L)
