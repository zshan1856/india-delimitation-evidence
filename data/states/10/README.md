# Bihar (10) – first seat estimates (DRAFT, not released)
`seat_estimates_census2011_on_datameet_map.csv`: Census 2011 people placed on the 243 seat outlines in the DataMeet file, by `core/estimate_seats.py`.

Method: SHRUG village polygons carry Census village counts (population, SC, ST) and their sub-district's rural religion mix; town polygons carry town counts and their district's urban mix; people are split by area overlap.

Checks passed: 104,070,043 of 104,099,452 people placed (99.97%); state-weighted shares reproduce Census (Muslim 16.9, Hindu 82.7, SC 15.9, ST 1.3).

Known limits (do not publish numbers without these):
- No error range has been measured for Bihar. The Assam village-join test gave about ±9 points; treat that as a placeholder until a Bihar test is run.
- Towns use the district urban mix (town-level religion not in the downloaded files).
- The outline file is DataMeet's scrape of the ECI site; the 2008 order has not yet been checked against it for Bihar.
- 2011 people on the current map. Seat population differences here reflect 2011 counts, not the 2001 counts the 2008 order used.
- Mother tongue (C-16) not yet included.
