"""Compare the unit lists in a delimitation order (mandals, taluks, tehsils, blocks) with the outlines.
Usage: check_extents_subdistricts.py STATE_CODE "DATAMEET ST_NAME" EXT.txt SD_OVERLAY.csv OUT_SEATS.csv
EXT.txt lines: seat|Unit1;Unit2;...   SD_OVERLAY.csv comes from estimate_seats.py with SD_OUT set.
Names are matched exactly or fuzzily (ratio >= 0.86) to Census 2011 sub-district names, inside the seat's district
when the outline file names districts. Prints the share of rural people placed in a seat that the order lists."""
import sys,csv,re,collections,difflib,statistics,os
import shapefile
code,stname,ext,sdf,out=sys.argv[1:6]
RE=os.environ.get('REPO','/home/claude/india-delimitation-evidence')
AC=os.environ.get('DM_AC','/home/claude/dm/m/assembly-constituencies/India_AC')
norm=lambda s:re.sub(r'[^a-z]','',re.sub(r'\(.*?\)','',s.lower()).replace('sub-district','').replace('district','').replace('tehsil','').replace('taluk','').replace('block','').replace('mandal',''))
O={}
for l in open(ext):
    n,rest=l.strip().split('|'); n=int(n)
    for m in rest.split(';'):
        k=norm(m)
        if k: O.setdefault(k,set()).add(n)
SD={};DN={}
for r in csv.reader(open(RE+'/data/census2011/c01_religion_2011_subdistrict.csv')):
    if r[0]!=code or r[4]!='Rural' and r[4]!='Total': continue
    if r[2]!='00000' and r[4]=='Rural': SD[(r[1],r[2])]=norm(r[3])
    if r[2]=='00000' and r[1]!='000' and r[4]=='Total': DN[r[1]]=norm(r[3])
SDIST={}
if not AC.endswith('.geojson'):
    rd=shapefile.Reader(AC); F=[f[0] for f in rd.fields[1:]]
    for rec in rd.iterRecords():
        a=dict(zip(F,rec))
        if a['ST_NAME']==stname: SDIST[int(a['AC_NO'])]=norm(a.get('DIST_NAME') or '')
A=collections.defaultdict(lambda:collections.defaultdict(float))
for r in csv.DictReader(open(sdf)): A[(r['district'],r['subdistrict'])][int(r['seat'])]+=float(r['rural_people'])
names=list(O)
def same(d,s):
    a=DN.get(d); b=SDIST.get(s)
    if not a or not b: return True
    return a==b or a in b or b in a or difflib.SequenceMatcher(None,a,b).ratio()>0.7
def cands(nm):
    if nm in O: return O[nm]
    if len(nm)<5: return None
    b=difflib.get_close_matches(nm,names,n=1,cutoff=0.86)
    return O[b[0]] if b else None
agree=collections.Counter();tot=collections.Counter();P=Q=0;nomatch=0;matched=0;flags=[]
for k,m in A.items():
    nm=SD.get(k)
    if not nm: continue
    C=cands(nm)
    if C is None: nomatch+=1; continue
    C2={s for s in C if same(k[0],s)} or (set() if SDIST else C)
    if not C2: nomatch+=1; continue
    matched+=1
    T=sum(m.values()); ok=sum(v for s,v in m.items() if s in C2); P+=T; Q+=ok
    for s,v in m.items():
        tot[s]+=v
        if s in C2: agree[s]+=v
    if T>8000 and ok/T<0.5: flags.append((nm,round(T),round(100*ok/T),sorted(C2),{s:round(100*v/T) for s,v in sorted(m.items(),key=lambda x:-x[1])[:3]}))
v=sorted(100*agree[s]/tot[s] for s in tot if tot[s]>20000)
print('sub-districts matched',matched,'unmatched',nomatch,'| rural people matched',round(P),'in a listed seat: %.1f%%'%(100*Q/max(P,1)))
if v: print(len(v),'seats: median %.1f, p10 %.1f, under 90: %d, under 70: %d'%(statistics.median(v),v[len(v)//10],sum(x<90 for x in v),sum(x<70 for x in v)))
w=csv.writer(open(out,'w',newline='')); w.writerow(['seat','rural_people_in_matched_units','pct_in_units_the_order_lists_for_this_seat'])
for s in sorted(tot):
    if tot[s]>0: w.writerow([s,round(tot[s]),round(100*agree[s]/tot[s],1)])
for f in sorted(flags,key=lambda x:x[2])[:15]: print(f)
