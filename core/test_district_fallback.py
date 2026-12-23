"""How wrong is it to give a sub-district the mix of the rest of its district? (upper bound on the within-sub-district mix error)
Usage: test_district_fallback.py STATE_CODE   -> population-weighted median / p90 / max absolute miss, in points."""
import csv,sys
st=sys.argv[1]
rows=[r for r in csv.reader(open('data/census2011/c01_religion_2011_subdistrict.csv'))][1:]
R={(r[1],r[2]):[int(x) for x in r[5:14]] for r in rows if r[0]==st and r[4]=='Rural'}
E={'muslim':[],'hindu':[]}; W=[]
for (d,s),v in R.items():
    if s=='00000' or d=='000' or v[0]<=0: continue
    rest=[a-b for a,b in zip(R[(d,'00000')],v)]
    if rest[0]<=0: continue
    W.append(v[0])
    for k,i in (('muslim',2),('hindu',1)): E[k].append(abs(100*v[i]/v[0]-100*rest[i]/rest[0]))
def wq(x,w,q):
    c=0;T=sum(w)
    for a,b in sorted(zip(x,w)):
        c+=b
        if c>=q*T: return a
for k,e in E.items(): print(k,'units',len(e),'median %.1f  p90 %.1f  max %.1f'%(wq(e,W,.5),wq(e,W,.9),max(e)))
