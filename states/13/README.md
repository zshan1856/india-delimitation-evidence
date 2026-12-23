# Nagaland (13) – seat estimates (DRAFT, not released)
People, urban share, SC, ST, religion and mother tongue for each assembly seat on the DataMeet outlines, from Census 2011. Method as Bihar (`states/10/README.md`): `core/estimate_seats.py`, SHRUG 2011 village polygons joined to Census village and town counts, split across seats by area overlap; each village takes its sub-district's rural religion mix (C-01) and mother tongue (C-16), towns take their own mother-tongue table and the district urban religion mix.
Files: `seat_estimates_census2011_on_datameet_map.csv`, `seat_languages_census2011_on_datameet_map.csv`, `TEST_outline_shift_5km.csv`.
- The 2008 order did not cover Nagaland; the pre-2008 maps are still in force. Delimitation is pending.
- Seats: 60 of 60. People placed: 100.0% of the Census 2011 state total. State shares from the seats: SC 0.0%, ST 86.5%, Hindu 8.8%, Muslim 2.5%, Christian 87.9%.
- District-mix fallback test (upper bound on the within-sub-district religion error): Muslim median 0.5, p90 2.3; Hindu median 1.4, p90 7.8 points.
- Outline-shift test (5 km): Muslim median 0.6, p90 1.9; Hindu median 2.2, p90 6.9; SC median 0.0, p90 0.0; ST median 3.9, p90 16.4 points.
- Working ranges, placeholders not confidence intervals: about ±10 on religion shares, about ±20 on SC and ST shares (the larger of the tests, rounded up to 5; capped at 50).
- Maps from before the 2008 order, still in force (the 2008 order did not cover this state).
- Not yet checked: seat-by-seat match with the order. Lok Sabha seat and SC/ST counts match (docs/ORDER_CHECKS.md).
