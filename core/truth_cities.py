"""City truth test for Scheduled Caste and Tribe shares: Chennai seats 11-26 are exact (Census ward sums, states/33/chennai_city_seats_from_wards_2011.csv).
Compares them with the raw estimator output (work/run_all_33.csv, written by core/run_all_states.py before the exact counts are applied).
Prints the median, 90th percentile and largest absolute error in percentage points. Usage (repo root): python3 core/truth_cities.py"""
import csv,statistics
raw={int(r['seat']):r for r in csv.DictReader(open('work/run_all_33.csv'))}
a=[];b=[]
for r in csv.DictReader(open('states/33/chennai_city_seats_from_wards_2011.csv')):
    e=raw[int(r['seat'])]; a.append(abs(float(r['sc_pct'])-float(e['sc_pct']))); b.append(abs(float(r['st_pct'])-float(e['st_pct'])))
for n,x in(('SC',a),('ST',b)):
    x.sort(); print('Chennai %s: %d seats, median %.1f, p90 %.1f, max %.1f points'%(n,len(x),statistics.median(x),x[int(.9*len(x))],x[-1]))
