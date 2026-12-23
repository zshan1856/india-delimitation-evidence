# Karnataka (29) – first seat estimates (DRAFT, not released)
Same method as Bihar (see `states/10/README.md`): `core/estimate_seats.py`, SHRUG village polygons plus Census 2011 village and town counts, sub-district rural religion mix and mother tongue, town-level mother tongue, district urban religion mix for towns.
Files: `seat_estimates_census2011_on_datameet_map.csv` (people, urban, SC, ST, religion shares) and `seat_languages_census2011_on_datameet_map.csv` (mother-tongue shares).
No error test run for this state yet. Do not use the Bihar range here without running `core/test_district_fallback.py 29` and a shift test.
