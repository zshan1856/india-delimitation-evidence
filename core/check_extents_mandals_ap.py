"""Compare the order's mandal lists with where the outlines put each Census 2011 sub-district (mandal). Usage: ap_extent_check.py EXT.txt SD.csv NAMES.csv OUT.csv"""
import sys,csv,re,collections,difflib
ext,sdf,c01,out=sys.argv[1:5]
norm=lambda s:re.sub(r'[^a-z]','',s.lower().replace('sub-district','').replace('(rural)','').replace('(m)',''))
O={}  # norm name -> set of seats; per seat list
seat_m=collections.defaultdict(list)
for l in open(ext):
    n,rest=l.strip().split('|'); n=int(n)
    for m in rest.split(';'):
        key=norm(re.sub(r'\(.*?\)','',m)); 
        if key: O.setdefault(key,set()).add(n); seat_m[n].append((key,m))
SD={}
for r in csv.reader(open(c01)):
    if r[0]=='28' and r[2]!='00000' and r[4]=='Rural': SD[(r[1],r[2])]=norm(r[3])
A=collections.defaultdict(lambda:collections.defaultdict(float))
for r in csv.DictReader(open(sdf)): A[(r['district'],r['subdistrict'])][int(r['seat'])]+=float(r['rural_people'])
names=list(O)
def cands(nm):
    if nm in O: return O[nm],'exact'
    if len(nm)<5: return None,''
    best=difflib.get_close_matches(nm,names,n=1,cutoff=0.86)
    return (O[best[0]],'fuzzy') if best else (None,'')
agree=collections.Counter(); tot=collections.Counter(); bad=collections.defaultdict(list)
stat=collections.Counter(); ppl=collections.Counter()
for k,m in A.items():
    nm=SD.get(k)
    if not nm: continue
    C,how=cands(nm)
    T=sum(m.values())
    if C is None: stat['no name match']+=1; ppl['no name match']+=T; continue
    ok=sum(v for s,v in m.items() if s in C)
    stat['matched']+=1; ppl['matched']+=T; ppl['agree']+=ok
    top=max(m,key=m.get)
    for s,v in m.items(): 
        tot[s]+=v
        if s in C: agree[s]+=v
    if ok/T<0.8 and T>5000: bad[top].append((nm,round(T),round(100*ok/T),sorted(C)[:3],top))
print('sub-districts matched by name',stat['matched'],'unmatched',stat['no name match'],'| rural people in matched ones',round(ppl['matched']),'of which in a seat the order lists them under',round(100*ppl['agree']/ppl['matched'],1),'%')
w=csv.writer(open(out,'w',newline='')); w.writerow(['seat','rural_people_in_matched_mandals','pct_in_mandals_the_order_lists_for_this_seat'])
low=[]
for s in sorted(x for x in tot if tot[x]>0):
    p=100*agree[s]/tot[s]; w.writerow([s,round(tot[s]),round(p,1)])
    if p<80 and tot[s]>20000: low.append((s,round(p)))
print('seats with under 80% agreement:',len(low),low[:40])
n=0
for top,v in sorted(bad.items()):
    for x in v[:2]:
        if n<25: print('   mandal',x); n+=1
