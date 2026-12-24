"""Lok Sabha (parliamentary constituency) estimates, 2008 order: sums of the assembly-seat estimates that Table B of the order puts in each PC.
Usage: build_pc_estimates.py OUT_ALL.csv    (run from the repo root; reads states/*/seat_estimates_*.csv, seat_languages_*.csv, order text)
PC membership comes from Table B of the order (core/order_text.py). Typos in the order's seat numbers are repaired by seat name
(see REPAIRS in the log). Counts are rebuilt from each seat's percentages and people (rounding error under 0.01%).
A PC is flagged when some of its assembly seats have no estimate (Gujarat's ward-built city seats carry people, SC and ST only;
Sikkim 32 (the Sangha seat, which has no territory) has no outline) or when the seats come from more than one state folder."""
import sys,os,re,csv,glob,difflib,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import order_text as ot
N={'ANDHRA':(28,'Andhra Pradesh / Telangana',294,42),'ARUNACHAL':(12,'Arunachal Pradesh',60,2),'BIHAR':(10,'Bihar',243,40),'CHHATTISGARH':(22,'Chhattisgarh',90,11),'GOA':(30,'Goa',40,2),'GUJARAT':(24,'Gujarat',182,26),'HARYANA':(6,'Haryana',90,10),'HIMACHAL':(2,'Himachal Pradesh',68,4),'JHARKHAND':(20,'Jharkhand',81,14),'KARNATAKA':(29,'Karnataka',224,28),'KERALA':(32,'Kerala',140,20),'MADHYA':(23,'Madhya Pradesh',230,29),'MAHARASHTRA':(27,'Maharashtra',288,48),'MANIPUR':(14,'Manipur',60,2),'MEGHALAYA':(17,'Meghalaya',60,2),'MIZORAM':(15,'Mizoram',40,1),'NAGALAND':(13,'Nagaland',60,1),'ORISS':(21,'Odisha',147,21),'PUNJAB':(3,'Punjab',117,13),'RAJASTHAN':(8,'Rajasthan',200,25),'SIKKIM':(11,'Sikkim',32,1),'TAMIL':(33,'Tamil Nadu',234,39),'TRIPURA':(16,'Tripura',60,2),'UTTAR PRADE':(9,'Uttar Pradesh',403,80),'UTTARAKHAND':(5,'Uttarakhand',70,5),'WEST':(19,'West Bengal',294,42),'NCT':(7,'Delhi',70,7),'PUDUCHE':(34,'Puducherry',30,1)}
norm=lambda s:re.sub(r'[^a-z]','',s.lower())
def seat_names(code):
    d={}
    for r in csv.DictReader(open('states/%02d/order_seats_2008.csv'%code)): d[int(r['seat'])]=norm(r['name'])
    return d
def load(code):
    E={};L={}
    for f in glob.glob('states/%02d/seat_estimates_*.csv'%code):
        for r in csv.DictReader(open(f)): E[int(r['seat'])]=r
    for f in glob.glob('states/%02d/seat_languages_*.csv'%code):
        for r in csv.DictReader(open(f)): L[int(r['seat'])]=r
    return E,L
def city(code):
    c={}
    f='states/%02d/city_seats_from_wards_2011.csv'%code
    if os.path.exists(f):
        for r in csv.DictReader(open(f)): c[int(r['seat'])]=r
    return c
