# Random maps built from whole units (follow-up to the equal-size comparison)

**Why.** `docs/NULL_MODEL_2008.md` compares the 2008 seats with random equal-population compact seats and finds the 2008 map a few thousandths more concentrated (median +0.003 to +0.007). Those random seats cut freely through villages. Real seats are built from whole Census sub-districts and towns, which makes them lumpier. This check builds the random seats from whole blocks too.

**Method** (`core/null_model_units.py`, shared code in `core/nullib.py`). One block = all villages of a sub-district, or one town. A block bigger than half a seat is cut into equal compact pieces (a seat cannot be smaller than its block). Random seats are then made by recursive population-weighted bisection of the blocks (cuts fall at block edges), statewide (kind A) or inside districts with seats shared out by population (kind B). 40 random maps per state, 23 states with a before and after map. Same villages and group numbers as the earlier null.

**Result** (`docs/NULL_MODEL_UNITS_summary.csv`; median over states of the 2008 map's dissimilarity minus the mean of the kind-B random maps):

| Group | Free cuts (earlier) | Whole blocks (this) | States where 2008 is above the 95th percentile of random maps |
|---|---|---|---|
| Hindu | +0.007 | 0.000 | 3 of 23 |
| Muslim | +0.004 | 0.000 | 1 of 23 |
| Christian | +0.004 | -0.002 | 1 of 23 |
| SC | +0.003 | +0.001 | 2 of 23 |
| ST | not comparable (some states have no ST) | not comparable | 6 of 23 |

**Reading.** Once random seats must also respect sub-district and town blocks, the small extra concentration of the 2008 map goes away at the middle state. So the earlier small rise is what building seats from whole blocks gives, not evidence of anything on its own. States that sit above the 95th percentile are listed in the CSV; those are the ones worth reading with the other indicators, and a number above the range is a reason to look, not a finding.

**Limits.**
- The random maps follow only two rules (equal size, compactness, and for B district limits). The Commission also weighed existing boundaries, roads, rivers and local wishes, which this does not model.
- Whole blocks are Census 2011 sub-districts; the Commission used its own units and some 2008 seats cut through sub-districts.
- A district with fewer blocks than seats gets fewer random seats (rare, tiny districts).
- Group shares are estimated as in `docs/NULL_MODEL_2008.md` (rural religion mix from the sub-district).
- Reproduce: `python3 core/null_model_units.py 40` (about 1 minute).
