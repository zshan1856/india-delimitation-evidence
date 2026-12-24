"""Exact unit lists from the order text (replaces the web-fetch summaries).
For each seat in a state's Table A (core/order_text.py), find the Census 2011 sub-districts whose names appear in the seat's
text, looking only inside the seat's district (from the "N - DISTRICT : NAME" heading) and any other district named in the text.
Names are matched as whole phrases after lower-casing, so renamed or newly created Census units are not found.
Usage: build_order_units.py STATE_CODE SCHEDULE_NAME_START OUT.txt   -> lines seat|CensusName1;CensusName2
       also writes OUT.txt.report: names in the old list that the seat's text does not contain (when OLD=path is set)."""
import sys,os,re,csv,difflib,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import order_text as ot
code,sched,out=sys.argv[1:4]
FUZZY=os.environ.get('FUZZY')=='1'   # also accept near-spellings (ratio >= 0.86) of Census names
RE=os.environ.get('REPO',os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
flat=lambda s:' '+re.sub(r'\s+',' ',re.sub(r'[^a-z]',' ',s.lower())).strip()+' '
SD={};DS={}
for r in csv.reader(open(RE+'/data/census2011/c01_religion_2011_subdistrict.csv')):
    if r[0]!=code or r[4]!='Rural': continue
    nm=re.sub(r'^(Sub-District|District)\s*-\s*','',r[3])
    if r[2]=='00000': DS[r[1]]=nm
    else: SD[(r[1],r[2])]=re.sub(r'\(.*?\)','',nm).strip()
sl=ot.state_slice(sched); a=ot.tableA(sl); segs=ot.segment(a)
heads=[(m.start(),m.group(1).strip()) for m in re.finditer(r'DISTRICT\s*:\s*([A-Za-z][A-Za-z &\.\-\(\)]+)',a,re.I)]
dflat={d:flat(n) for d,n in DS.items()}
def census_district(h):
    f=flat(h).strip(); best=difflib.get_close_matches(f,[v.strip() for v in dflat.values()],1,0.75)
    return [d for d,v in dflat.items() if best and v.strip()==best[0]]
pos={n:a.find(t) for n,t in segs.items()}
res={}
for n,tx in segs.items():
    h=[x for x in heads if x[0]<=pos[n]]
    ds=set(census_district(h[-1][1])) if h else set()
    ft=flat(tx)
    for d,v in dflat.items():
        if v.strip() and v in ft: ds.add(d)
    found=[]
    for (d,sd),nm in SD.items():
        if d in ds:
            f=flat(nm)
            if len(f.strip())>=3 and f in ft: found.append(nm)
            elif FUZZY and len(f.strip())>=5:
                k=len(f.split()); W=ft.split()
                if any(difflib.SequenceMatcher(None,f.strip(),' '.join(W[i:i+k])).ratio()>=0.86 for i in range(len(W)-k+1)): found.append(nm)
    res[n]=found
with open(out,'w') as f:
    for n in sorted(res): f.write('%d|%s\n'%(n,';'.join(sorted(set(res[n])))))
print(code,sched,'seats',len(res),'seats with no Census unit found',[n for n,v in res.items() if not v][:40])
old=os.environ.get('OLD')
if old:
    miss=collections.Counter(); tot=0
    with open(out+'.report','w') as rp:
        for l in open(old):
            n,u=l.strip().split('|'); n=int(n)
            if n not in segs: continue
            ft=flat(segs[n])
            for x in u.split(';'):
                if x and flat(x) not in ft: rp.write('%d|%s\n'%(n,x)); miss[n]+=1
            tot+=len([x for x in u.split(';') if x])
    print('  old-list names not found in the seat text:',sum(miss.values()),'of',tot)
