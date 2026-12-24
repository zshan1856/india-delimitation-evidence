# Splitting big towns by a 1 km population grid (24 Dec 2026): now the default

**Problem.** A town that touches several seats is split by area overlap, so a city's seats come out near-equal (Bangalore South 0.51 m against North 3.7 m, Saidapet 549,000 in Chennai). `docs/TOWN_SPREAD_TEST.md` tried a centre-weighted spread and it did not help.

**Test.** Chennai now has ground truth: seats 11-26 are built from whole wards and their Census 2011 counts are exact (`states/33/chennai_city_seats_from_wards_2011.csv`). `core/estimate_seats.py` has a new optional switch, `TOWN_GRID=<state GeoTIFF>`, that splits a town among seats by the CIESIN/SEDAC 1 km population grid for 2011 (nearest cell at 40 x 40 sample points inside the town) instead of by area. Everything else is unchanged.

| Chennai, 16 seats, error against the exact Census count | median | 90th percentile | worst |
|---|---|---|---|
| even spread by area (earlier default) | 14.9% | 43.8% | 64.4% |
| 1 km population grid (`TOWN_GRID`) | 9.8% | 16.2% | 23.2% |

The 16 seats' sum is also closer to the Census total (4,644,179 against 4,646,732; the area split left 64,000 people in neighbouring seats).

**Second test: Mumbai (9 seats).** The order lists nine Mumbai seats as whole Census wards, whose numbers match the Census 2011 ward table (97 wards, 12,442,373 people, the Greater Mumbai total): seats 155, 158, 159, 163, 177, 184, 185, 186, 187. Their exact counts are the sum of those wards. The seat shapes here are DataMeet's, which are rougher than the Chennai ward shapes, so both methods carry the same shape error on top.

| Mumbai, 9 seats, error against exact | median | 90th percentile |
|---|---|---|
| even spread by area | 34.8% | 78.4% |
| 1 km population grid | 17.2% | 52.7% |

The grid is better in both cities and about halves the median error in each.

**Check on every state.** The order made seats nearly equal in population, so a seat whose estimate is far from its state's median is a warning sign. Over the 3,430 seats of the 27 states that could be compared, using the grid for towns gave: seats more than 30% from the state median 589 -> 537, more than 50% off 307 -> 286, overall median distance 10.6% -> 10.2%. A half grid, half area split was tried and was worse than the full grid on all three tests (563 seats over 30%; Chennai median error 13.0%).

**Decision (24 Dec, with the maintainer's go-ahead).** The grid split is the default. `core/run_all_states.py` re-ran every state with `TOWN_GRID_DIR`. State totals did not change (the town people are only moved between seats; Tamil Nadu is 0.09% lower because Chennai's 16 seats are now exact counts). Two states are kept on the area split because the grid made their seat sizes less even: Mizoram (median distance 17.4% -> 29.1%, Aizawl) and Manipur (48.3% -> 50.7%, Imphal); their seats are small against 1 km cells. Goa, Delhi, Arunachal Pradesh, Jharkhand and Andhra Pradesh changed by under 1 point either way.

**Limits.** The grid improves city seats but does not make them right: about 8% of seats are still more than 50% from their state's median, and many are city seats (some city centres now come out too large, for example Dhanbad at about 1.1 million). A 1 km cell is about 1 km² and a seat is 20-50 km², so small seats stay noisy. Chennai (16 seats) and Mumbai (9 seats, on rough shapes) are the only places with exact counts; the other states are checked only through the seat-size test above. The grid's own method is not described in the downloaded metadata; whether it used ward counts for large towns was not checked. Because the grid is the 2011 census population, the estimates remain 2011 people on 2008 seats.

**Rerun.** `TOWN_GRID_DIR=<folder of the CIESIN state GeoTIFFs> python3 core/run_all_states.py` (env CENSUS_DIR, SHRUG, DM_AC as for `estimate_seats.py`). Without `TOWN_GRID_DIR` the estimator uses the area split. `TOWN_GRID_BLEND` (default 1) mixes the two.

**Credit.** Balk, D., M. R. Montgomery, H. Engin, N. Lin, E. Major and B. Jones, "Spatial Data from the 2011 India Census", NASA SEDAC (CIESIN, Columbia University), edition 1.00, 2020. The grids are not stored in this repository; check the SEDAC terms before adding any.

## Second step: a town may grow to find its people (24 Dec 2026)

**Problem.** The first grid split only looked at the grid inside the town's 2011 shape. Where that shape is smaller than the built-up area, seats at the edge of the city got almost nothing: Bangalore's Padmanaba Nagar, B.T.M Layout and Jayanagar came out at 55 to 101 people each (the grid holds 200,000 to 330,000 inside each outline), and Srinagar's Central Shalteng at 12,000 (grid 182,000). `docs/GRID_CROSSCHECK.md` found these.

**Method now (default).** When a town touches more than one seat, its shape is grown in 1 km steps, up to 8 km, until the grid inside the grown shape holds at least 90% of the town's Census people; the town's people are then split by the grid over the grown shape. A town that is already big enough is not grown, so Chennai and Mumbai are unchanged. A grown town never takes cells that lie inside another town's 2011 shape (without this rule a town next to a city pulled the city's people into the wrong seats: Chennai's 16 seats took 275,000 too many and Tamil Nadu's total fell). Switch off with `TOWN_GRID_BUFFER_M=0`; the step limit is `TOWN_GRID_BUFFER_M` (default 8000).

**Results (10 states re-run for the test, then all).**

| Test | Before growth | With growth |
|---|---|---|
| Seats more than 2 times away from the grid inside their outline (10 test states) | 27 | 12 |
| Mumbai, 6 whole-ward seats, median / p90 error | 15.1% / 42.3% | 15.1% / 42.3% |
| Chennai, 16 whole-ward seats, median / p90 error | 9.8% / 17.6% | 9.8% / 18.5% |
| Seats more than 30% from their state's median size (3,492 seats, 27 states) | 490 | 504 |

Bangalore's three seats now come out at 130,000 to 277,000 and Srinagar's Central Shalteng at 111,000. The equal-size check got slightly worse overall: better in Karnataka (34 to 25 seats over 30%) and J&K (32 to 27), worse in Telangana (14 to 23), Tamil Nadu (17 to 23), Delhi (34 to 39) and Maharashtra (50 to 56). Hyderabad's seats move towards the grid (Malakpet 272,000 to 146,000 against 112,000 in the grid) but Uppal grows to 861,000 against 482,000. The grid is built from the same Census, so agreement with it is a weaker test than the two truth cities; the truth cities did not change. The Mumbai test now uses six of the nine seats (`core/test_city_truth.py`): the order's ward numbers for seats 158, 163 and 177 include a number that the Census table does not have.

**Not fixed.** Delhi (old 134-ward numbering, no ward shapes), the Vijayawada seats, Pimpri (SC) and Kothrud (Pune), and Bangalore South remain far from the grid (list in `docs/GRID_CROSSCHECK.md`).

## Third step: same-name towns are pooled (24 Dec 2026, evening)

See `docs/GRID_CROSSCHECK.md` (update after pooling). Towns of one district with the same base name and 100,000 people or more together are pooled before the grid split (Vijayawada, Pune, Hyderabad parts and similar); for Delhi all towns are one pool. Seats more than 2 times from the grid went from 13 to 5, and the truth tests did not change.
