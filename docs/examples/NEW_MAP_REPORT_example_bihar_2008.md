# Evaluation of a proposed seat map: Bihar

Scenario `test_bihar_2008`, compared with the base map you supplied. Everything uses the 2011 Census on both maps (people, SC and ST counted where whole units fall inside a seat, religion and language estimated), so growth since the counts the Commission uses is in both. A flag is a reason to look, not proof of intent. Method and limits: docs/INDICATORS.md, docs/RANGES.md, docs/NULL_MODEL_2008.md.

## Seat sizes

| | Base | Proposed |
|---|---|---|
| Seats | 243 | 243 |
| Average people per seat | 428,393 | 428,393 |
| Spread of seat sizes (std. dev. / mean) | 0.265 | 0.126 |
| Seats more than 30% from the average | 49 | 8 |
| Largest over smallest seat | 14.23 | 3.1 |

## Groups (dissimilarity: 0 = every seat has the state mix, 1 = complete separation)

| Group | Share | Base dissimilarity | Proposed | Seats over 50% base | proposed |
|---|---|---|---|---|---|
| Muslim | 16.9% | 0.304 | 0.307 | 8 | 10 |
| Hindu | 82.7% | 0.298 | 0.302 | 235 | 233 |
| Christian | 0.1% | 0.254 | 0.262 | 0 | 0 |
| Scheduled Caste | 15.9% | 0.163 | 0.166 | 0 | 0 |
| Scheduled Tribe | 1.3% | 0.646 | 0.649 | 0 | 0 |

## Against random equal-size seats

Same villages and towns on each map; random maps are 5 compact equal-population maps with the proposed seat count, kept inside districts.

| Group | Base | Proposed | Random mean (5th to 95th percentile) |
|---|---|---|---|
| Muslim | 0.298 | 0.304 | 0.299 (0.298 to 0.301) |
| Hindu | 0.292 | 0.298 | 0.293 (0.292 to 0.294) |
| Christian | 0.285 | 0.297 | 0.286 (0.285 to 0.288) |
| Scheduled Caste | 0.162 | 0.165 | 0.164 (0.164 to 0.165) |
| Scheduled Tribe | 0.652 | 0.649 | 0.651 (0.648 to 0.654) |
| Seat size spread | 0.273 | 0.14 | 0.068 |

Random seats are more equal in size than real maps and ignore unit lists, roads and rivers, so a gap of a few thousandths means little. This table places towns as points and leaves out people whose village or town has no shape inside the map, so its size spread can differ from the first table.

## Where the new seats come from

- Typical new seat took 0.592 of its area from one base seat.
- Seats nearly unchanged (90% or more of the area both ways): 0 of 243.
- Base seats whose area is spread over three or more new seats: 90.

## Signals

SIZE (30% or more from the average), SHAPE (very indented), NEIGHBOUR (under half or over twice its neighbours), RESERVED_LOW (reserved seat with a below-median SC or ST share), SPANS_DISTRICTS, NEW_AREA (under half of its area from any one base seat). Counts: NEIGHBOUR 1, NEW_AREA 68, SHAPE 6, SIZE 8. Per seat: seat_indicators.csv.

## Limits

City seats are approximate (towns spread by the 1 km grid, not wards). Religion and language are estimates with the state working ranges in states/10/config.json. The base map and the proposal are compared by area, not by people. Not included: votes, caste, the Commission's reasons.