rows=[];langrows=[];log=[]
G=['hindu','muslim','christian','other']
for key,(code,sname,nseat,npc) in N.items():
    names=seat_names(code if code!=28 else 28)
    if code==28: names.update(seat_names(36))
    B=ot.tableB(ot.state_slice(key),npc)
    if npc==1 or not B:
        B={1:(sname.split(' /')[0],'ST' if key in('MIZORAM',) else '',[(a,'') for a in range(1,nseat+1)],'')}
    # a number that appears twice: keep the occurrence whose following name fits the seat name (drops stray numbers in notes)
    occ=collections.defaultdict(list)
    for k,v in B.items():
        for idx,(a,nm) in enumerate(v[2]): occ[a].append((difflib.SequenceMatcher(None,norm(nm),names.get(a,'')).ratio(),k,idx))
    drop=collections.defaultdict(set); dropped=[]
    for a,lst in occ.items():
        if len(lst)>1:
            lst.sort(reverse=True)
            for sc_,k,idx in lst[1:]: drop[k].add(idx); dropped.append((k,a,B[k][2][idx][1])); log.append('%s PC %d: stray number %d ignored'%(sname,k,a))
    for k in list(B):
        nm,r,toks,raw=B[k]; B[k]=(nm,r,[t for i,t in enumerate(toks) if i not in drop[k]],raw)
    # repair seat numbers by name
    cnt=collections.Counter(a for v in B.values() for a,_ in v[2]); lo=set(range(1,nseat+1))
    missing=sorted(lo-set(cnt)); bad=[a for a,c in cnt.items() if c>1 or a not in lo]
    repl={}
    for k,v in B.items():
        for idx,(a,nm) in enumerate(v[2]):
            if (cnt[a]>1 or a not in lo) and missing:
                best=max(missing,key=lambda m:difflib.SequenceMatcher(None,norm(nm),names.get(m,'')).ratio())
                if difflib.SequenceMatcher(None,norm(nm),names.get(best,'')).ratio()>=0.6 and norm(nm) and a!=best:
                    repl[(k,idx)]=best
    for (k,idx),new in repl.items():
        nm,r,toks,raw=B[k]; old=toks[idx][0]; toks=list(toks); toks[idx]=(new,toks[idx][1]); B[k]=(nm,r,toks,raw); log.append('%s PC %d: seat %d read as %d (by name)'%(sname,k,old,new)); missing=[m for m in missing if m!=new]
    cnt=collections.Counter(a for v in B.values() for a,_ in v[2])
    still=sorted(lo-set(cnt))
    for m in list(still):
        c=[(difflib.SequenceMatcher(None,norm(nm),names.get(m,'')).ratio(),k,a,nm) for k,a,nm in dropped if norm(nm)]
        if c and max(c)[0]>=0.75:
            r_,k,a,nm=max(c); n_,rs,tk,raw=B[k]; B[k]=(n_,rs,list(tk)+[(m,nm)],raw); log.append('%s PC %d: seat %d read from the number %d (by name)'%(sname,k,m,a)); still.remove(m)
    for m in still:
        hit=[k for k,v in B.items() if names.get(m) and (names[m] in norm(v[0]) or names[m] in norm(v[3]))]
        if hit:
            nm,r,toks,raw=B[hit[0]]; B[hit[0]]=(nm,r,list(toks)+[(m,'')],raw); log.append('%s PC %d: seat %d added (its name sits in the PC heading)'%(sname,hit[0],m))
    cnt=collections.Counter(a for v in B.values() for a,_ in v[2])
    left=sorted(lo-set(cnt)); dups=[a for a,c in cnt.items() if c>1]
    if left or dups: log.append('%s UNRESOLVED: missing %s duplicated %s'%(sname,left,dups))
    E,L=load(code)
    if code==28: E2,L2=load(36); E.update(E2); L.update(L2)
    C=city(code)
    for k in sorted(B):
        nm,res,toks,raw=B[k]; seats=sorted(set(a for a,_ in toks if a in lo))
        ppl=urb=sc=st=0.0; rel={g:0.0 for g in G}; relp=0.0; have=[]; extra=[]
        lang=collections.Counter(); langp=0.0
        for a in seats:
            if a in E:
                r=E[a]; p=float(r['people_est']); have.append(a)
                ppl+=p; urb+=p*float(r['urban_pct'] or 0)/100; sc+=p*float(r['sc_pct'] or 0)/100; st+=p*float(r['st_pct'] or 0)/100
                if r.get('hindu_pct') not in ('',None):
                    relp+=p
                    for g in G: rel[g]+=p*float(r[g+'_pct'] or 0)/100
                if a in L:
                    langp+=p
                    for c,v in L[a].items():
                        if c not in('seat','name') and v not in('',None):
                            try: lang[c]+=p*float(v)/100
                            except ValueError: pass
            elif a in C:
                r=C[a]; p=float(r['people_2011']); have.append(a); extra.append(a)
                ppl+=p; urb+=p; sc+=float(r['sc_2011']); st+=float(r['st_2011'])
        miss=[a for a in seats if a not in have]
        flag=[]
        if miss: flag.append('no estimate for seats '+' '.join(map(str,miss)))
        if extra: flag.append('seats %s are ward-built: no religion or language'%' '.join(map(str,extra)))
        if code==28:
            tg=sum(1 for a in seats if a in load(36)[0]); 
            if 0<tg<len(seats): flag.append('seats in both Andhra Pradesh and Telangana')
        st_name=sname
        if code==28:
            tg=sum(1 for a in seats if a in E2); st_name='Telangana' if tg==len(seats) else 'Andhra Pradesh' if tg==0 else 'Andhra Pradesh / Telangana (mixed)'
        pc=lambda x:round(100*x/ppl,1) if ppl else ''
        rows.append(dict(state=st_name,state_code=code,pc=k,name=nm.title() if nm.isupper() else nm,reserved=res,assembly_seats=len(seats),seats=' '.join(map(str,seats)),people_est=round(ppl),urban_pct=pc(urb),sc_pct=pc(sc),st_pct=pc(st),**{g+'_pct':(round(100*rel[g]/relp,1) if relp else '') for g in G},religion_covers_pct=round(100*relp/ppl) if ppl else '',flags='; '.join(flag)))
        langrows.append((st_name,code,k,nm,lang,langp))
os.makedirs('data/pc_2008',exist_ok=True)
H=list(rows[0].keys())
with open(sys.argv[1],'w',newline='') as f:
    w=csv.DictWriter(f,H); w.writeheader(); w.writerows(rows)
# languages: top six per PC
with open(sys.argv[1].replace('.csv','_languages.csv'),'w',newline='') as f:
    w=csv.writer(f); w.writerow(['state','state_code','pc','name','language_1','pct_1','language_2','pct_2','language_3','pct_3','language_4','pct_4','language_5','pct_5','language_6','pct_6','languages_cover_pct'])
    for s,c,k,nm,lang,lp in langrows:
        tot=sum(r['people_est'] for r in rows if r['state_code']==c and r['pc']==k)
        top=[(l,v) for l,v in lang.most_common() if not l.startswith('all_other')][:6]
        w.writerow([s,c,k,nm]+[x for l,v in top for x in (l,round(100*v/lp,1))]+['']*(12-2*len(top))+[round(100*lp/tot) if tot else ''])
print(len(rows),'PCs')
for l in log: print(' ',l)
