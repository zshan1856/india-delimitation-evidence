"""Andhra Pradesh and Telangana: the 2008 order and the 2011 Census are for the undivided state (Census code 28, 294 seats).
This splits one estimate run into the two states by the district of each seat in the DataMeet outline file.
Telangana = the ten districts Adilabad, Hyderabad, Karimnagar, Khammam, Mahbubnagar, Medak, Nalgonda, Nizamabad, Rangareddi, Warangal (119 seats).
Usage: split_andhra_telangana.py UNDIVIDED_ESTIMATES_CSV UNDIVIDED_LANGUAGES_CSV   (run from repo root)
Caveat: in 2014 seven mandals of Khammam district moved to Andhra Pradesh; seats keep their 2008 numbers and outlines."""
import sys,csv,os,shapefile
TG={'ADILABAD','HYDERABAD','KARIMNAGAR','KHAMMAM','MAHBUBNAGAR','MEDAK','NALGONDA','NIZAMABAD','RANGAREDDI','WARANGAL'}
rd=shapefile.Reader(os.environ.get('DM_AC','/home/claude/dm/m/assembly-constituencies/India_AC')); F=[f[0] for f in rd.fields[1:]]
dist={}
for r in rd.iterRecords():
    a=dict(zip(F,r))
    if a['ST_NAME']=='ANDHRA PRADESH' and a['AC_NO']>0: dist[str(a['AC_NO'])]=a['DIST_NAME']
for src,suf in ((sys.argv[1],'seat_estimates_census2011_on_datameet_map.csv'),(sys.argv[2],'seat_languages_census2011_on_datameet_map.csv')):
    rows=list(csv.reader(open(src))); h=rows[0]
    for code,keep in (('28',lambda d:d not in TG),('36',lambda d:d in TG)):
        os.makedirs(f'states/{code}',exist_ok=True)
        w=csv.writer(open(f'states/{code}/{suf}','w',newline='')); w.writerow(h)
        n=0
        for r in rows[1:]:
            if r[0] in dist and keep(dist[r[0]]): w.writerow(r); n+=1
        print(code,suf[:12],n,'seats')
