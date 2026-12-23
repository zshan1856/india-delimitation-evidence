# Rajasthan (08) – first seat estimates (DRAFT, not released)
Counts only: people, urban share, SC share, ST share. Religion and mother tongue are NOT included yet: they need the state C-01 and C-16 tables from the Census, still to be added.
Method as Bihar (`states/10/README.md`): `core/estimate_seats.py`, SHRUG 2011 village polygons joined to Census 2011 village and town counts, split across seats by area overlap on the DataMeet assembly outlines.
- Seats in the outline file: 200 of 200. People placed: 99.86% of the Census 2011 state total.
- State SC and ST shares from the seats: SC 17.83% (Census 17.83%), ST 13.49% (Census 13.48%).
- Outline-shift test (5 km): SC median 0.9, p90 2.6; ST median 0.9, p90 4.6 percentage points (`TEST_outline_shift_5km.csv`). Working range, placeholder: about ±5 on SC and ST shares. The district-mix fallback test is not needed for counts, which are exact at village level.
- Not yet checked: seat-by-seat match with the 2008 Delimitation Order; reserved-seat counts; whether DataMeet's outlines for this state are the 2008 maps beyond the checks in the audit.
