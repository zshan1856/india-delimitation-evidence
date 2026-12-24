"""Add the indicator layer (core/build_indicators.py) to the explorer's data files: per-seat indicators, a state summary, group concentration tables
and district seat counts. Run after build_site_data.py and add_pcs_to_site.py.  Usage: add_indicators_to_site.py  (from the repo root)"""
import csv,json,glob,os
def num(x):
    try: return float(x)
    except (TypeError,ValueError): return None
pcs={}
if os.path.exists('data/pc_2008/indicators_pc.csv'):
    for r in csv.DictReader(open('data/pc_2008/indicators_pc.csv')): pcs[(r['state'],int(r['pc']))]=num(r['size_dev_pct_from_state_mean'])
for f in sorted(glob.glob('site/data/[0-9]*.json')):
    code=os.path.basename(f)[:2]; sd=f'states/{code}'
    if not os.path.exists(sd+'/indicators_seats.csv'): continue
    D=json.load(open(f)); I={int(r['seat']):r for r in csv.DictReader(open(sd+'/indicators_seats.csv'))}
    n=0
    for s in D['seats']:
        r=I.get(s['n'])
        if not r: continue
        sig=[x for x in r['signals'].split(';') if x]
        s['devabs']=None if num(r['size_dev_pct_from_state_mean']) is None else round(abs(num(r['size_dev_pct_from_state_mean'])),1)
        s['indent']=None if num(r['hull_fill']) is None else round(100*(1-num(r['hull_fill'])))
        s['nsig']=len(sig)
        s['ind']={'dev':num(r['size_dev_pct_from_state_mean']),'rel':int(r['size_reliable']),'area':num(r['area_km2']),'hull':num(r['hull_fill']),'hullp':num(r['hull_fill_percentile']),
                  'touch':int(r['touching_seats'] or 0),'nbr':num(r['people_vs_neighbour_mean']),'dist':r['main_district'],'distp':num(r['main_district_pct']),'nd':int(r['districts_with_10pct'] or 0),
                  'scr':int(r['sc_rank']) if r['sc_rank'] else None,'str':int(r['st_rank']) if r['st_rank'] else None,'sig':sig}
        n+=1
    st={r['key']:r['value'] for r in csv.DictReader(open(sd+'/indicators_state.csv'))}
    D['ind']={'state':st,'groups':[r for r in csv.DictReader(open(sd+'/indicators_groups.csv'))],
              'districts':[r for r in csv.DictReader(open(sd+'/indicators_districts.csv'))] if os.path.exists(sd+'/indicators_districts.csv') else []}
    D['ind']['groups']=[g for g in D['ind']['groups'] if g['scope']=='state' or g['group'] in ('Scheduled Caste','Scheduled Tribe') or True]
    for c in D.get('pcs',[]):
        v=pcs.get((D['name'],c['pc']))
        if v is not None: c['dev']=v
    json.dump(D,open(f,'w'),ensure_ascii=False,separators=(',',':'))
    print(code,D['name'],n,'seats with indicators,',len(D['ind']['groups']),'group rows,',len(D['ind']['districts']),'districts')
