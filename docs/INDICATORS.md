# Indicators (24 Dec 2026)

Built by `core/build_indicators.py` (run after `run_all_states.py` and `grid_crosscheck.py`) and added to the explorer by `core/add_indicators_to_site.py`. Files per state: `states/<code>/indicators_seats.csv`, `indicators_groups.csv`, `indicators_districts.csv`, `indicators_state.csv`; Lok Sabha: `data/pc_2008/indicators_pc.csv`; overview `docs/INDICATORS_summary.csv`. They follow the Assam pilot (`assam-delimitation-evidence`, METHODS 4c) with the changes noted below.

**Read them as a reading aid.** A signal is a reason to look, never proof of intent: rivers, hills, coasts, district borders, reservation and growth since 2001 all produce signals on honest maps. There is no gerrymandering score.

| Indicator | What it is | Signal when |
|---|---|---|
| Size | seat people (2011, estimate) against the state mean of the seats whose size is reliable | 30% or more away |
| Shape | hull fill (area over convex-hull area) and Polsby-Popper; hull fill is the headline because Polsby-Popper depends on outline detail | hull fill under 0.55 and in the least compact tenth of the state |
| Neighbours | the seat's people against the mean of the seats it touches (outlines within 150 m) | under half or over twice |
| Reservation | rank of the seat's SC or ST share among all the state's seats; state table counts reserved seats among the highest shares | reserved seat below the state median share (not used where over half the seats are reserved: Arunachal, Nagaland, Meghalaya, Mizoram) |
| Districts | main Census district of each seat and how many districts hold 10% or more of its people; district table compares seats by main district with seats by population | three or more districts |
| Packing and cracking | per group (Muslim, Hindu, Christian, SC, ST) share, dissimilarity index, seats above 50% against the number an even spread would give; state and district level | table, no flag |
| Lok Sabha | size against the state's mean Lok Sabha seat | shown in the Lok Sabha panel |

**Counts (3,976 seats).** SIZE 591, SHAPE 77, NEIGHBOUR 190, RESERVED_LOW 53, SPANS_DISTRICTS 1 (per state: `docs/INDICATORS_summary.csv`).

**Where it differs from Assam.** Assam compares each seat with its district's allocation under the Commission's own rules, which are printed in its papers; the 2008 order's district allocations are not in a table we have, so the all-India size indicator uses the state mean. There is no "before" map (see `docs/BASELINE.md`), so no change since a previous map. Religion is an estimate that gives every village in a sub-district the same mix, so it understates concentration; SC and ST are counted.

**Reliability.** Size indicators leave out city seats the outline file cannot separate, seats split by registered electors (Dhanbad, Jharia), seats more than 2 times from the 1 km grid, and the Imphal and Aizawl seats. Shape depends on the outlines: DataMeet's are simplified, and J&K's 2022 outlines are volunteer-drawn from a map picture. The size spread uses 2011 counts on a map drawn from 2001 counts. Estimates have placeholder error ranges (see `docs/LIMITATIONS_AND_BLOCKERS.md`).

**Not included (needs data we do not have).** Efficiency gap or partisan bias (needs votes by polling station mapped to seats), compactness by road or travel time, whether the Commission followed its own district rules in each state, and change against the previous map.
