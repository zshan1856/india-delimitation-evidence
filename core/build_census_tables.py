"""Turn the Census of India 2011 state files into two compact tables.
  C-01 (religion, .XLS, one file per state)         -> data/census2011/c01_religion_2011_subdistrict.csv
  C-16 (mother tongue, sub-district and town .XLSX) -> data/census2011/c16_mother_tongue_2011.csv.gz
Usage: build_census_tables.py C01_DIR C16_SUBDISTRICT_DIR C16_TOWN_DIR [EARLIER_C16_GZ]
EARLIER_C16_GZ (optional): an earlier table in the same format; its sub-district rows are used for any state whose sub-district file is missing
from C16_SUBDISTRICT_DIR (the 2026-12-24 upload had no Karnataka sub-district file; its rows come from the first upload).
Source: Office of the Registrar General and Census Commissioner, India (Census of India 2011), tables C-01 and C-16.
C-01 stops at sub-district: no town or village religion."""
import sys,os,glob,csv,gzip,re
from multiprocessing import Pool
import xlrd,openpyxl
RE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def num(x):
    try: return int(float(x))
    except: return 0
def c01(fn):
    s=xlrd.open_workbook(fn).sheet_by_index(0); out=[]
    for i in range(s.nrows):
        r=s.row_values(i)
        if len(r)>30 and re.match(r'C01\d\d$',str(r[0]).strip()) and str(r[4]).strip()=='000000':
            out.append([str(r[1]).strip(),str(r[2]).strip(),str(r[3]).strip(),str(r[5]).strip(),str(r[6]).strip()]+[num(r[j]) for j in range(7,34,3)])
    return out
def c16(a):
    fn,level=a; ws=openpyxl.load_workbook(fn,read_only=True).active; out=[]
    for r in ws.iter_rows(min_row=7,values_only=True):
        if not r or r[0] is None or not str(r[0]).startswith('C0116') or r[1] in (None,'00'): continue
        out.append([level,str(r[1]).strip(),str(r[2]).strip(),str(r[3]).strip(),str(r[4]).strip(),str(r[5]).strip(),str(r[6]).strip(),num(r[7]),num(r[10]),num(r[13])])
    return out
if __name__=='__main__':
    d1,d2,d3=sys.argv[1:4]; old=sys.argv[4] if len(sys.argv)>4 else None
    f1=sorted(glob.glob(d1+'/*.XLS')); f2=[(f,'subdistrict') for f in sorted(glob.glob(d2+'/*.XLSX'))]; f3=[(f,'town') for f in sorted(glob.glob(d3+'/*.XLSX'))]
    with Pool(2) as p: A=p.map(c01,f1); B=p.map(c16,f2+f3)
    w=csv.writer(open(RE+'/data/census2011/c01_religion_2011_subdistrict.csv','w',newline=''))
    w.writerow('state,district,subdistrict,name,tru,total,hindu,muslim,christian,sikh,buddhist,jain,other,not_stated'.split(','))
    for x in A: w.writerows(x)
    with gzip.open(RE+'/data/census2011/c16_mother_tongue_2011.csv.gz','wt',newline='') as g:
        w=csv.writer(g); w.writerow('level,state,district,subdistrict_or_town,area,code,mother_tongue,total,rural,urban'.split(','))
        seen=set(); n=0
        have={x[0][1] for x,(f,l) in zip(B,f2+f3) if x and l=='subdistrict'}
        for x in B:
            for r in x:
                k=tuple(r)
                if k not in seen: seen.add(k); w.writerow(r); n+=1
        if old:
            for r in list(csv.reader(gzip.open(old,'rt')))[1:]:
                if r[0]=='subdistrict' and r[1] not in have:
                    r=[c.strip() for c in r]
                    if tuple(r) not in seen: seen.add(tuple(r)); w.writerow(r); n+=1
        print('C-16 rows written',n,'| states with sub-district rows from the new upload',len(have))
    print('C-01 files',len(f1),'rows',sum(map(len,A)),'| C-16 files',len(f2)+len(f3),'rows',sum(map(len,B)))
