# Evaluating a new seat map (25 Dec 2026)

The Delimitation Commission has not published new seats yet. When it does (a draft, a final map, or any alternative someone proposes), one command gives the same evidence we give for the seats in force, and compares it with them.

```
python3 core/evaluate_new_map.py --state 10 --new proposal.geojson --name bihar_draft
      [--base other.geojson]            # default: the seats in force in states/<code>/
      [--seat-field NO] [--name-field NAME] [--reserved-field RES]   # property names in the file
      [--reps 40] [--no-null]
```
Input: a GeoJSON of the state's seats in lon/lat (WGS 84). Seats with the same number are joined. The file may come from the Commission, a newspaper or a citizen; the tool does not check where it came from, so record the source yourself.
Output, in `scenarios/<name>/` (not committed; nothing in `states/`, `site/` or `data/` changes):
- `REPORT.md`: plain-language tables, ready to read or quote with its limits.
- `seat_indicators.csv`: per seat people, gap from the average, shape, SC/ST/religion shares, the base seat it mostly came from, and signals.
- `lineage.csv`: for each new seat, which base seats its area came from.
- `new_seat_estimates.csv`, `summary.json`: numbers for further use.

## What it does
1. Estimates 2011 people, SC, ST, religion and mother tongue inside the new seats with the published estimator and settings (towns split by the 1 km grid).
2. Indicators as in docs/INDICATORS.md: SIZE, SHAPE, NEIGHBOUR, RESERVED_LOW, SPANS_DISTRICTS. A new flag NEW_AREA marks a seat with under half its area from any one base seat.
3. Before and after: seat-size spread, seats beyond 30%, dissimilarity and seats over 50% per group, and lineage by area (seats nearly unchanged, base seats split into three or more).
4. Random check: 40 compact equal-population maps with the proposed seat count, kept inside districts (docs/NULL_MODEL_2008.md), so a small change in group concentration can be read against what equal sizes alone give.

## Checked
`core/test_new_map_tool.py` feeds it Bihar's seats in force as the proposal and the pre-2008 Bihar seats as the base, and checks that the numbers equal the published Bihar before/after row exactly (spread 0.265 to 0.126, seats beyond 30% 49 to 8, dissimilarity 0.304 to 0.307 for Muslims, and the rest). It also ran on Jammu and Kashmir, old 87 seats against the 2022 order's 90 (examples in docs/examples/).

## Limits
- The base and the proposal are compared by area, not by who lives where. A seat can keep most of its area and lose most of its people (a city), and the reverse.
- 2011 Census on every map. The Commission will use the census named in the amendment (read by PRS as 2011); if it uses another count, the people will differ.
- Not yet supported: Andhra Pradesh and Telangana (Census code 28 covers both). The 50% increase in seats means the proposal will have more seats than the base: the tool handles that, but a "who got the new seats" view is not built.
- City seats are approximate (no wards); religion and language are estimates with the state's working range.
- A proposal's outline errors show up as flags and as people lost (the log prints the share of Census villages and towns placed). Check that figure first: below about 98% means the file does not cover the state properly.
- No votes, no caste, no reasons. A flag is a reason to look, never proof of intent.
