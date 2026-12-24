# India delimitation evidence

A strictly non-commercial, public-source citizens' tool that collects the evidence on how India's Assembly and Lok Sabha constituencies were drawn, and shows indicators with their sources. It reports evidence and its limits; it does not give a verdict on any map or any party.

**Status: early. Setting up (M1). No state is released yet.** The Assam pilot lives in [assam-delimitation-evidence](https://github.com/zshan1856/assam-delimitation-evidence).

## Wave 3 states (24 Dec 2026)
Andhra Pradesh (28) and Telangana (36), split from the undivided state's Census data; Jharkhand (20); Arunachal Pradesh (12), Manipur (14), Nagaland (13); Puducherry (34). Jharkhand and the three north-eastern states are on the maps still in force (no 2008 order). Jammu and Kashmir (01) is on the 2022 order's 90 seats, using outlines by @shijithpk (data/outlines/SOURCE.md). The union territories without an assembly (Chandigarh, Andaman and Nicobar, Dadra and Nagar Haveli and Daman and Diu, Lakshadweep, Ladakh) have nothing to estimate. See docs/STATE_COVERAGE.md.

## Wave 2 states
Uttar Pradesh (09), West Bengal (19), Tamil Nadu (33), Madhya Pradesh (23), Rajasthan (08), Odisha (21), Punjab (03), Chhattisgarh (22), Haryana (06), Delhi (07), Uttarakhand (05), Himachal Pradesh (02), Meghalaya (17), Tripura (16), Goa (30), Mizoram (15), Sikkim (11). Each has people, urban, SC and ST shares per seat (99.2 to 100% of the state's Census 2011 people placed). Each also has religion and mother tongue (Census 2011 C-01 and C-16); state totals from the seats reproduce the Census within 0.2 points. Not yet in: Gujarat's 22 city seats.

## Wave 1 states
Bihar (10), Gujarat (24), Karnataka (29), Kerala (32), Maharashtra (27). Planned release order: Bihar, Kerala, Karnataka, then Maharashtra, then Gujarat. States are published as clearly labelled unreviewed drafts; outside review and corrections follow release.

## Draft explorer
`site/index.html` shows the draft seat tables for 29 states and union territories on a map, with error ranges and caveats. Rebuild its data with `python3 core/build_site_data.py`, then `python3 core/add_pcs_to_site.py` (adds the 518 Lok Sabha seats of 28 states and UTs from `data/pc_2008/pc_estimates_2008.csv`). When GitHub Pages is on (Settings, Pages, deploy from branch `main`, folder `/ (root)`) it is public at https://zshan1856.github.io/india-delimitation-evidence/. All states are unreviewed drafts. How the error ranges were measured: `docs/RANGES.md` (people against registered electors, shares against whole Census units, one city truth test).

## Before and after 2008 (24 Dec 2026)
The 2011 Census on the pre-2008 seats and on the 2008 seats: seat sizes became much more equal, group concentration barely moved, and random equal-size maps sit at the old level, a few thousandths below the 2008 map. Details and limits: `docs/BEFORE_AFTER_2008.md`, `docs/NULL_MODEL_2008.md`. With random seats built from whole sub-districts and towns the small excess disappears at the median state (`docs/NULL_MODEL_UNITS.md`). The pre-2008 outlines are not stored (`data/outlines/SOURCE_PRE2008.md`).

## Evaluating a new map
`python3 core/evaluate_new_map.py --state CODE --new FILE.geojson --name NAME` gives the indicators, the comparison with the seats in force and the random equal-size check for any proposed map: `docs/NEW_MAP_TOOL.md`.

## What is here so far
- `core/` – checks that run for every state (boundary join, Census code join).
- `states/<code>/config.json` – one small config per state.
- `core/run_all_states.py` – re-estimates every state. Towns that touch several seats are split by the CIESIN/SEDAC 1 km 2011 population grid (set `TOWN_GRID_DIR` to the folder of its state GeoTIFFs; Balk et al. 2020, not stored here); without it the estimator splits towns by area. See `docs/TOWN_GRID_TEST.md` and the per-seat check in `docs/GRID_CROSSCHECK.md` (`core/grid_crosscheck.py`; `core/inspect_seat_grid.py` shows which towns make up one seat's estimate). Same-name towns are pooled before the split (`TOWN_POOL`, Delhi as one pool). Indicators for gerrymandering signals: `core/build_indicators.py` then `core/add_indicators_to_site.py` (docs/INDICATORS.md); which boundaries and Census are the baseline: docs/BASELINE.md.
- `data/audit/` – results of the source audit (which boundary and Census files join, and how well).
- `DATA_GAPS.md` – what is missing or unverified, kept in the open.
- `GOVERNANCE.md` – the rules every state follows.

## Principles
Same tests for every state and party. Area totals only; no inference about individuals. Ranges, not single numbers. Every dataset carries its source and licence; see `CREDITS.md` and `DATA_LICENSE.md`.

**Licence: strictly non-commercial.** Code: PolyForm Noncommercial 1.0.0 (`LICENSE`). Our data tables: CC BY-NC-SA 4.0 (`DATA_LICENSE.md`). Inputs keep their own licences. No commercial use of any kind.
