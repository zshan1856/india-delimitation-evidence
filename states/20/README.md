# Jharkhand (20) – seat estimates (DRAFT, not released)
People, urban share, SC, ST, religion and mother tongue for each assembly seat on the DataMeet outlines, from Census 2011. Method as Bihar (`states/10/README.md`): `core/estimate_seats.py`, SHRUG 2011 village polygons joined to Census village and town counts, split across seats by area overlap; each village takes its sub-district's rural religion mix (C-01) and mother tongue (C-16), towns take their own mother-tongue table and the district urban religion mix.
Files: `seat_estimates_census2011_on_datameet_map.csv`, `seat_languages_census2011_on_datameet_map.csv`, `TEST_outline_shift_5km.csv`.
- Jharkhand: the 2008 order was nullified (section 10B), so the 1976-order maps still apply; this is the map now in force.
- Seats: 81 of 81. People placed: 99.8% of the Census 2011 state total. State shares from the seats: SC 12.1%, ST 26.2%, Hindu 67.8%, Muslim 14.5%, Christian 4.3%.
- District-mix fallback test (upper bound on the within-sub-district religion error): Muslim median 4.0, p90 16.1; Hindu median 7.2, p90 22.6 points.
- Outline-shift test (5 km): Muslim median 1.4, p90 4.8; Hindu median 2.2, p90 6.1; SC median 1.2, p90 2.9; ST median 3.6, p90 10.1 points.
- Working ranges, placeholders not confidence intervals: about ±25 on religion shares, about ±15 on SC and ST shares (the larger of the tests, rounded up to 5; capped at 50).
- Maps from the 1976 order, still in force (the 2008 order was nullified).
- Not yet checked: seat-by-seat match with the order. Lok Sabha seat and SC/ST counts match (docs/ORDER_CHECKS.md).

**Dhanbad (40) and Jharia (41).** The outlines are wrong (the DataMeet shape of Dhanbad holds about 1.0 million people, Jharia's 73,000, and the LGD layer has the same shapes). The two seats' joint total is therefore split in the ratio of registered electors in 2024 (Dhanbad 467,636, Jharia 302,673), with the same pooled SC, ST, religion and language shares for both. See `docs/GRID_CROSSCHECK.md`.
