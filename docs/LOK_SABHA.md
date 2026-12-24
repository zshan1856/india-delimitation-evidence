# Lok Sabha (parliamentary constituency) estimates, 2008 order (24 Dec 2026)

`data/pc_2008/pc_estimates_2008.csv` and `pc_estimates_2008_languages.csv`: 518 constituencies of 28 states and union territories. Unreviewed drafts, like the assembly estimates they are built from.

**How:** Table B of the Delimitation of Parliamentary and Assembly Constituencies Order, 2008 (Election Commission of India; `data/order_2008/`) lists which assembly seats make up each PC. Each PC is the sum of its assembly-seat estimates (people, urban, SC, ST, religion; mother tongue weighted by people). Script `core/build_pc_estimates.py`, parser `core/order_text.py` (`tableB`).

**Checks:**
- Every assembly seat of the order sits in exactly one PC in all 28 states and union territories (typos in the order's seat numbers were repaired by seat name: Andhra Pradesh seat 62 read as 162, Jharkhand 41 as 44, Maharashtra 5 as 25, Manipur 4 as 41, West Bengal 224 added; the log is printed by the script).
- PC counts match: 518 = 543 less Assam (14), Jammu and Kashmir (5) and the six union territories with one seat each (Chandigarh, Andaman and Nicobar, Dadra and Nagar Haveli, Daman and Diu, Lakshadweep, Ladakh).
- Reserved PCs: 83 SC and 43 ST, as the order has them (84 SC less Assam's 1; 47 ST less Assam's 2, Dadra and Nagar Haveli and Lakshadweep).
- People total 1.171 billion (Census 2011 India: 1.211 billion, less the places above).

**Caveats:**
- Seat estimates carry the assembly-seat uncertainty: a PC sums 5 to 10 seats, so errors partly cancel, but the town-spreading weakness stays (large cities are split evenly over their seats; e.g. Bangalore South 0.51 million against Bangalore North 3.73 million is not credible).
- Gujarat PCs with ward-built city seats (Gandhinagar, Ahmedabad East, Ahmedabad, Surat, Navsari) carry people, SC and ST only; religion percentages there leave the city seats out (column `religion_covers_pct`). Madhya Pradesh Indore (seats 204-208) now has approximate city shapes from Susewind 2014 (patch of 24 Dec 2026). Sikkim lacks Sangha (no territory): flagged in the `flags` column.
- Andhra Pradesh and Telangana use the 2008 undivided PCs, split by the seats' districts (25 Andhra Pradesh, 17 Telangana); none are mixed.
- Jammu and Kashmir (5 PCs after 2022) and Assam (own repository) are not included.
