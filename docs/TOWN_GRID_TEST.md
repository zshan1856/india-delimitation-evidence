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
