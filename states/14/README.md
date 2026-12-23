# Manipur (14) – seat estimates (DRAFT, not released)
People, urban share, SC, ST, religion and mother tongue for each assembly seat on the DataMeet outlines, from Census 2011. Method as Bihar (`states/10/README.md`): `core/estimate_seats.py`, SHRUG 2011 village polygons joined to Census village and town counts, split across seats by area overlap; each village takes its sub-district's rural religion mix (C-01) and mother tongue (C-16), towns take their own mother-tongue table and the district urban religion mix.
Files: `seat_estimates_census2011_on_datameet_map.csv`, `seat_languages_census2011_on_datameet_map.csv`, `TEST_outline_shift_5km.csv`.
- The 2008 order did not cover Manipur; the pre-2008 maps are still in force. Delimitation is pending.
- Seats: 60 of 60. People placed: 99.4% of the Census 2011 state total. State shares from the seats: SC 3.4%, ST 41.1%, Hindu 41.2%, Muslim 8.4%, Christian 41.5%.
- District-mix fallback test (upper bound on the within-sub-district religion error): Muslim median 0.7, p90 23.4; Hindu median 6.1, p90 21.7 points.
- Outline-shift test (5 km): Muslim median 5.8, p90 19.8; Hindu median 13.4, p90 41.4; SC median 2.1, p90 28.2; ST median 14.4, p90 58.4 points.
- Working ranges, placeholders not confidence intervals: about ±45 on religion shares, about ±50 on SC and ST shares (the larger of the tests, rounded up to 5; capped at 50).
- Outer Manipur's ST tag is missing from the seat name in the outline file; the official count (1 ST Lok Sabha seat) is matched by hand.
- Maps from before the 2008 order, still in force (the 2008 order did not cover this state).
- Imphal valley seats are unreliable: they are tiny (Khetrigao is 14 km2) and the Imphal town shape is spread evenly over them, so Khetrigao (about 1,900 people) and Thongju (about 2,100) come out far too small and Patsoi (about 259,000) too large. The explorer shows its size caution on them. The state total is right.
- Not yet checked: seat-by-seat match with the order. Lok Sabha seat and SC/ST counts match (docs/ORDER_CHECKS.md).
