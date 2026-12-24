"""Build seat|Village1;Village2 lists from the order text for village-name matching.
Usage: build_order_villages.py SCHEDULE_NAME_START OUT.txt [MIN_SEAT MAX_SEAT]   (env REPO)
Splits each seat's text on commas and 'and', and drops phrases that are not village names
(ward, circle, sub-division, block, district headings). Coarse: the matcher ignores non-matching names."""
import sys,re,os
sys.path.insert(0,os.path.join(os.environ.get('REPO','.'),'core'))
import order_text as o
name,out=sys.argv[1:3]
lo=int(sys.argv[3]) if len(sys.argv)>3 else 0; hi=int(sys.argv[4]) if len(sys.argv)>4 else 9999
seg=o.segment(o.tableA(o.state_slice(name)))
bad=re.compile(r'\b(ward|wards|circle|sub-?division|sub-?divisions|block|blocks|district|town|tehsil|taluk|nos?\.?|part|of|the|in|villages?|village|except|excluding|including|under|police|station|area|areas|constituency)\b',re.I)
with open(out,'w') as f:
    for s in sorted(seg):
        if not lo<=int(s)<=hi: continue
        t=re.sub(r'^\s*0?\d+\s*[-–\.]?\s*[^\n]*?\s{2,}','',seg[s],count=1)
        t=re.sub(r'\s+',' ',seg[s]); t=re.sub(r'^\s*0?\d+\s*[-–\.]?\s*[A-Za-z .\-]*?(\(\s*(?:ST|SC)\s*\))?\s{1}(?=[A-Z])','',t,count=1)
        parts=re.split(r',|;|\band\b|\bof\b|\bin\b',t)
        names=[]
        for p in parts:
            p=bad.sub(' ',p); p=re.sub(r'\(.*?\)|[^A-Za-z \-]',' ',p).strip()
            if 2<len(p)<30: names.append(p)
        if names: f.write(f"{s}|{';'.join(names)}\n")
