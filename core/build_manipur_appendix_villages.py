"""Manipur: add the village lists of the order's Appendix to the seats they are 'included in'.
Usage: build_manipur_appendix_villages.py IN_LISTS.txt OUT.txt   (env REPO)
Seat 60's table text runs on into the Appendix; the part after 'APPENDIX' is cut off and every appendix
block headed '... included in NN-Name constituency' gives its village names to seat NN."""
import sys,re,os
sys.path.insert(0,os.path.join(os.environ.get('REPO','.'),'core'))
import order_text as o
inp,out=sys.argv[1:3]
g=o.segment(o.tableA(o.state_slice('MANIPUR')))
i=g[60].find('APPENDIX'); app=g[60][i:]
app=re.sub(r'[ \t]+',' ',app)
blocks=re.split(r'\n\s*\(\d+\)\s*\n',app)[1:]
extra={}
for b in blocks:
    m=re.search(r'included\s+in\s+(\d+)\s*[—\-–]',b)
    if not m: continue
    seat=m.group(1)
    body=b[m.end():]; body=re.sub(r'^[^\n]*\n','',body,count=1) if False else body
    body=re.sub(r'constituency\.?','',body,flags=re.I)
    toks=re.split(r'\b\d[\d/]*[A-Z]?\s*[—\-–]?\s*|\([a-zA-Z]\)|\(T\)|\n',body)
    for t in toks:
        t=re.sub(r'[^A-Za-z \-]',' ',t).strip()
        if 2<len(t)<30: extra.setdefault(seat,[]).append(t)
rows={}
for l in open(inp):
    s,u=l.strip().split('|',1)
    if s=='60': u=';'.join(x for x in u.split(';'))[:200]
    rows[s]=u.split(';')
if '60' in rows: rows['60']=rows['60'][:6]
for s,v in extra.items(): rows.setdefault(s,[]).extend(v)
with open(out,'w') as f:
    for s in sorted(rows,key=int): f.write(f"{s}|{';'.join(rows[s])}\n")
print('appendix names for seats',sorted(extra,key=int))
