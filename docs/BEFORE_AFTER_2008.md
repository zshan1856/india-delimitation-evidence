# Before and after the 2008 delimitation (24 Dec 2026)

The question: how did the 2008 redrawing change the seats, measured on one yardstick? We put the 2011 Census on the pre-2008 seats (the map of Sukhtankar and Patnam, `data/outlines/SOURCE_PRE2008.md`) with the same method as for the 2008 seats, and compare. This is the template for the next redrawing: the new outlines go through the same pipeline and the same comparison.

Files: `states/<code>/before_2008/` (estimates on the old seats), `states/<code>/before_after_2008.csv` (per current seat: people, the old seat that gave it most of its area, how much, how many old seats gave it 10% or more), `docs/BEFORE_AFTER_2008_summary.csv` (per state), explorer: state panel and seat panel. Scripts `core/run_before_2008.py`, `core/compare_before_after.py`.

## What was compared
- 23 state groups (Andhra Pradesh and Telangana together, because seats moved between them in 2008). Not compared: Arunachal, Assam, Manipur, Nagaland, Jharkhand (not redrawn in 2008), J&K (file holds 76 of 87 seats), Gujarat (20 city seats have no shapes in the current set, so the two sides do not hold the same people).
- Seat size: standard deviation over mean (CV) and the number of seats more than 30% from the average.
- Group concentration: dissimilarity index (0 = every seat has the state's mix, 1 = complete separation) and seats over 50% for Muslim, Hindu, Christian, Scheduled Caste, Scheduled Tribe.
- Lineage by area: for each current seat, which old seat holds most of its area.

## Findings
- **Seats became much more equal in size**, as the 2008 order intended. CV fell in 22 of 23 groups (median 0.53 to 0.27), for example Haryana 0.64 to 0.24, Uttar Pradesh 0.46 to 0.23, Karnataka 0.84 to 0.27, Tamil Nadu 0.59 to 0.18, Bihar 0.27 to 0.13. Meghalaya went the other way (0.39 to 0.43).
- **Group concentration barely changed.** Dissimilarity moved by a few hundredths: median +0.007 for Muslims (up in 13 states, down in 1), +0.009 for Hindus (up in 15, down in none), +0.006 for Christians, +0.003 for Scheduled Castes and Tribes. The largest rises are about 0.03 to 0.05 and a few states, mostly small ones. Seats over 50% for a group change by a few seats in a few states.
- **A typical current seat took 59% of its area from one old seat** (median); 67 of Bihar's 243 seats took 70% or more from one old seat. Some seats were built from several old ones (see the per-seat file).

## What this does and does not show
- Equal-size check (docs/NULL_MODEL_2008.md): random equal-size compact maps give about the old map's concentration, and the 2008 map sits a few thousandths above them (median +0.003 to +0.007, -0.001 for Scheduled Tribe). So the small rise is not just equal sizes, but it is also small enough to come from keeping blocks and tehsils whole.
- It does not show intent or bias. A small, consistent rise in dissimilarity could come from equalising sizes (merging and splitting along existing district and religious lines) as easily as from design. The random-map comparison is built (see above); a random map made of whole Census units is not.
- Both sides use the 2011 Census; the Commission used 2001. Growth since 2001 is in both columns, so the fall in CV is not the Commission's own test.
- The old map is a corrected research map with rough edges (rubber-sheeted). Delhi and Goa have three old seats each with no people in our estimate; they are left out of those states' numbers. Differences of a few hundredths in dissimilarity are within that noise.
- Redistribution: the old outlines are not stored and there is no before/after map in the explorer until the authors permit it.
