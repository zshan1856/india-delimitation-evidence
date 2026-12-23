# Madhya Pradesh (23) – seat estimates (DRAFT, not released)
People, urban share, SC, ST, religion and mother tongue for each assembly seat on the DataMeet outlines, from Census 2011. Method as Bihar (`states/10/README.md`): `core/estimate_seats.py`, SHRUG 2011 village polygons joined to Census village and town counts, split across seats by area overlap; each village takes its sub-district's rural religion mix (C-01) and mother tongue (C-16), towns take their own mother-tongue table and the district urban religion mix.
Files: `seat_estimates_census2011_on_datameet_map.csv`, `seat_languages_census2011_on_datameet_map.csv`, `TEST_outline_shift_5km.csv`.
- Seats in the outline file: 226 of 230. People placed: 99.72% of the Census 2011 state total. State shares of SC, ST, Hindu, Muslim and Christian from the seats reproduce the Census within about 0.2 points.
- District-mix fallback test (upper bound on the within-sub-district religion error): Muslim median 0.9, p90 3.9; Hindu median 1.3, p90 5.1 points.
- Outline-shift test (5 km): Muslim median 0.7, p90 3.1; Hindu median 0.9, p90 4.1; SC median 1.1, p90 2.3 points.
- Working ranges, placeholders not confidence intervals: about ±10 on religion shares, about ±10 on SC and ST shares (the larger of the two tests, rounded up to 5).
- Not yet checked: seat-by-seat match with the 2008 Delimitation Order. Lok Sabha seat and SC/ST counts match (docs/ORDER_CHECKS.md).
- Seats 205 to 208 have no shape in the outline file (226 of 230 seats), so their people sit inside neighbouring seats' estimates; treat Madhya Pradesh seat figures near the gaps as unreliable.
