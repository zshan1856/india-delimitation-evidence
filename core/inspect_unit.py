"""Show, for one Census sub-district, which seats the order lists it under and where the outline puts its rural people.
Usage: inspect_unit.py STATE_CODE UNIT_NAME EXT_CSV_OR_TXT SD_OVERLAY.csv [DATAMEET ST_NAME]   (env REPO, DM_AC)"""
import sys,csv,re,os,collections
code,unit,ext,sdf=sys.argv[1:5]; stname=sys.argv[5] if len(sys.argv)>5 else None
RE=os.environ.get('REPO','.'); AC=os.environ.get('DM_AC')
norm=lambda s:re.sub(r'[^a-z]','',re.sub(r'\(.*?\)','',s.lower()).replace('sub-district','').replace('district','').replace('tehsil','').replace('taluk','').replace('block','').replace('mandal',''))
u=norm(unit); listed=collections.defaultdict(list)
for l in open(ext):
    l=l.strip()
    if '|' in l: s,r=l.split('|',1)
    elif ',' in l and l[0].isdigit(): s,r=l.split(',',1)
    else: continue
    for m in re.split(r';',r):
        if norm(m)==u: listed[s].append(m)
names={}
for r in csv.reader(open(RE+'/data/census2011/c01_religion_2011_subdistrict.csv')):
    if r[0]==code and r[4]=='Rural' and r[2]!='00000' and norm(r[3])==u: names[(r[1],r[2])]=r[3]
seatname={}
if AC and stname:
    import shapefile
    rd=shapefile.Reader(AC);F=[f[0] for f in rd.fields[1:]]
    for rec in rd.iterRecords():
        a=dict(zip(F,rec))
        if a['ST_NAME']==stname: seatname[int(a['AC_NO'])]=a['AC_NAME']
A=collections.defaultdict(lambda:collections.defaultdict(float))
for r in csv.DictReader(open(sdf)): A[(r['district'],r['subdistrict'])][int(r['seat'])]+=float(r['rural_people'])
print(unit,'| order lists it in seats',dict(listed) or 'none')
for k,n in names.items():
    t=sum(A[k].values()) or 1
    print(' Census',k,n,'rural people %d'%t)
    for s,v in sorted(A[k].items(),key=lambda x:-x[1])[:5]:
        if v>0: print('   seat %d %s: %.0f%%'%(s,seatname.get(s,''),100*v/t))
