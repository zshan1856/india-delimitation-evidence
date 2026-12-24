# Changelog

Releases are tagged by hand by the maintainer. Dates are 2026.

## Unreleased
- Fix: Punjab, Haryana, Delhi and Puducherry did not load (their data files held NaN, invalid JSON, for states with no ST population); the loader also now ignores a slow earlier state load. `check_outputs.py` rejects NaN in site data.
- "Find a seat" moved up beside the other selectors.
- Map zoom and pan: + / - / Reset buttons, mouse wheel, drag, pinch on phones.

## v0.1.0 (25 Dec)
- Border caution notice on the Jammu and Kashmir and Arunachal Pradesh pages (outlines are not an official map; external boundary not checked).
- Evaluation tool for any proposed seat map (`core/evaluate_new_map.py`, docs/NEW_MAP_TOOL.md).
- Before and after the 2008 delimitation for 23 state groups; random equal-size comparison (docs/BEFORE_AFTER_2008.md, docs/NULL_MODEL_2008.md).
- Measured error ranges replace placeholders (docs/RANGES.md), including Andhra Pradesh and Telangana.
- Reproducible rebuild (`core/reproduce.sh --check`), inputs pinned by checksum.
- Explorer: indicators, order-based extent score, Lok Sabha seats, electors, before/after panels, "How to read this page".
- Whole-unit random-map comparison (docs/NULL_MODEL_UNITS.md).
- Past results per seat (winning party, margin, turnout; last three elections on the same boundaries).
- 30 states and union territories as unreviewed drafts.
