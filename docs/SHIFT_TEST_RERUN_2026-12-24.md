# 5 km outline-shift tests, re-run after the town-row fix (24 Dec 2026)

Each state's outlines were moved 5 km east, west, north and south and the seat estimates re-run (`core/test_outline_shift.py`). The 90th percentile of the largest change per seat was compared with the working ranges in each `states/<code>/config.json`. Andhra Pradesh, Telangana and Jammu and Kashmir were not re-run.

Most working ranges already covered the new 90th percentile. Four were raised:

| State | range | before | after | test p90 |
|---|---|---|---|---|
| Gujarat | SC/ST | 5 | 12 | 12.0 |
| Delhi | religion | 50 | 70 | 68.1 |
| Puducherry | religion | 50 | 90 | 86.7 |
| Manipur | SC/ST | 50 | 60 | 58.4 |

These remain working placeholders from one test, not confidence intervals. Per-seat results: `states/<code>/TEST_outline_shift_5km.csv`.

## Second re-run, after the 1 km grid became the default (24 Dec 2026)

All states except Andhra Pradesh, Telangana and Jammu and Kashmir were run again with the grid town split (`core/test_outline_shift.py`, outlines moved 5 km in four directions). The 90th percentile of the largest change per seat (religion: larger of the Muslim and Hindu change; SC/ST: larger of the two) was compared with each working range. The ranges are not lowered: they also rest on the district-mix fallback test, which was not re-run. They are raised, to the next whole point, where the new p90 is above the range:

| State | range | before | after | test p90 |
|---|---|---|---|---|
| Punjab | SC/ST | 15 | 16 | 15.6 |
| Uttar Pradesh | SC/ST | 5 | 6 | 5.3 |
| Gujarat | SC/ST | 12 | 13 | 12.4 |
| Maharashtra | SC/ST | 5 | 8 | 7.1 |
| Maharashtra | religion | 8 | 9 | 9.0 |
| Karnataka | religion | 8 | 9 | 8.6 |

Every other range was already at or above its p90. Several seats in each state still move by more than the range under the test (the largest single changes reach 70 to 95 points for religion in Tripura, Tamil Nadu, Delhi, Puducherry, Uttarakhand, Goa and Maharashtra, 40 points in Punjab and West Bengal, and above 40 points for ST in Tripura, Odisha, Maharashtra and Sikkim; these are small or city seats where one town sits on a seat edge), so the range describes most seats, not all. Per-seat results: `states/<code>/TEST_outline_shift_5km.csv`. These remain working placeholders, not confidence intervals.

A bug found on the way: while adding the blend option, `core/estimate_seats.py` briefly reused the name `mix` (the Census religion table) for a local variable, which broke religion shares after the first grid-split town. The published state files were made before that edit and a full re-run reproduced them exactly; the first set of shift tests run with the buggy code was discarded and redone. Fixed in the code.

## Third re-run, with the town-growth step (24 Dec 2026, later)

The shift tests were run again for the same 25 states after the grid town split gained the growth step (`docs/TOWN_GRID_TEST.md`, second step). No working range is below its new 90th percentile, so no range changed. The 90th percentile fell in several states (Delhi religion from 68 to 23 points, Punjab religion from 24 to 17, Puducherry unchanged at 87). The ranges that were raised on the second re-run stay. They are still placeholders: a range above the p90 can be too wide as well as too narrow, and the district-mix fallback test was not re-run. Andhra Pradesh, Telangana and Jammu and Kashmir were not re-run.

## Fourth re-run (24 Dec, night): after pooling, container shapes and 95% growth

All 25 earlier states plus Andhra Pradesh (run as the undivided state; Telangana shares the result) were re-run. Delhi used its one-pool setting. Jammu and Kashmir was not re-run. The 90th-percentile change is below the working range everywhere except Andhra Pradesh and Telangana SC/ST (p90 6.7 points against a range of 5); both ranges are now 8. The ranges are still placeholders, not confidence intervals. The test files `states/<code>/TEST_outline_shift_5km.csv` were replaced.

Chanapora (Srinagar) is 0.36 of the grid with the current settings. Re-running Jammu and Kashmir with the container rule off puts the seven Srinagar seats between 0.63 and 1.6 of the grid, and with growth filled to 100% between 0.65 and 1.46, so the Srinagar split depends on method options within roughly a factor of two and is not settled. Nothing was changed for it.
