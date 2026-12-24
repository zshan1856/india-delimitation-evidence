# Registered electors per assembly seat

`electors_by_seat.csv` (built by `core/build_electors.py`): electors per seat at the latest election held on the boundaries used here (the year is in the file), with the seat number as used in our state files (Andhra Pradesh seat numbers are the undivided 120-294). Assam is in its own repository; ten Arunachal seats (uncontested) and one Meghalaya seat have no figure.

Sources, both compilations of the Election Commission of India's statistical reports:
- Trivedi Centre for Political Data (TCPD), Ashoka University, "TCPD Indian Elections Data" (Lok Dhaba archive, June 2023), licence CC BY-NC-SA 4.0 as listed by the OpenCity portal on 24 Dec 2026; recheck before a release. Used for states whose latest poll was before mid-2023 (Gujarat, Uttar Pradesh, Punjab, Himachal Pradesh, Uttarakhand, Goa, Manipur, Nagaland, Meghalaya, Tripura, Karnataka).
- in-rolls/eci_results (Gaurav Sood), MIT licence on the compilation, ECI reports underneath: assembly polls November 2023 to May 2026.
- Original: Election Commission of India, statistical reports.
The raw files are not in the repository (`inputs/electors/`, checksums in `data/INPUTS_SHA256.txt`); this table is a factual extract (seat, electors, year).
Electors come from electoral rolls, not the Census. They are used only as a relative check (docs/RANGES.md).
