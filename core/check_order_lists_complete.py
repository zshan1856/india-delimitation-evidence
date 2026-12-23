"""Completeness check for the unit lists read from the delimitation order (no outline needed).
Usage: check_order_lists_complete.py STATE_CODE EXT.txt OUT.csv      EXT.txt lines: seat|Unit1;Unit2;...
(1) Census 2011 rural sub-districts that no seat's list names (fuzzy match, ratio >= 0.86, inside any seat's text): a large one
    may be a unit the extraction missed, or a unit renamed or created after the order (Census 2011 postdates the 2008 order).
(2) Seats whose listed units match no Census sub-district at all (extraction or spelling problem).
(3) Census sub-districts named under more than 2 seats.
Prints the share of rural people in unnamed sub-districts and writes the unnamed ones to OUT.csv."""
import sys,csv,re,collections,difflib,os
code,ext,out=sys.argv[1:4]
RE=os.environ.get('REPO','/home/claude/india-delimitation-evidence')
norm=lambda s:re.sub(r'[^a-z]','',re.sub(r'\(.*?\)','',s.lower()).replace('sub-district','').replace('district','').replace('tehsil','').replace('taluk','').replace('block','').replace('mandal',''))
O=collections.defaultdict(set)
for l in open(ext):
    n,rest=l.strip().split('|'); 
    for m in rest.split(';'):
        k=norm(m)
        if k: O[k].add(int(n))
names=list(O)
SD={}
for r in csv.reader(open(RE+'/data/census2011/c01_religion_2011_subdistrict.csv')):
    if r[0]==code and r[2]!='00000' and r[4]=='Rural': SD[(r[1],r[2])]=(norm(r[3]),r[3],int(r[5]))
tot=sum(v[2] for v in SD.values()); un=[]; multi=[]; hit=set()
for k,(nn,raw,pop) in SD.items():
    c=[nn] if nn in O else difflib.get_close_matches(nn,names,1,0.86)
    if c: hit.add(c[0]); 
    else: un.append((raw.replace('Sub-District - ',''),k[0],pop))
    if c and len(O[c[0]])>2: multi.append((raw,sorted(O[c[0]])))
unp=sum(x[2] for x in un)
seats_nomatch=[]
sdn=[v[0] for v in SD.values()]
for l in open(ext):
    n,rest=l.strip().split('|'); ms=[m for m in rest.split(';') if norm(m)]
    if ms and not any(norm(m) in sdn or difflib.get_close_matches(norm(m),sdn,1,0.86) for m in ms): seats_nomatch.append(int(n))
w=csv.writer(open(out,'w',newline='')); w.writerow(['census_subdistrict','district_code','rural_people']); w.writerows(sorted(un,key=lambda x:-x[2]))
print(code,'sub-districts',len(SD),'not named by any seat',len(un),'= %.1f%% of rural people'%(100*unp/max(tot,1)),'| seats with no unit matching a Census name:',seats_nomatch,'| named under >2 seats:',len(multi))
