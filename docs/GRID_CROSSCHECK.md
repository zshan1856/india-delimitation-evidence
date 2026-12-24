# Grid cross-check of every seat (24 Dec 2026)

`core/grid_crosscheck.py` sums the CIESIN/SEDAC 1 km 2011 population grid (Balk et al. 2020) inside each seat outline and compares it with the seat's estimate. The grid is a different disaggregation of the same Census, so it agrees with us in general and disagrees where an outline, a town shape or the method is off. It is not used in any estimate. Per-seat results: `states/<code>/grid_crosscheck.csv`; state summary: `docs/GRID_CROSSCHECK_summary.csv`. Seats with under 50,000 grid people are not judged (1 km cells are too coarse for them).

**Result.** For most states the median seat is within 1 to 5% of the grid (Bihar 2%, Uttar Pradesh 3%, West Bengal 2%, Maharashtra 2%). It is looser in Jammu and Kashmir (15.5%), Delhi (16.5%), Arunachal Pradesh (16%), Manipur (10%), Nagaland (9.5%) and Mizoram (46%, tiny seats). 26 seats are more than two times away from the grid; the explorer now shows a caution on them. State by state:

| State | Seats off by 2x | Cause (as far as we can tell) |
|---|---|---|
| Karnataka | 5 | Bangalore: Padmanaba Nagar, B.T.M Layout and Jayanagar (171-173) get only 55 to 101 people although the grid has 200,000 to 330,000 in each outline, so the town shape does not reach them (cause not settled); Bommanahalli 0.10 and Bangalore South 0.23 are low too. The order's Bangalore seats use the old 100-ward numbering (`docs/LIMITATIONS_AND_BLOCKERS.md`) |
| Andhra Pradesh / Telangana | 7 | Vijayawada seats 198-200 (city wards, no ward shapes); Gannavaram 3.5 times too large as the neighbour of that city; Hyderabad: Serilingampally low, Malakpet and Secunderabad Cantt. high |
| Delhi | 5 | Seats built on old 134-ward numbering, no ward shapes; Delhi Cantt, Kasturba Nagar and Mehrauli low, Ambedkar Nagar and Greater Kailash high |
| Jammu and Kashmir | 4 | Srinagar: Habbakadal, Chanapora, Central Shalteng low; Jammu: Bahu low. See below |
| Maharashtra | 1 | Pimpri (SC), Pune region, estimate 72,000 against 481,000 in the grid |
| Others | 1 each | Punjab Amritsar South, Mizoram Aizawl West-I, Madhya Pradesh Gwalior East, Gujarat Vadodara City (SC) (1,688 against 111,768; cause not looked at) |

## Dhanbad (Jharkhand seat 40) and Jharia (41)

The estimate for Dhanbad is 1,106,000 and for Jharia 58,000. The grid gives 1,010,000 and 73,000 for the same outlines, so the grid and our method agree and the **outlines are the problem**: the DataMeet outline of Dhanbad holds roughly three times a typical Jharkhand seat (median 359,000), and Jharia's holds almost nothing. Jharkhand is on the 1976 maps in force (the 2008 order was nullified) and seats 40 and 41 were already among the weak ones in the order extent check (`docs/ORDER_CHECKS.md`). The grid split makes the effect visible (before it, Dhanbad was 484,000 and Jharia 321,000, which hid the problem by averaging). Not fixed: it needs the correct outlines of the two seats. Together the two hold 1.16 million people, which is what a city that size would give two to three seats.

## Srinagar and Jammu (J&K 2022 seats)

Our estimates for Srinagar's eight seats add up to 1.21 million against 1.13 million in the grid, so the city total is right, but the split is not: Hazratbal 342,000 and Khanyar 371,000 against 193,000 and 217,000 in the grid, and Central Shalteng 12,000 against 182,000. Sampling the town shape more finely (40 to 120 points per side) did not change this, and the Census rows all have a polygon, so the cause is not a missing village. The likely cause is that the 2011 town polygon for Srinagar covers the core of the city and not the outer areas where the new seats Chanapora and Central Shalteng sit, while the 2022 seat outlines (volunteer-drawn from the election office's picture) are only approximate. The grid's own zonal figures for the eight seats range from 80,000 to 217,000, closer to the order's equal-size rule than our figures. Not fixed. A possible fix is to take people by the grid inside each seat for towns whose polygon is smaller than the built-up area; that needs a test on more cities before it replaces anything.

## What this check cannot tell

The grid is built from the same Census counts, so it cannot find an error that both share. Where a seat is under about 50,000 grid people the comparison is not made. It does not test religion, SC, ST or language, only people.
