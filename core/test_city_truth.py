"""Truth test for the town split: seats that the 2008 order defines as whole Census wards have exact people counts.
Chennai seats 11-26 (ward sums, states/33/chennai_city_seats_from_wards_2011.csv) and nine Mumbai seats
(155, 159, 184, 185, 186, 187 are used; 158, 163 and 177 list a ward number that is not in the Census table: sums of the Census 2011 Greater Mumbai ward rows the order lists).
Usage: test_city_truth.py MAHARASHTRA_ESTIMATES_CSV TAMILNADU_RAW_ESTIMATES_CSV   (estimates from core/estimate_seats.py, before apply_exact_city_counts.py)
Prints the median and 90th-percentile absolute error (share of the exact count) for each city. Needs poppler-utils."""
import sys,os,re,csv,statistics
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import order_text as ot
MUM=[155,158,159,163,177,184,185,186,187]
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
wards={int(r['ward_no']):int(r['people_2011']) for r in csv.DictReader(open(HERE+'/states/27/mumbai_wards_census2011.csv'))}   # Census 2011 Population Finder, Greater Mumbai wards
seg=ot.segment(ot.tableA(ot.state_slice('MAHARASHTRA')))
def nums(t):
    t=re.sub(r'\s+',' ',t.split('Part)',1)[1]); out=[]
    t=re.sub(r'(\d+)\s*to\s*(\d+)',lambda m:' '.join(map(str,range(int(m.group(1)),int(m.group(2))+1))),t)
    return [int(x) for x in re.findall(r'\b\d{3,4}\b',t)]
def stats(name,pairs):
    e=sorted(abs(a-b)/b for a,b in pairs); print('%-8s %2d seats  median %.1f%%  p90 %.1f%%'%(name,len(e),100*statistics.median(e),100*e[int(.9*len(e))]))
est={int(r['seat']):int(r['people_est']) for r in csv.DictReader(open(sys.argv[1]))}
ok=[s for s in MUM if all(w in wards for w in nums(seg[s]))]   # seats 158, 163, 177 are left out: a ward number in the order text is not in the Census table (typo or misread)
stats('Mumbai',[(est[s],sum(wards[w] for w in nums(seg[s]))) for s in ok])
ch={int(r['seat']):int(r['people_est']) for r in csv.DictReader(open(sys.argv[2]))}
tr={int(r['seat']):int(r['people_2011']) for r in csv.DictReader(open(HERE+'/states/33/chennai_city_seats_from_wards_2011.csv'))}
stats('Chennai',[(ch[s],tr[s]) for s in range(11,27)])
