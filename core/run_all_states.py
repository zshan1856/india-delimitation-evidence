"""Re-estimate every state's seats (people, SC, ST, religion, mother tongue) from the DataMeet outlines (plus patches) and write states/<code>/.
Usage: run_all_states.py [CODE ...]    (run from the repo root; env CENSUS_DIR, SHRUG, DM_AC; TOWN_GRID_DIR switches on the 1 km grid town split,
docs/TOWN_GRID_TEST.md). Andhra Pradesh and Telangana are run once as the undivided state and split; Chennai's 16 seats are then set to the exact ward counts."""
import os, sys, json, glob, subprocess, shutil
WORK = 'work'; os.makedirs(WORK, exist_ok=True)   # scratch outputs (gitignored)
R = os.getcwd(); DM = {'10': 'BIHAR', '24': 'GUJARAT', '27': 'MAHARASHTRA', '29': 'KARNATAKA', '32': 'KERALA'}
cfg = {}
for f in sorted(glob.glob('states/*/config.json')):
    c = json.load(open(f)); cfg[c['state_code']] = c
want = sys.argv[1:] or [c for c in cfg if c != '36']
env = dict(os.environ, REPO=R)
if 'TOWN_GRID_DIR' not in env and os.path.isdir('inputs/grid'): env['TOWN_GRID_DIR'] = os.path.abspath('inputs/grid')   # the 1 km grid is the default town split when its files are present
NO_GRID = {'14', '15'}   # Manipur (Imphal) and Mizoram (Aizawl): seats are tiny against 1 km cells and the grid made the seat sizes less even (docs/TOWN_GRID_TEST.md); they keep the area split
def run(code, name, outdir, base='seat_estimates_census2011_on_datameet_map'):
    e = dict(env)
    if code in NO_GRID: e.pop('TOWN_GRID_DIR', None)
    if cfg[code].get('pool_all_towns'): e['TOWN_POOL'] = 'all'; e['TOWN_GRID_N'] = '200'   # Delhi: all towns as one pool, split by the grid
    if cfg[code].get('outline_file'): e['DM_AC'] = os.path.join(R, cfg[code]['outline_file'])
    tmp = f'{WORK}/run_all_{code}.csv'; e['DIST_OUT'] = f'{WORK}/run_all_{code}_districts.csv'
    r = subprocess.run(['python3', '-I', 'core/estimate_seats.py', code, name, tmp], env=e, capture_output=True, text=True)
    print(code, cfg[code]['name'], r.stdout.strip().splitlines()[-1][:150] if r.stdout.strip() else r.stderr[-300:], flush=True)
    return tmp, tmp.replace('.csv', '_languages.csv')
for code in want:
    if code == '28':
        a, b = run('28', 'ANDHRA PRADESH', None)
        subprocess.run(['python3', '-I', 'core/split_andhra_telangana.py', a, b], env=env, check=True)
        for c in ('28', '36'): shutil.copy(f'{WORK}/run_all_28_districts.csv', f'states/{c}/seat_districts_census2011.csv')   # undivided district codes; seats pick their own rows
        continue
    name = cfg[code].get('datameet_name') or DM[code]
    a, b = run(code, name, None)
    shutil.copy(f'{WORK}/run_all_{code}_districts.csv', f'states/{code}/seat_districts_census2011.csv'); shutil.copy(a, f'states/{code}/seat_estimates_census2011_on_datameet_map.csv'); shutil.copy(b, f'states/{code}/seat_languages_census2011_on_datameet_map.csv')
    if cfg[code].get('apportion_pairs'): subprocess.run(['python3', '-I', 'core/apply_pair_apportionment.py', code], check=True)
    if code == '33': subprocess.run(['python3', '-I', 'core/apply_exact_city_counts.py', 'states/33/seat_estimates_census2011_on_datameet_map.csv', 'states/33/chennai_city_seats_from_wards_2011.csv'], check=True)
