"""Check the outline file against official seat counts. Lok Sabha: seats / SC / ST per state (MEA table, March 2009).
Usage: check_reserved_seats.py DM_AC_PATH. Reserved status is read from the seat name tag, which can be truncated or
missing in the file, so a mismatch is a prompt to look, not proof."""
import sys,re,collections,shapefile
OFFICIAL={'BIHAR':(40,6,0),'GUJARAT':(26,2,4),'KARNATAKA':(28,5,2),'KERALA':(20,2,0),'MAHARASHTRA':(48,5,4),
  # wave 2 (same MEA table)
  'UTTAR PRADESH':(80,17,0),'WEST BENGAL':(42,10,2),'TAMIL NADU':(39,7,0),'MADHYA PRADESH':(29,4,6),'RAJASTHAN':(25,4,3),'ORISSA':(21,3,5),'PUNJAB':(13,4,0),'CHHATTISGARH':(11,1,4),'HARYANA':(10,2,0),'DELHI':(7,1,0),'UTTARKHAND':(5,1,0),'HIMACHAL PRADESH':(4,1,0),'MEGHALAYA':(2,0,2),'TRIPURA':(2,0,1),'GOA':(2,0,0),'MIZORAM':(1,0,1),'SIKKIM':(1,0,0),
  # wave 3 (undivided Andhra Pradesh incl. Telangana)
  'ANDHRA PRADESH':(42,7,3),'JHARKHAND':(14,1,5),'ARUNACHAL PRADESH':(2,0,0),'MANIPUR':(2,0,1),'NAGALAND':(1,0,0),'PUDUCHERRY':(1,0,0)}
rd=shapefile.Reader(sys.argv[1]); F=[f[0] for f in rd.fields[1:]]
pc=collections.defaultdict(dict)
for r in rd.iterRecords():
    a=dict(zip(F,r))
    if a['ST_NAME'] in OFFICIAL and a['AC_NO']>0: pc[a['ST_NAME']][a['PC_NO']]=a['PC_NAME'].upper()
for s,(n,sc,st) in OFFICIAL.items():
    d=pc[s]; fsc=sum('(SC' in v for v in d.values()); fst=sum('(ST' in v for v in d.values())  # '(SC' also counts names cut off before the closing bracket
    print(s,'file PCs',len(d),'SC',fsc,'ST',fst,'| official',n,sc,st,'| OK' if (len(d),fsc,fst)==(n,sc,st) else '| CHECK')
