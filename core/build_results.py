"""Builds data/results/results_by_seat.csv: who won each assembly seat, by how much, and turnout, at the last three elections held on the boundaries used here.
Inputs (not stored, checksums in data/INPUTS_SHA256.txt): inputs/electors/tcpd_All_States_AE.csv.gz (TCPD Lok Dhaba archive, to May 2023; Trivedi Centre for Political Data, Ashoka University)
and inputs/electors/inrolls_AE_2023_2026.csv.gz (in-rolls/eci_results, ECI statistical reports, Nov 2023 to May 2026). Winner = position 1. Margin is the winner's lead over the runner-up as a
share of valid votes (the source's Margin_Percentage). Parties only: no candidate names are kept. Seat numbers as in our state files (Andhra Pradesh +119 to the undivided numbering).
Andhra Pradesh and Telangana: only the 2014 and later elections, which use the post-split seat lists. Assam is in its own repository.
Usage (repo root): python3 core/build_results.py   (needs pandas; analysis only)"""
import pandas as pd,os,json,glob
CODE={'Andhra_Pradesh':'28','Telangana':'36','Arunachal_Pradesh':'12','Bihar':'10','Chhattisgarh':'22','Delhi':'07','Goa':'30','Gujarat':'24','Haryana':'06','Himachal_Pradesh':'02',
'Jammu_&_Kashmir':'01','Jharkhand':'20','Karnataka':'29','Kerala':'32','Madhya_Pradesh':'23','Maharashtra':'27','Manipur':'14','Meghalaya':'17','Mizoram':'15','Nagaland':'13','Odisha':'21',
'Puducherry':'34','Punjab':'03','Rajasthan':'08','Sikkim':'11','Tamil_Nadu':'33','Tripura':'16','Uttar_Pradesh':'09','Uttarakhand':'05','West_Bengal':'19'}
a=pd.read_csv('inputs/electors/tcpd_All_States_AE.csv.gz',low_memory=False); a['src']='TCPD Lok Dhaba archive (June 2023)'
b=pd.read_csv('inputs/electors/inrolls_AE_2023_2026.csv.gz',low_memory=False); b['src']='in-rolls/eci_results from ECI statistical reports'
d=pd.concat([b,a]); d=d[(d.Poll_No==0)&d.State_Name.isin(CODE)&(d.Position==1)]   # in-rolls first, so it wins a duplicate
d=d.drop_duplicates(['State_Name','Year','Constituency_No']); d['code']=d.State_Name.map(CODE)
for c in ('Year','month','DelimID','Constituency_No'): d[c]=pd.to_numeric(d[c],errors='coerce')
keep=[]
for st,g in d.groupby('State_Name'):
    if st in('Andhra_Pradesh','Telangana'): g=g[g.Year>=2014]
    latest=g[g.Year==g.Year.max()].DelimID.mode().iloc[0]
    g=g[g.DelimID==latest]; yrs=sorted(g.Year.unique())[-3:]; keep.append(g[g.Year.isin(yrs)])
d=pd.concat(keep); d.loc[d.State_Name=='Andhra_Pradesh','Constituency_No']+=119
out=d[['code','Constituency_No','Year','month','Party','Margin_Percentage','Margin','Turnout_Percentage','Valid_Votes','Electors','Constituency_Name','src']].rename(columns={'Constituency_No':'seat','Year':'year','Party':'winner_party','Margin_Percentage':'margin_pct','Margin':'margin_votes','Turnout_Percentage':'turnout_pct','Valid_Votes':'valid_votes','Electors':'electors','Constituency_Name':'name_in_source'})
out['seat']=out.seat.astype(int); out['year']=out.year.astype(int); out['month']=out.month.astype('Int64')
for c in ('margin_pct','turnout_pct'): out[c]=pd.to_numeric(out[c],errors='coerce').round(2)
for c in ('margin_votes','valid_votes','electors'): out[c]=pd.to_numeric(out[c],errors='coerce').round().astype('Int64')
out=out.sort_values(['code','seat','year']); os.makedirs('data/results',exist_ok=True); out.to_csv('data/results/results_by_seat.csv',index=False)
# check: seat names against our state files (a low share would mean the numbering is off)
import csv,re
norm=lambda s:re.sub(r'[^a-z]','',re.sub(r'\(.*?\)','',str(s).lower()))[:5]
rows=[]
for code,g in out.groupby('code'):
    f=glob.glob(f'states/{code}/seat_estimates_*.csv')
    if not f: continue
    N={int(r['seat']):norm(r['name']) for r in csv.DictReader(open(f[0]))}
    last=g[g.year==g.year.max()]; m=sum(1 for _,r in last.iterrows() if N.get(r.seat) and norm(r.name_in_source)==N[r.seat]); rows.append((code,int(g.year.max()),len(last),m,round(100*m/len(last))))
print('state, latest year, seats, names matching our seat names (first 5 letters), %'); [print(*r) for r in rows]
