# Bihar (10) – first seat estimates (DRAFT, not released)
`seat_estimates_census2011_on_datameet_map.csv`: Census 2011 people placed on the 243 seat outlines in the DataMeet file, by `core/estimate_seats.py`.

Method: SHRUG village polygons carry Census village counts (population, SC, ST) and their sub-district's rural religion mix; town polygons carry town counts and their district's urban mix; people are split by area overlap.

Files: `seat_estimates_...csv` and `seat_languages_...csv` (mother-tongue shares; state-weighted Bhojpuri 24.9, Hindi 25.5, Maithili 12.4, Magahi 10.9, Urdu 8.4 match Census).

Checks passed: 104,070,043 of 104,099,452 people placed (99.97%); state-weighted shares reproduce Census (Muslim 16.9, Hindu 82.7, SC 15.9, ST 1.3).

Known limits (do not publish numbers without these):
- Error tests for Bihar (see `core/test_district_fallback.py`, `TEST_outline_shift_5km.csv`):
  - Giving a sub-district the mix of the rest of its district misses by a population-weighted median of 4.1 points (Muslim) and 4.0 (Hindu), 90th percentile 12.4 and 12.6. This is an upper bound on the within-sub-district error, since the real mix inside a sub-district is probably less uneven than between sub-districts.
  - Moving the outlines 5 km in four directions changes a seat's shares by a median 2.2 points (Muslim), 1.5 (SC), 90th percentile 6.4 and 4.1. The largest changes (up to about 18) are mostly seats near the state edge, where shifted outlines lose villages; read those with care.
  - Working range for Bihar until a seat-level test exists: about ±10 points on religion shares (about ±5 on SC and ST, whose counts are exact at village level). Placeholder, not a confidence interval.
- Towns use the district urban mix (town-level religion not in the downloaded files).
- The outline file is DataMeet's scrape of the ECI site; the 2008 order has not yet been checked against it for Bihar.
- 2011 people on the current map. Seat population differences here reflect 2011 counts, not the 2001 counts the 2008 order used.
- Mother tongue is applied (rural: sub-district mix; towns: their own town table). Maithili, Bhojpuri and Magahi sit inside the Hindi group in the Census, so the layer uses the mother-tongue rows.
