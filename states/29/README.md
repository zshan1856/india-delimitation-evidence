# Karnataka (29) – first seat estimates (DRAFT, not released)
Same method as Bihar (see `states/10/README.md`): `core/estimate_seats.py`, SHRUG village polygons plus Census 2011 village and town counts, sub-district rural religion mix and mother tongue, town-level mother tongue, district urban religion mix for towns.
Files: `seat_estimates_census2011_on_datameet_map.csv` (people, urban, SC, ST, religion shares) and `seat_languages_census2011_on_datameet_map.csv` (mother-tongue shares).
- Error tests (Karnataka): the district-mix fallback misses by a weighted median of 1.7 (Muslim) and 2.1 (Hindu), p90 5.0 and 5.9. Moving outlines 5 km changes shares by a median 1.7 (Muslim), 1.4 (SC), p90 6.6 and 4.9. Working range, placeholder: about ±8 on religion shares, about ±5 on SC and ST.
(`core/test_district_fallback.py`, `core/test_outline_shift.py`, `TEST_outline_shift_5km.csv`.) Placeholders until a seat-level check exists.
