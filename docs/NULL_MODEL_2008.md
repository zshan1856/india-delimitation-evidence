# Equal-size comparison for the before/after 2008 numbers (24 Dec 2026)

Question: the 2008 seats are slightly more concentrated by group than the pre-2008 seats (docs/BEFORE_AFTER_2008.md). Is that more than any redrawing into equal-size compact seats would produce?

## Method (`core/null_model_2008.py`, output `docs/NULL_MODEL_2008_summary.csv`)
- Units: SHRUG villages (people, SC, ST exact; religion = sub-district rural mix) and towns (people, SC, ST exact; district urban mix). Each town is cut into small sample points inside its shape so that it can fall in several seats (about 6 points per average seat, up to 60 per town).
- The same units are placed on three maps: the pre-2008 seats, the 2008 seats, and random equal-population compact maps with the same number of seats as the 2008 map. A unit belongs to the seat that holds its point.
- Random maps: recursive weighted bisection (cut along the long axis, turned by a random angle up to 35 degrees, at the population quantile). Two kinds: A statewide, and B inside each district (seats shared out by district population), 40 runs each, seeded. B is the one shown in the explorer, since seats stay mostly inside districts.
- Measure: dissimilarity index per group, and seat-size spread (std. dev. / mean). Same 23 state groups as the before/after comparison.

## Results (kind B; A is nearly identical)
| Group | 2008 seats minus random (median over states) | pre-2008 minus random | 2008 minus pre-2008 | states above random 95th percentile / below 5th |
|---|---|---|---|---|
| Muslim | +0.004 | -0.001 | +0.008 | 11 / 2 |
| Hindu | +0.007 | -0.003 | +0.009 | 15 / 2 |
| Christian | +0.004 | -0.004 | +0.008 | 14 / 3 |
| Scheduled Caste | +0.003 | -0.001 | +0.004 | 9 / 2 |
| Scheduled Tribe | -0.001 | -0.004 | +0.012 | 4 / 1 |
- Random equal-size maps give about the same group concentration as the pre-2008 map and no rise. The 2008 map sits a few thousandths above them. So the rise from the old map to the new one is not explained by equalising seat sizes alone.
- The excess is small: the largest are Muslim in Rajasthan (+0.019), Himachal Pradesh (+0.014), Odisha (+0.012); a few states are below random (Muslim in Delhi -0.022, Sikkim -0.016).
- Random seats are far more equal in size than the real ones (spread 0.07 to 0.09 against 0.14 to 0.28), because real maps keep to blocks, tehsils and a 10% size rule.

## What this does not show
- "Above the 95th percentile" only means above the spread of the random maps. That spread is narrow (a few thousandths), so it says nothing about method noise: the old map is rough, religion is a sub-district mix (which damps religious dissimilarity), towns are points. Differences of a few thousandths are within that noise.
- A real map built from whole blocks and tehsils keeps like with like more than a compact random cut does, even with no intent. We did not build a random map from whole Census units, which would be the fairer null; it would need the unit lists for each seat. Until then the result is "slightly more concentrated than compact equal-size maps", not evidence of design.
- No partisan or turnout data is used. Rural and urban towns are treated alike apart from the mix source.
- The same pipeline can score a new map and compare it with the same random maps.


Follow-up with random seats built from whole sub-districts and towns: `docs/NULL_MODEL_UNITS.md` (the small excess of the 2008 map disappears there at the median state).
