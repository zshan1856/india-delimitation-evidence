"""Outline-shift test: move the seat outlines 5 km E/W/N/S, re-run the estimate, report how much each seat's shares change.
Usage: test_outline_shift.py STATE_CODE DATAMEET_NAME BASE_CSV OUT_CSV   (runs core/estimate_seats.py 4 times)"""
import sys,os,subprocess,csv,statistics,tempfile
st,dm,base,out=sys.argv[1:5]; here=os.path.dirname(os.path.abspath(__file__))
tmp=tempfile.mkdtemp(); procs=[]
for i,d in enumerate(['5000,0','-5000,0','0,5000','0,-5000']):
    f=f'{tmp}/s{i}.csv'; env=dict(os.environ,SHIFT_M=d)
    procs.append((subprocess.Popen([sys.executable,'-I',here+'/estimate_seats.py',st,dm,f],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL),f))
    if len(procs)%2==0:
        for p,_ in procs[-2:]: p.wait()
for p,_ in procs: p.wait()
b={r['seat']:r for r in csv.DictReader(open(base))}
S=[{r['seat']:r for r in csv.DictReader(open(f))} for _,f in procs]
REL=next(iter(b.values()))['muslim_pct']!=''
G=['muslim','sc','st','hindu'] if REL else ['sc','st']
w=csv.writer(open(out,'w',newline='')); w.writerow(['seat','name']+(['muslim_pct_base'] if REL else [])+['max_abs_change_'+g for g in G])
D={g:[] for g in G}
for k,r in b.items():
    ch={g:max(abs(float(s[k][g+'_pct'])-float(r[g+'_pct'])) for s in S) for g in D}
    for g in D: D[g].append(ch[g])
    w.writerow([k,r['name']]+([r['muslim_pct']] if REL else [])+[round(ch[g],1) for g in G])
for g,v in D.items():
    v=sorted(v); print(g,'median %.1f  p90 %.1f  max %.1f'%(statistics.median(v),v[int(.9*len(v))],v[-1]))
