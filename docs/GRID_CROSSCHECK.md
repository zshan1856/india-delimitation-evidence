# Grid cross-check of every seat (24 Dec 2026)

`core/grid_crosscheck.py` sums the CIESIN/SEDAC 1 km 2011 population grid (Balk et al. 2020) inside each seat outline and compares it with the seat's estimate. The grid is a different disaggregation of the same Census, so it agrees with us in general and disagrees where an outline, a town shape or the method is off. It is not used in any estimate. Per-seat results: `states/<code>/grid_crosscheck.csv`; state summary: `docs/GRID_CROSSCHECK_summary.csv`. Seats with under 50,000 grid people are not judged (1 km cells are too coarse for them).

**Result.** For most states the median seat is within 1 to 5% of the grid (Bihar 2%, Uttar Pradesh 3%, West Bengal 2%, Maharashtra 2%). It is looser in Jammu and Kashmir (15.5%), Delhi (16.5%), Arunachal Pradesh (16%), Manipur (10%), Nagaland (9.5%) and Mizoram (46%, tiny seats). 26 seats were more than two times away from the grid at first (13 after the town-growth step described below); the explorer shows a caution on the ones that remain. The first run, state by state:

| State | Seats off by 2x | Cause (as far as we can tell) |
|---|---|---|
| Karnataka | 5 | Bangalore: Padmanaba Nagar, B.T.M Layout and Jayanagar (171-173) get only 55 to 101 people although the grid has 200,000 to 330,000 in each outline, so the town shape does not reach them (cause not settled); Bommanahalli 0.10 and Bangalore South 0.23 are low too. The order's Bangalore seats use the old 100-ward numbering (`docs/LIMITATIONS_AND_BLOCKERS.md`) |
| Andhra Pradesh / Telangana | 7 | Vijayawada seats 198-200 (city wards, no ward shapes); Gannavaram 3.5 times too large as the neighbour of that city; Hyderabad: Serilingampally low, Malakpet and Secunderabad Cantt. high |
| Delhi | 5 | Seats built on old 134-ward numbering, no ward shapes; Delhi Cantt, Kasturba Nagar and Mehrauli low, Ambedkar Nagar and Greater Kailash high |
| Jammu and Kashmir | 4 | Srinagar: Habbakadal, Chanapora, Central Shalteng low; Jammu: Bahu low. See below |
| Maharashtra | 1 | Pimpri (SC), Pune region, estimate 72,000 against 481,000 in the grid |
| Others | 1 each | Punjab Amritsar South, Mizoram Aizawl West-I, Madhya Pradesh Gwalior East, Gujarat Vadodara City (SC) (1,688 against 111,768; cause not looked at) |

## Update after the town-growth step (24 Dec, later)

The town-growth method (`docs/TOWN_GRID_TEST.md`, second step) cut the seats more than two times from the grid from 26 to 13. The first table above is the state before that step. What is left: Delhi 3 (Delhi Cantt, Kasturba Nagar, Mehrauli), Andhra Pradesh and Telangana 4 (Gannavaram and Vijayawada West, Central, East), Maharashtra 2 (Pimpri (SC), Kothrud), Karnataka 1 (Bangalore South, 271,000 against 691,000), J&K 1 (Habbakadal), Mizoram 1, and Jharia (below).

## Dhanbad (Jharkhand seat 40) and Jharia (41)

Before: Dhanbad 1,106,000 and Jharia 58,000. The grid gives 1,010,000 and 73,000 for the same outlines, so the grid and our method agree and the **outlines are the problem**: the DataMeet outline of Dhanbad holds about three typical Jharkhand seats (median 359,000), and Jharia's holds almost nothing. The LGD "pre delimitation" layer (CC0, 2023) has the same two shapes (grid 1,003,000 and 73,000), so a second source does not help; the Susewind 2014 layer draws them differently (grid 210,000 and 492,000) but its Dhanbad is far smaller than the electorate suggests. Jharkhand is on the 1976 maps in force (the 2008 order was nullified) and the old lists define the seats by police station: Dhanbad, Putki and Kenduadih for seat 40, Jharia and Jorapokhar for seat 41 (Schedule XIII). The Census has one row for Dhanbad (M Corp.), 1,162,000 people, which lies across both seats, and no police-station boundary is published in any source we could find (web search, DataMeet, LGD, Susewind).

