# Telangana (36) – seat estimates (DRAFT, not released)
People, urban share, SC, ST, religion and mother tongue for each assembly seat on the DataMeet outlines, from Census 2011. Method as Bihar (`states/10/README.md`): `core/estimate_seats.py`, SHRUG 2011 village polygons joined to Census village and town counts, split across seats by area overlap; each village takes its sub-district's rural religion mix (C-01) and mother tongue (C-16), towns take their own mother-tongue table and the district urban religion mix.
Files: `seat_estimates_census2011_on_datameet_map.csv`, `seat_languages_census2011_on_datameet_map.csv`, `TEST_outline_shift_5km.csv`.
- Census 2011 and the 2008 order are for undivided Andhra Pradesh (code 28, 294 seats). Split into Andhra Pradesh (175) and Telangana (119) by each seat's district in the outline file. Seats keep their 2008 numbers. In 2014 seven mandals of Khammam district moved to Andhra Pradesh; the outlines here do not show that.
- Seats: 119 of 119. People placed: 34.66 million; Census 2011 for undivided Andhra Pradesh is 84.58 million and the two states together place 98.7% of it (the rest sits in town shapes or villages that the outline file does not cover). State shares from the seats: SC 15.4%, ST 9.4%, Hindu 85.2%, Muslim 12.6%, Christian 1.3%.
- District-mix fallback test (upper bound on the within-sub-district religion error): Muslim median 1.4, p90 6.2; Hindu median 1.7, p90 6.6 points.
- Outline-shift test (5 km): Muslim median 1.0, p90 6.2; Hindu median 1.2, p90 6.1; SC median 1.8, p90 4.7; ST median 0.9, p90 3.8 points.
- Working ranges, placeholders not confidence intervals: about ±10 on religion shares, about ±5 on SC and ST shares (the larger of the tests, rounded up to 5; capped at 50).
- Andhra Pradesh's 175 seats are in `states/28/`. The fallback and shift tests were run on all 294 seats together.
- Not yet checked: seat-by-seat match with the order. Lok Sabha seat and SC/ST counts match (docs/ORDER_CHECKS.md).
