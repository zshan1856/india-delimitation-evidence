# How the error ranges were measured (24 Dec 2026)

Until 23 Dec the "plausible range" shown for every share was a placeholder from two stress tests (a district-mix fallback and a 5 km shift of all outlines). Three real tests now replace it. Numbers per state: `docs/RANGES_summary.csv`; seat-level results: `states/<code>/truth_units_check.csv` and `states/<code>/electors_check.csv`.

## What a range means now
The range is the error that 90 out of 100 tested seats stayed within, in percentage points. It is a measured typical error for the kind of seat it is shown for, not a confidence interval, and it says nothing about seats unlike the tested ones.

## Test 1: people against registered electors (all 30 states, 3,963 seats)
`core/electors_test.py`. Electors per seat (latest election on these boundaries, `data/electors/`) divided by our people estimate. The ratio is not constant, so each seat is compared with the median ratio of its state and class (rural: under 30% urban; urban: 30% or more). The spread holds real differences (age structure, registration, migration) as well as our errors, so it is an **upper bound** on the error of our people counts.
- Rural seats (2,566): median deviation 5.7%, 90% within 20%; 7% of seats are off by more than 25%.
- Urban seats (1,397): median 13.5%, 90% within 66%; 31% off by more than 25%.
- Best states (rural p90 under 15%): Bihar 13.7%, Odisha 13.6%, Maharashtra 13.3%, Karnataka 9.6%, Gujarat 9.4%, Tamil Nadu 10.7%. Weak: Manipur, Arunachal, Nagaland, Meghalaya, Mizoram, Delhi (mostly city), Uttarakhand, J&K.
- Each seat's panel in the explorer shows its deviation and warns beyond 25% (rural) or 50% (urban). Two reasons for large urban values we know of: cities hold migrants and young adults in different proportions than their seat outline, and some seats are shifted by our town split.
- Not a test of shares. A seat with the right people count can still have wrong shares.

## Test 2: shares against sums of whole Census units (308 seats in 22 states; 15 states have 5 or more)
`core/truth_units.py`. When the 2008 order lists only whole sub-districts (tehsil, taluk, block) for a seat, and none of them is listed for another seat, the seat's rural population is the sum of those Census rows: an exact answer that does not depend on our outlines. A seat is used if (a) every unit matched a Census name, (b) the seat is under 10% urban in our estimate, (c) the unit sum is within 0.75 to 1.33 of the estimated rural people (otherwise the order lists only part of a unit or a name was matched wrongly: 85 seats dropped).
- Scheduled Caste: median error 0.2 points, 90% within 1.0.
- Scheduled Tribe: median 0.1, 90% within 2.5; large in tribal states (Gujarat 13, Chhattisgarh 12, Odisha 7, Jharkhand 6, Madhya Pradesh 8 on the larger of own and pooled).
- Religion by our method: 90% within 1.5 points. That is flattering: on whole sub-districts the estimate uses the very Census rows the truth is made of, so this checks the outlines but not the main weakness (a seat that cuts through a sub-district). For that, the rural religion range uses the error of a coarser district-level mix on the same seats (90% within 6.6 points pooled) as a stand-in. It is a judgement, stated as such.

## Test 3: shares inside a city (Chennai, 16 seats)
Seats 11-26 are exact from Census ward sums. The raw estimator gives every seat nearly the same Scheduled Caste share (16.7%, true values 9.6 to 31.7): median error 2.8 points, 90% within 12.3, largest 14.9. Scheduled Tribe error 0.2. So urban seats get at least 13 points for SC and 1 for ST. One city only. Religion inside cities cannot be tested: Census publishes no religion by ward, so urban religion keeps its old placeholder.

## Rules that turn tests into ranges (`core/calibrate_ranges.py`)
- Rural seat range for a group = the tested 90th percentile, rounded up, capped at half the group's largest seat share.
- A state with 15 or more tested seats uses its own value; 5 to 14: the larger of its own and the pooled value; fewer than 5 (J&K, Punjab, Delhi, Sikkim, Nagaland, Manipur, Mizoram, Tripura, Meghalaya, Goa, Puducherry, Uttarakhand, Haryana, Kerala, Tamil Nadu): **no change: the earlier placeholder is kept and the explorer says so**. Andhra Pradesh (43 seats) and Telangana (28) are tested from the order's mandal lists (Census sub-districts of the undivided state).
- Urban seat (30% or more urban): SC at least 13, ST at least 1, religion keeps the older placeholder (or the rural value if larger).
- The panel also shows the old stress number (outlines 5 km off) next to the range, labelled as a stress test.

## What changed
In the 15 states with 5 or more tested seats (Himachal, Rajasthan, Uttar Pradesh, Bihar, Arunachal, West Bengal, Jharkhand, Odisha, Chhattisgarh, Madhya Pradesh, Gujarat, Maharashtra, Andhra Pradesh, Karnataka, Telangana) rural SC ranges fall from 5-20 to 1-4 points, religion ranges to 3-26 (West Bengal stays wide at 26) and ST ranges are 1-14: wider than before where tests found more error (Gujarat 14, Chhattisgarh 12, Odisha 8, Madhya Pradesh 8). Urban SC ranges rise to 13 where they were 5. Other states keep their old values.

## Limits
- Test seats are well inside their units. Seats along a unit boundary or across a sub-district, and all city seats, are likely worse.
- Test 2's filter (c) removes seats where the order lists part of a unit: a mild selection toward easy seats.
- Electors differ from the Census population (adults only; the years between 2011 and the election).
- The ranges cover seat shares. Sums for Lok Sabha seats and states are not separately tested.
