"""Check the outline file against official seat counts. Lok Sabha: seats / SC / ST per state (MEA table, March 2009).
Usage: check_reserved_seats.py DM_AC_PATH. Reserved status is read from the seat name tag, which can be truncated or
missing in the file, so a mismatch is a prompt to look, not proof."""
import sys,re,collections,shapefile
OFFICIAL={'BIHAR':(40,6,0),'GUJARAT':(26,2,4),'KARNATAKA':(28,5,2),'KERALA':(20,2,0),'MAHARASHTRA':(48,5,4)}
rd=shapefile.Reader(sys.argv[1]); F=[f[0] for f in rd.fields[1:]]
pc=collections.defaultdict(dict)
for r in rd.iterRecords():
    a=dict(zip(F,r))
    if a['ST_NAME'] in OFFICIAL and a['AC_NO']>0: pc[a['ST_NAME']][a['PC_NO']]=a['PC_NAME'].upper()
for s,(n,sc,st) in OFFICIAL.items():
    d=pc[s]; fsc=sum('(SC)' in v for v in d.values()); fst=sum('(ST)' in v for v in d.values())
    print(s,'file PCs',len(d),'SC',fsc,'ST',fst,'| official',n,sc,st,'| OK' if (len(d),fsc,fst)==(n,sc,st) else '| CHECK')
