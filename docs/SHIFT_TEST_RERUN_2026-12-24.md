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
