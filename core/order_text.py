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
    m=re.search(r'\n\s*(PART|TABLE)\s*[-–]?\s*B\b[^\n]*\n?[^\n]*PARLIAMENTARY CONSTITUENCIES',sl)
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


def tableB(sl,npcs=None):
    """Parliamentary constituencies of a state from Table B of the order:
    {pc_no: (name, reservation, [(assembly seat number, following name text), ...])}.
    PC lines start in the left margin with the PC number (sequential from 1)."""
    m=re.search(r'\n\s*(PART|TABLE)\s*[-–]?\s*B\b[^\n]*\n?[^\n]*PARLIAMENTARY CONSTITUENCIES',sl)
    if not m: return {}
    b=sl[m.start():].replace('\f','\n')
    nxt=re.search(r'\n\s*(PART|TABLE)\s*[-–]?\s*C\b',b)
    if nxt: b=b[:nxt.start()]
    nt=re.search(r'\n\s*NOTE\s*[:\-.]',b)
    if nt: b=b[:nt.start()]
    lines=b.split('\n'); starts=[]; want=1
    for i,l in enumerate(lines):
        mm=re.match(r'^[ \t]{0,5}0?(\d{1,2})\s*[-–.]?\s*(?:[A-Za-z(]|$|[-–.]\s{3,}\d)',l)
        if mm and int(mm.group(1))==want and (npcs is None or want<=npcs) and not re.match(r'^\s*Sl',l) and len(l.strip())>=2: starts.append(i); want+=1
    TOK=r'(?<![\d])0?(\d{1,3})(?!\s*(?:st|nd|rd|th)\b)\s*[-–—.,]*\s*(?:\((?:SC|ST)\)\s*)?([A-Za-z][A-Za-z .\-]{0,30})'
    out={}
    for j,i in enumerate(starts):
        end=starts[j+1] if j+1<len(starts) else len(lines)
        t=re.sub(r'\s+',' ',' '.join(lines[i:end])).strip()
        head=re.sub(r'^0?\d+\s*[-–.]?\s*','',t,count=1)
        toks=[(int(a),nm.strip()) for a,nm in re.findall(TOK,head)]
        mm=re.search(r'(?<![\d])0?\d{1,3}\s*[-–—.,]*\s*(?:\((?:SC|ST)\)\s*)?[A-Za-z]',head)
        nm=head[:mm.start()].strip(' -–.,') if mm else head
        first=' '.join(re.split(r'\s+0?\d{1,3}\s*[-–—.]?\s*[A-Za-z]',re.split(r'\s{2,}',l.strip())[0])[0] for l in lines[i:end] if l.strip() and len(l)-len(l.lstrip())<=5)
        res='SC' if re.search(r'\(\s*SC\s*\)',first+' '+nm) else 'ST' if re.search(r'\(\s*ST\s*\)',first+' '+nm) else ''
        nm=re.sub(r'\(\s*(SC|ST)\s*\)','',nm).strip()
        out[j+1]=(nm,res,toks,head)
    return out
