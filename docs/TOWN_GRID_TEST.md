# Splitting big towns by a 1 km population grid (test, 24 Dec 2026)

**Problem.** A town that touches several seats is split by area overlap, so a city's seats come out near-equal (Bangalore South 0.51 m against North 3.7 m, Saidapet 549,000 in Chennai). `docs/TOWN_SPREAD_TEST.md` tried a centre-weighted spread and it did not help.

**Test.** Chennai now has ground truth: seats 11-26 are built from whole wards and their Census 2011 counts are exact (`states/33/chennai_city_seats_from_wards_2011.csv`). `core/estimate_seats.py` has a new optional switch, `TOWN_GRID=<state GeoTIFF>`, that splits a town among seats by the CIESIN/SEDAC 1 km population grid for 2011 (nearest cell at 40 x 40 sample points inside the town) instead of by area. Everything else is unchanged.

| Chennai, 16 seats, error against the exact Census count | median | 90th percentile | worst |
|---|---|---|---|
| even spread by area (published default) | 14.9% | 43.8% | 64.4% |
| 1 km population grid (`TOWN_GRID`) | 9.8% | 16.2% | 23.2% |

The 16 seats' sum is also closer to the Census total (4,644,179 against 4,646,732; the area split left 64,000 people in neighbouring seats).

**Limits.** One city, 16 seats. Nothing else has ground truth yet (Ahmedabad and Surat have exact ward counts but no shapes). The grid's own method is not described in the downloaded metadata; whether it used ward counts for large towns was not checked, so the test may be friendlier than it would be for a town without ward data. A 1 km cell is about 1 km² and a seat is 20-50 km², so small seats stay noisy. **The published estimates still use the even spread.** To switch, the test needs a second city with exact counts (for example Indore or Surat once their ward shapes exist), then a re-run of every state with towns that touch several seats.

**Credit.** Balk, D., M. R. Montgomery, H. Engin, N. Lin, E. Major and B. Jones, "Spatial Data from the 2011 India Census", NASA SEDAC (CIESIN, Columbia University), edition 1.00, 2020. The grids are not stored in this repository; check the SEDAC terms before adding any.
