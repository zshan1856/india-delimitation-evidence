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

## What this check cannot tell

The grid is built from the same Census counts, so it cannot find an error that both share. Where a seat is under about 50,000 grid people the comparison is not made. It does not test religion, SC, ST or language, only people.
