# Madhya Pradesh (23) – first seat estimates (DRAFT, not released)
Counts only: people, urban share, SC share, ST share. Religion and mother tongue are NOT included yet: they need the state C-01 and C-16 tables from the Census, still to be added.
Method as Bihar (`states/10/README.md`): `core/estimate_seats.py`, SHRUG 2011 village polygons joined to Census 2011 village and town counts, split across seats by area overlap on the DataMeet assembly outlines.
- Seats in the outline file: 226 of 230. People placed: 99.72% of the Census 2011 state total.
- State SC and ST shares from the seats: SC 15.61% (Census 15.62%), ST 21.11% (Census 21.09%).
- Outline-shift test (5 km): SC median 1.1, p90 2.3; ST median 2.2, p90 7.8 percentage points (`TEST_outline_shift_5km.csv`). Working range, placeholder: about ±10 on SC and ST shares. The district-mix fallback test is not needed for counts, which are exact at village level.
- Not yet checked: seat-by-seat match with the 2008 Delimitation Order; reserved-seat counts; whether DataMeet's outlines for this state are the 2008 maps beyond the checks in the audit.
- Seats 205 to 208 have no shape in the outline file (226 of 230 seats), so their people sit inside neighbouring seats' estimates. Treat Madhya Pradesh seat figures as unreliable near the gaps until fixed.
