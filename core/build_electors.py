"""Builds data/electors/electors_by_seat.csv: registered electors per assembly seat at the latest election held on the boundaries we use.
Inputs (not stored): inputs/electors/inrolls_AE_2023_2026.csv.gz  (in-rolls/eci_results, ECI statistical reports, Nov 2023 to May 2026)
                     inputs/electors/tcpd_All_States_AE.csv.gz     (TCPD Lok Dhaba archive, to May 2023; Trivedi Centre for Political Data, Ashoka University)
Per state the newest file/year wins. Assam is in its own repository. Needs pandas (analysis only, not part of the rebuild of estimates)."""
import pandas as pd,json,glob,os
CODE={'Andhra_Pradesh':'28','Telangana':'36','Arunachal_Pradesh':'12','Bihar':'10','Chhattisgarh':'22','Delhi':'07','Goa':'30','Gujarat':'24','Haryana':'06','Himachal_Pradesh':'02',
'Jammu_&_Kashmir':'01','Jharkhand':'20','Karnataka':'29','Kerala':'32','Madhya_Pradesh':'23','Maharashtra':'27','Manipur':'14','Meghalaya':'17','Mizoram':'15','Nagaland':'13','Odisha':'21',
'Puducherry':'34','Punjab':'03','Rajasthan':'08','Sikkim':'11','Tamil_Nadu':'33','Tripura':'16','Uttar_Pradesh':'09','Uttarakhand':'05','West_Bengal':'19'}
a=pd.read_csv('inputs/electors/tcpd_All_States_AE.csv.gz',low_memory=False); a['src']='TCPD Lok Dhaba archive (June 2023)'
b=pd.read_csv('inputs/electors/inrolls_AE_2023_2026.csv.gz',low_memory=False); b['src']='in-rolls/eci_results from ECI statistical reports'
d=pd.concat([a,b]); d=d[(d.Poll_No==0)&d.State_Name.isin(CODE)]
d=d.drop_duplicates(['State_Name','Year','Constituency_No'])
latest=d.groupby('State_Name').Year.transform('max'); d=d[d.Year==latest]
# Telangana before 2014 and similar are not relevant: latest year only
d['code']=d.State_Name.map(CODE)
out=d[['code','Constituency_No','Constituency_Name','Year','month','DelimID','Electors','src']].rename(columns={'Constituency_No':'seat','Constituency_Name':'name_in_source'}).sort_values(['code','seat'])
print('missing electors:',out[out.Electors.isna()].groupby('code').size().to_dict()); out=out[out.Electors.notna()].copy(); out['Year']=out.Year.astype(int); out['month']=out.month.astype('Int64'); out['DelimID']=out.DelimID.astype('Int64'); out['seat']=out.seat.astype(int); out.loc[out.code=='28','seat']+=119   # new AP numbers 1-175 are 120-294 in the undivided numbering our files use; out['Electors']=out.Electors.astype(int)
os.makedirs('data/electors',exist_ok=True); out.to_csv('data/electors/electors_by_seat.csv',index=False)
print(out.groupby('code').agg(year=('Year','max'),seats=('seat','size'),electors=('Electors','sum')).to_string())