**What was done.** No outline was drawn. The two seats' joint total (1,164,000, which agrees with the Census row) is split in the ratio of their registered electors in the 2024 assembly election, Dhanbad 467,636 and Jharia 302,673 (ECI results, figures as shown on the English Wikipedia pages of the two constituencies): Dhanbad 707,000, Jharia 457,000. SC, ST, religion and language are the pooled shares, the same for both. The rule is in `states/20/config.json` (`apportion_pairs`), applied by `core/apply_pair_apportionment.py`, and the explorer shows a limit note on both seats. The grid check still flags Jharia (its outline holds 73,000 people), which is the outline problem described above. **To close it** we need the Dhanbad M Corp ward map with the ward-to-police-station list, or police-station boundaries from the Jharkhand police or the Dhanbad district administration.

## Srinagar and Jammu (J&K 2022 seats)

Before the growth step: the eight Srinagar seats added up to 1.21 million against 1.13 million in the grid, but Hazratbal 342,000 and Khanyar 371,000 against 193,000 and 217,000, and Central Shalteng 12,000 against 182,000. Sampling the town shape more finely changed nothing and every Census row has a polygon, so the cause was that the 2011 town shape covers the core of the city and not the outer areas where the new seats Chanapora and Central Shalteng sit. With the town-growth step Chanapora is 82,000 (grid 106,000), Central Shalteng 111,000 (grid 182,000) and Bahu (Jammu) 147,000 (grid 161,000). Habbakadal (25,000 against 83,000 in the grid) is still low; the 2022 outlines are volunteer-drawn from the election office's picture and approximate.

## Update after pooling same-name towns (24 Dec, evening)

`core/inspect_seat_grid.py STATE DATAMEET_NAME SEAT` lists the Census towns that touch one seat, with the share of each town's shape inside the seat and the grid's people there. It showed two causes.

1. **Row and shape do not match (Vijayawada).** The Census row "Vijayawada (M Corp.)" holds 1,021,806 people, but its 2011 shape is a tiny polygon (14,000 people in the grid) that lies inside Gannavaram, so the whole city went to Gannavaram (943,000 against 367,000 in the grid). The city's real shape belongs to the row "Vijayawada (M Corp. + OG) (Part)" (98,499 people). Fix: towns of one district that share a base name and together hold 100,000 people or more are pooled (people summed, shapes joined) and split by the grid like any other town. `TOWN_POOL=0` switches it off.
2. **Overlapping Part shapes (Delhi).** Delhi's "DMC (U) (Part)", "NDMC (Part)" and cantonment rows sit on shapes that overlap and hold far fewer grid people than their Census rows, so Delhi Cantt, Kasturba Nagar and Mehrauli got a third of what the grid shows. Fix: for Delhi (`pool_all_towns` in `states/07/config.json`) all towns are one pool, split by the grid at 200 x 200 sample points.

| Seat | Before | After | Grid |
|---|---|---|---|
| Delhi Cantt (38) | 89,284 | 262,632 | 248,646 |
| Kasturba Nagar (42) | 58,689 | 153,617 | 189,300 |
| Mehrauli (45) | 126,569 | 332,312 | 309,050 |
| Gannavaram (190) | 943,237 | 364,995 | 366,897 |
| Vijayawada West (198) | 182,430 | 537,322 | 535,734 |
| Vijayawada Central (199) | 62,510 | 288,233 | 243,102 |
| Vijayawada East (200) | 53,074 | 175,554 | 167,246 |
| Kothrud (210) | 171,180 | 411,382 | 410,110 |
| Habbakadal (21) | 24,643 | 58,598 | 82,691 |

