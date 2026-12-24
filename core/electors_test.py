"""Electors test: registered electors per seat (data/electors/electors_by_seat.csv, latest election on the same boundaries) against our
2011 Census people per seat. The ratio electors/people is not constant (age structure, registration, migration and the years between
2011 and the election change it), so the test is relative: each seat's ratio is divided by the median ratio of the seats of its state and
class (rural: estimated urban share < 30%, urban: >= 30%; the whole state when a class has fewer than 8 seats). A seat far from its state's
usual ratio has a people estimate that is off, or an unusual population. The spread is an UPPER BOUND on our people error: it holds the real
differences as well. Writes states/<code>/electors_check.csv and docs/ELECTORS_TEST_summary.csv.   Usage (repo root): python3 core/electors_test.py"""
import csv,glob,os,statistics,collections
E={}
for r in csv.DictReader(open('data/electors/electors_by_seat.csv')): E[(r['code'],int(r['seat']))]=(int(float(r['Electors'])),str(int(float(r['Year']))))
def pct(x,q): x=sorted(x); return x[min(len(x)-1,int(q*len(x)))]
summ=[]
for p in sorted(glob.glob('states/*/seat_estimates_*.csv')):
    code=p.split('/')[1]; rows=[]
    for r in csv.DictReader(open(p)):
        k=(code,int(r['seat']))
        if k in E and not r['covers_seats'] and float(r['people_est'])>0:
            rows.append(dict(seat=int(r['seat']),name=r['name'],urban=float(r['urban_pct']),people=int(float(r['people_est'])),electors=E[k][0],year=E[k][1]))
    if len(rows)<10: continue
    for r in rows: r['cls']='urban' if r['urban']>=30 else 'rural'; r['ratio']=r['electors']/r['people']
    med={c:statistics.median(r['ratio'] for r in rows if r['cls']==c) for c in('rural','urban') if sum(1 for r in rows if r['cls']==c)>=8}
    allmed=statistics.median(r['ratio'] for r in rows)
    for r in rows: r['dev']=r['ratio']/med.get(r['cls'],allmed)-1; r['ratio_median_used']=med.get(r['cls'],allmed)
    with open(f'states/{code}/electors_check.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow(['seat','name','electors','election_year','people_est','electors_per_person','state_class_median','deviation','class'])
        for r in rows: w.writerow([r['seat'],r['name'],r['electors'],r['year'],r['people'],round(r['ratio'],4),round(r['ratio_median_used'],4),round(r['dev'],3),r['cls']])
    d=lambda c:[abs(r['dev']) for r in rows if c is None or r['cls']==c]
    s=dict(code=code,seats=len(rows),election_year=rows[0]['year'],median_ratio=round(allmed,3))
    for c in(None,'rural','urban'):
        x=d(c); n=c or 'all'
        s[n+'_n']=len(x); s[n+'_median']=round(statistics.median(x),3) if x else ''; s[n+'_p90']=round(pct(x,.9),3) if x else ''; s[n+'_share_over25']=round(sum(1 for v in x if v>.25)/len(x),3) if x else ''
    summ.append(s)
with open('docs/ELECTORS_TEST_summary.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(summ[0].keys())); w.writeheader(); w.writerows(summ)
for s in summ: print(s['code'],s['seats'],s['election_year'],'rural n',s['rural_n'],'med',s['rural_median'],'p90',s['rural_p90'],'| urban n',s['urban_n'],'med',s['urban_median'],'p90',s['urban_p90'])
