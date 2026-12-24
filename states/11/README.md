# Sikkim (11) – seat estimates (DRAFT, not released)
People, urban share, SC, ST, religion and mother tongue for each assembly seat on the DataMeet outlines, from Census 2011. Method as Bihar (`states/10/README.md`): `core/estimate_seats.py`, SHRUG 2011 village polygons joined to Census village and town counts, split across seats by area overlap; each village takes its sub-district's rural religion mix (C-01) and mother tongue (C-16), towns take their own mother-tongue table and the district urban religion mix.
Files: `seat_estimates_census2011_on_datameet_map.csv`, `seat_languages_census2011_on_datameet_map.csv`, `TEST_outline_shift_5km.csv`.
- Seats in the outline file: 31 of 32. People placed: 98.32% of the Census 2011 state total. State shares of SC, ST, Hindu, Muslim and Christian from the seats reproduce the Census within about 0.2 points.
- District-mix fallback test (upper bound on the within-sub-district religion error): Muslim median 0.2, p90 0.4; Hindu median 3.7, p90 10.9 points.
- Outline-shift test (5 km): Muslim median 1.3, p90 2.4; Hindu median 3.0, p90 10.7; SC median 2.6, p90 3.9 points.
- Working ranges, placeholders not confidence intervals: about ±15 on religion shares, about ±40 on SC and ST shares (the larger of the two tests, rounded up to 5).
- Not yet checked: seat-by-seat match with the 2008 Delimitation Order. Lok Sabha seat and SC/ST counts match (docs/ORDER_CHECKS.md).
- The outline file has 31 of 32 seats. The missing one, 32 Sangha, is reserved for the Sangha (monastic) community and has no territory under the 2008 order, so there is nothing to draw: its people are counted in the territorial seats. Susewind's 2014 layer draws a Sangha polygon in north Sikkim, which we did not use because it would double-count people.