Seats more than 2 times from the grid: 13 before, **5 now**: Jharia (the outline problem above), Pimpri (SC) in Pune (93,769 against 480,847), Bangalore South (0.39), Amritsar South (0.41, it was 0.57 before pooling) and Aizawl West-I (0.36).

**Limits of this fix.**
- Delhi's estimates now follow the grid by construction (all 70 seats are within 0.68 to 1.34 times the grid), so for Delhi the cross-check is no longer an independent test. What it does show is that the earlier estimates were wrong.
- Both estimate and grid use the same DataMeet outline. Delhi seats still range from 51,000 (Shahdara) to 842,000 (Matiala) and 38 of 70 are more than 30% from the median. The delimitation used 2001 counts, so some spread is expected, but the very small inner-city seats look like outline problems. This was not checked further.
- The Chennai and Mumbai truth tests are unchanged (Chennai median 9.8%, Mumbai 15.1%), so pooling did not hurt them. The equal-size check improved slightly (631 to 615 seats more than 30% from their state's median, over 3,976 seats). Totals moved up in several states (Andhra Pradesh +112,000, Gujarat +90,000, Telangana +71,000, Kerala +66,000) because people in town rows without a shape are now counted instead of dropped.
- Delhi's 5 km shift test was re-run: religion p90 14.1 points for the Hindu share, the largest of the groups (working range 70), SC p90 9.4 (range 25). One seat moves by 81 points in Hindu share when shifted, so its religion shares are unreliable. Other states were not re-run after pooling.

## Update after container shapes and a fuller growth (24 Dec, night)

`core/inspect_seat_grid.py` on the two big remaining seats:

- **Pimpri (SC), Pune.** The Pimpri Chinchwad row (1,727,692 people) sits on a shape holding 715,000 people in the grid, and Dehu Road cantonment (48,961 people) sits on a shape holding 990,000. That shape contains Pimpri Chinchwad, and the rule that stops a growing town from taking another town's cells blocked the growth. Fix: a town whose shape holds more than 3 times its Census people in the grid (and over 100,000) is treated as a container and no longer blocks others (`TOWN_CONTAINER`, 0 = off).
- **Bangalore South.** The BBMP row (8.44 million) is on a shape holding 6.1 million in the grid. Growth stopped at 3 km because it had reached 90% of the row, before reaching the south of the city, where the grid holds 644,000 people inside villages that the Census counts as only 108,000. The growth now stops at 95% (`TOWN_GRID_FILL`, default 0.95, was 0.9). At 1.0 and 0.98 Bangalore South came out higher (521,000 and 525,000) but Chennai's 90th-percentile error doubled (18.5% to 35.6%) and Tamil Nadu's total rose by 180,000 (people counted in Chennai's neighbours and again in the exact Chennai seats), so 0.95 was kept.

| Seat | Before | Now | Grid |
|---|---|---|---|
| Pimpri (SC) (206) | 93,769 | 293,945 | 480,847 |
| Bangalore South (176) | 271,794 | 378,178 | 690,858 |

Seats more than 2 times from the grid: 5 before, **3 now**: Jharia (outline), Aizawl West-I (area split kept) and Chanapora in Srinagar (0.36; it was within range before, a regression from the fuller growth that was not looked at). Amritsar South is now inside the range. Both big seats are still well below the grid (0.61 and 0.55). Truth tests: Chennai 9.8% median (p90 18.5%, same as before), Mumbai 14.0% (was 15.1%). The equal-size check is slightly worse (615 to 621 seats over 30% from the state median). 5 km shift tests were not re-run after this step.

## What this check cannot tell

The grid is built from the same Census counts, so it cannot find an error that both share. Where a seat is under about 50,000 grid people the comparison is not made. It does not test religion, SC, ST or language, only people.
