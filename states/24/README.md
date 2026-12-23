# Gujarat (24) – first seat estimates (DRAFT, not released; city seats NOT usable)
Same method as Bihar (`core/estimate_seats.py`). Files: `seat_estimates_...csv`, `seat_languages_...csv`, `TEST_outline_shift_5km.csv`.

Checks: 59,611,342 of 60,439,692 people placed (98.63%); state-weighted shares match Census (Muslim 9.6 vs 9.7, Hindu 88.7 vs 88.6).

## The outline file is missing the city seats
The DataMeet file has 162 numbered seats, not 182. Seats 45-56 (Ahmedabad city) and 160-167 (Surat city) have no shape of their own. The shapes numbered 44 (Ellisbridge, 211 km²) and 159 (Surat East, 109 km²) cover the city centres, but they hold only 2.6 million and 1.8 million people, about 60% of what 13 and 9 seats of about 330,000 would need. So the file's city outlines are incomplete and the city seats cannot be estimated from it.
- Those two rows are marked in `covers_seats` and must not be shown as single seats.
- The remaining 160 seats are estimated normally, but people living in the missing city parts are placed on neighbouring seats or not at all, so seats around Ahmedabad and Surat are affected too (98.63% placed).
- To fix: get the 2008 order's seat definitions (ward and village lists) for the 22 city seats, or a better outline source.
Ten unlabelled shapes are Rann of Kachchh, Gulf and coastal fragments (largest about 21,000 km² in Kachchh); they hold few people.

## Error tests
District-mix fallback: weighted median 2.4 (Muslim) and 2.5 (Hindu), p90 8.1 and 8.8. Outline shift 5 km: median 1.3 (Muslim), 0.7 (SC), p90 4.2 and 1.5. Working range, placeholder: about ±8 on religion, ±5 on SC and ST, for the seats outside the city areas.
