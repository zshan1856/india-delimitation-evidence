# For reviewers

Thank you for looking. This is an unreviewed draft: estimates of who lives in each Assembly seat, built from the 2011 Census on the seats in force, with tests of how wrong they might be. It shows indicators, never a verdict. This page says what we most want checked. Short reviews of one part are as useful as a full read.

## Ten minutes
1. Open the explorer, pick your state, click a seat you know. Is the population, SC/ST share and religion mix plausible? Are the seat name, number and reservation right? Is the outline roughly right?
2. Read `site/about.html` (how to read it) and `docs/LIMITATIONS_AND_BLOCKERS.md`. Tell us what is unclear or overclaims.

## Questions for a statistician or demographer
- `docs/RANGES.md`: three tests (electors against people; shares against whole Census sub-districts the 2008 order lists; Chennai ward truth) give working error ranges. Are the tests sound, and is "90th percentile" a fair stand-in for a range? Religion's range uses a district-mix proxy, a judgement.
- `docs/NULL_MODEL_2008.md`: random equal-size compact seats as a yardstick for group concentration. Is recursive bisection a fair null? We know a whole-unit null would be fairer; is there a standard one we should use?
- `docs/BEFORE_AFTER_2008.md`: dissimilarity index on the 2011 Census over the pre-2008 and 2008 maps. Any better measure of packing and splitting?

## Questions for someone who knows delimitation law and practice
- `docs/ORDER_CHECKS.md`: how we matched seats to the units the 2008 order lists, and where they disagree. The unit lists were read from the order's text; we have not compared them with the Gazette.
- Which of the signals in `docs/INDICATORS.md` would you drop or reword so they cannot be read as accusations?
- `docs/BASELINE.md`: the choice of baseline (2011 Census on the seats in force).

## Questions for someone who knows a state
- `states/<code>/README.md` and `states/<code>/config.json` notes list the known weak seats. Which are wrong?
- City seats (Delhi, Bangalore, Ahmedabad, Surat, Indore, Dhanbad/Jharia) are the weakest; see the blockers list.

## Reproduce it
`docs/REPRODUCE.md`: `bash core/reproduce.sh --check` rebuilds every table from the inputs and fails if anything differs from what is committed. Inputs are fetched, not stored; checksums are in `data/INPUTS_SHA256.txt`.

## How to send comments
Open an issue (template: "Review feedback") with the state, seat and what you saw, or write to the maintainer through the repository. Corrections are published with their date. Reviewers are credited only if they ask.
