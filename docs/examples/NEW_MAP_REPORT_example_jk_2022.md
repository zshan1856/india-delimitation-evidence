# Evaluation of a proposed seat map: Jammu and Kashmir

Scenario `test_jk_2022`, compared with the base map you supplied. Everything uses the 2011 Census on both maps (people, SC and ST counted where whole units fall inside a seat, religion and language estimated), so growth since the counts the Commission uses is in both. A flag is a reason to look, not proof of intent. Method and limits: docs/INDICATORS.md, docs/RANGES.md, docs/NULL_MODEL_2008.md.

## Seat sizes

| | Base | Proposed |
|---|---|---|
| Seats | 87 | 90 |
| Average people per seat | 144,132 | 136,524 |
| Spread of seat sizes (std. dev. / mean) | 0.565 | 0.304 |
| Seats more than 30% from the average | 31 | 26 |
| Largest over smallest seat | 2997.63 | 9.85 |

## Groups (dissimilarity: 0 = every seat has the state mix, 1 = complete separation)

| Group | Share | Base dissimilarity | Proposed | Seats over 50% base | proposed |
|---|---|---|---|---|---|
| Muslim | 68.8% | 0.784 | 0.787 | 62 | 61 |
| Hindu | 28.8% | 0.783 | 0.785 | 23 | 29 |
| Christian | 0.3% | 0.335 | 0.336 | 0 | 0 |
| Scheduled Caste | 7.5% | 0.695 | 0.692 | 0 | 0 |
| Scheduled Tribe | 10.5% | 0.535 | 0.504 | 7 | 2 |

## Against random equal-size seats

Same villages and towns on each map; random maps are 20 compact equal-population maps with the proposed seat count, kept inside districts.

| Group | Base | Proposed | Random mean (5th to 95th percentile) |
|---|---|---|---|
| Muslim | 0.789 | 0.786 | 0.784 (0.781 to 0.789) |
| Hindu | 0.789 | 0.786 | 0.784 (0.781 to 0.789) |
| Christian | 0.323 | 0.324 | 0.324 (0.319 to 0.327) |
| Scheduled Caste | 0.69 | 0.692 | 0.691 (0.687 to 0.695) |
| Scheduled Tribe | 0.508 | 0.498 | 0.508 (0.498 to 0.517) |
| Seat size spread | 0.388 | 0.509 | 0.137 |

Random seats are more equal in size than real maps and ignore unit lists, roads and rivers, so a gap of a few thousandths means little.

## Where the new seats come from

- Typical new seat took 0.733 of its area from one base seat.
- Seats nearly unchanged (90% or more of the area both ways): 11 of 90.
- Base seats whose area is spread over three or more new seats: 22.

## Signals

SIZE (30% or more from the average), SHAPE (very indented), NEIGHBOUR (under half or over twice its neighbours), RESERVED_LOW (reserved seat with a below-median SC or ST share), SPANS_DISTRICTS, NEW_AREA (under half of its area from any one base seat). Counts: NEIGHBOUR 6, NEW_AREA 14, SHAPE 9, SIZE 26. Per seat: seat_indicators.csv.

## Reserved seats

- SC: 7 reserved; 6 of them in the top 7 seats by SC share; median rank 4.
- ST: 9 reserved; 8 of them in the top 9 seats by ST share; median rank 5.

## Limits

City seats are approximate (towns spread by the 1 km grid, not wards). Religion and language are estimates with the state working ranges in states/01/config.json. The base map and the proposal are compared by area, not by people. Not included: votes, caste, the Commission's reasons.
