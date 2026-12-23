# Maharashtra (27) – first seat estimates (DRAFT, not released)
Same method as Bihar (`core/estimate_seats.py`). Files: `seat_estimates_...csv`, `seat_languages_...csv`, `TEST_outline_shift_5km.csv`.

Checks: 112,347,426 of 112,374,333 people placed (99.98%); state-weighted shares match Census (Muslim 11.5, Hindu 79.8, Christian 1.0).

Outline file: all 288 seat numbers are present. The 14 shapes numbered 0 are small coastal and island fragments off Thane, Mumbai (suburban and city) and Raigad (about 560 km² in total, 4 to 170 km² each); people living on them are not placed on any seat (9,861 rural people lost). They need a proper assignment before release.

Error tests: giving a sub-district the mix of the rest of its district misses by a weighted median of 1.5 (Muslim) and 2.3 (Hindu), p90 4.7 and 8.5. Moving outlines 5 km changes a seat's shares by a median 1.4 (Muslim), 0.9 (SC), p90 5.8 and 3.8; the largest changes (up to about 68 points for Hindu share) are tiny Mumbai island seats whose population nearly vanishes when shifted, so ignore the maximum. Working range, placeholder: about ±8 on religion shares, about ±5 on SC and ST.

Not yet done: check against the 2008 delimitation order.
