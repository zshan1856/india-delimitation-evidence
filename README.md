# India delimitation evidence

A strictly non-commercial, public-source citizens' tool that collects the evidence on how India's Assembly and Lok Sabha constituencies were drawn, and shows indicators with their sources. It reports evidence and its limits; it does not give a verdict on any map or any party.

**Status: early. Setting up (M1). No state is released yet.** The Assam pilot lives in [assam-delimitation-evidence](https://github.com/zshan1856/assam-delimitation-evidence).

## Wave 1 states
Bihar (10), Gujarat (24), Karnataka (29), Kerala (32), Maharashtra (27). Planned release order: Bihar, Kerala, Karnataka, then Maharashtra, then Gujarat. States are published as clearly labelled unreviewed drafts; outside review and corrections follow release.

## Draft explorer
`site/index.html` shows the draft seat tables for Bihar, Gujarat, Karnataka, Kerala and Maharashtra on a map, with error ranges and caveats. Rebuild its data with `python3 core/build_site_data.py`. When GitHub Pages is on (Settings, Pages, deploy from branch `main`, folder `/ (root)`) it is public at https://zshan1856.github.io/india-delimitation-evidence/. All states are unreviewed drafts.

## What is here so far
- `core/` – checks that run for every state (boundary join, Census code join).
- `states/<code>/config.json` – one small config per state.
- `data/audit/` – results of the source audit (which boundary and Census files join, and how well).
- `DATA_GAPS.md` – what is missing or unverified, kept in the open.
- `GOVERNANCE.md` – the rules every state follows.

## Principles
Same tests for every state and party. Area totals only; no inference about individuals. Ranges, not single numbers. Every dataset carries its source and licence; see `CREDITS.md` and `DATA_LICENSE.md`.

**Licence: strictly non-commercial.** Code: PolyForm Noncommercial 1.0.0 (`LICENSE`). Our data tables: CC BY-NC-SA 4.0 (`DATA_LICENSE.md`). Inputs keep their own licences. No commercial use of any kind.
