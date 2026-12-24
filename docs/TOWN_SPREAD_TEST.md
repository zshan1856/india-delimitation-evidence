# Town spreading: a test of centre-weighted splitting (24 Dec 2026)

**Question.** The estimator spreads each Census town's people evenly over the town's SHRUG polygon, so a seat gets people in proportion to the area of the town it covers. Dense city centres therefore look too small and their outskirts too large. Would thinning people out from the town centre help?

> Update 24 Dec 2026: the default is now the 1 km population grid, see `docs/TOWN_GRID_TEST.md`. This note describes the earlier even-spread default.

**What was tried.** `core/estimate_seats.py` now has an optional switch, `TOWN_SPREAD=k` (default 0, meaning the published even spread). With k above 0, a town that touches more than one seat is sampled on a 40 by 40 grid and each point is weighted by a Gaussian of its distance from the town's centre, with scale k times the town's equal-area radius (k = 1.0, 0.6 and 0.35 tried; smaller means more concentrated). Totals per town are unchanged.

**How it was judged.** There are no seat-level counts to test against. The only independent yardstick is the order's rule that seats are close to equal in population (within about 10% of the state average where possible). For nine states (Karnataka, Tamil Nadu, Maharashtra, West Bengal, Rajasthan, Gujarat, Madhya Pradesh, Bihar, Uttar Pradesh) we took the 292 seats that are 90% or more urban in the even run and measured their mean distance from the state's average seat size:

| setting | city seats: mean distance from state average | all seats |
|---|---|---|
| even spread (default) | 0.489 | 0.177 |
| k = 1.0 | 0.492 | 0.174 |
| k = 0.6 | 0.530 | 0.176 |
| k = 0.35 | 0.679 | 0.192 |

**Result.** Centre-weighting does not help. Mild settings change nothing; tighter settings make city seats worse (Karnataka's Bengaluru seats, Maharashtra's Mumbai and Pune seats, and Gujarat's partial city shapes get further from equal size). The even spread stays the default and all published estimates are unchanged.

**What the result tells us.** The large city-seat errors do not come from where inside a town people sit. They come from the town shape: one polygon per town, which misses sprawl onto neighbouring villages and cannot follow the real ward boundaries. A fix needs ward polygons with Census ward populations, or a built-up-area or population-density raster (for example WorldPop or GHSL), and neither can be fetched from this workspace. If either is supplied, the same switch can be extended to use it. The yardstick above is also only approximate (the order allows deviations and gives no reason per seat), so a small difference between settings should not be read as proof either way.
