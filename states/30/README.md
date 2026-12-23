# Goa (30) – first seat estimates (DRAFT, not released)
Counts only: people, urban share, SC share, ST share. Religion and mother tongue are NOT included yet: they need the state C-01 and C-16 tables from the Census, still to be added.
Method as Bihar (`states/10/README.md`): `core/estimate_seats.py`, SHRUG 2011 village polygons joined to Census 2011 village and town counts, split across seats by area overlap on the DataMeet assembly outlines.
- Seats in the outline file: 40 of 40. People placed: 97.86% of the Census 2011 state total.
- State SC and ST shares from the seats: SC 1.7% (Census 1.74%), ST 10.22% (Census 10.23%).
- Outline-shift test (5 km): SC median 1.1, p90 1.7; ST median 7.7, p90 21.2 percentage points (`TEST_outline_shift_5km.csv`). Working range, placeholder: about ±25 on SC and ST shares. The district-mix fallback test is not needed for counts, which are exact at village level.
- Not yet checked: seat-by-seat match with the 2008 Delimitation Order; reserved-seat counts; whether DataMeet's outlines for this state are the 2008 maps beyond the checks in the audit.
