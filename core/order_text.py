"""Read the consolidated 2008 delimitation order (ECI PDF in data/order_2008/) as text and split each state's Table A into seats.
state_slice(name) -> the schedule text, tableA(slice) -> assembly part only, segment(text) -> {seat number: text}."""
import re,json,sys
import os,subprocess
RE=os.environ.get('REPO',os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PDF=RE+'/data/order_2008/DelimitationOrder2008_consolidated_ECI.pdf'
t=subprocess.run(['pdftotext','-layout',PDF,'-'],capture_output=True,text=True).stdout.replace('\f','\n')   # needs poppler-utils
SCH=[(m.start(),re.sub(r'\s+',' ',m.group(2)).strip()) for m in re.finditer(r'SCHEDULE\s*[-–]\s*([IVXL]+)\s*\n\s*([A-Z][A-Z &]+)',t)]
SCH=[(a,n) for a,n in SCH if a>10000]
def state_slice(name):
    for i,(a,n) in enumerate(SCH):
        if n.startswith(name): return t[a:(SCH[i+1][0] if i+1<len(SCH) else len(t))]
def tableA(sl):
    m=re.search(r'\n\s*(PART|TABLE)\s*[-–]?\s*B\b[^\n]*PARLIAMENTARY',sl)
    return sl[:m.start()] if m else sl
def segment(a):
    # seats numbered 1.. in order; the marker is the number at line start followed by a name
    pos=[];n=1;i=0
    while True:
        m=re.compile(r'(?m)^[ \t]{0,8}0?%d(?:[ \t]*[-–\.][ \t]*|[ \t]{2,})[A-Za-z]'%n).search(a,i) or re.compile(r'(?m)^[ \t]{0,8}%d[ \t]+[A-Za-z]{3}'%n).search(a,i) or re.compile(r'(?m)^[ \t]{0,8}%d\.(?:[ \t]|$)'%n).search(a,i)
        if not m: break
        pos.append((n,m.start())); i=m.end(); n+=1
    segs={}
    for k,(n,p) in enumerate(pos):
        e=pos[k+1][1] if k+1<len(pos) else len(a)
        segs[n]=a[p:e]
    return segs
def district_of(a,pos):
    ds=[(m.start(),m.group(1).strip()) for m in re.finditer(r'DISTRICT\s*:\s*([A-Z][A-Z &\.\-\(\)]+)',a)]
    return ds
if __name__=='__main__':   # self-test: number of seats found per state
    for nm,exp in (('BIHAR',243),('KARNATAKA',224),('KERALA',140),('MADHYA',230),('MAHARASHTRA',288),('GUJARAT',182),('TAMIL',234),('UTTAR PRADE',403),('WEST',294),('RAJASTHAN',200),('ORISS',147)):
        sl=state_slice(nm); a=tableA(sl); s=segment(a); print(nm,len(s),exp)
