# Credits
Written by @zshan1856 (https://github.com/zshan1856).

Built on the work of:
- **Census of India 2011** (Office of the Registrar General and Census Commissioner, India): Primary Census Abstract, C-01 religion, C-16 mother tongue, Location Code Directory.
- **SHRUG** (Development Data Lab): 2011 village polygons with Census codes. Used under its published terms (CC BY-NC-SA 4.0 as recorded on 15 Dec 2026; recheck before each release).
- **DataMeet**: Assembly constituency outlines (scraped from the Election Commission of India site; CC BY 2.5 India).
- **Raphael Susewind** (Bielefeld University), "Where to Vote" constituency boundaries 2014, CC BY-NC-SA 4.0: shapes for Bihar seats 199 to 202 and Madhya Pradesh Indore seats 204 to 208 only (`data/outlines/patches/`), via the release files collected by **ramSeraph** (https://github.com/ramSeraph/indian_admin_boundaries).
- **Election Commission of India** and the **Delimitation Commission of India**: orders, papers and notifications.
More are added per state as they are used.

- **Election Commission of India**: Delimitation of Parliamentary and Assembly Constituencies Order, 2008 (consolidated), source of Table B (parliamentary constituencies) used in `data/pc_2008/`.

- Chennai 2008 ward polygons (Tamil Nadu seats 11-26): "Chennai GCC Ward Map - 2008", OpenCity, credit Arun Ganesh, CC BY-NC-SA 4.0 (data/outlines/sources/chennai_gcc_wards_2008_opencity.kml). Census 2011 ward counts: Office of the Registrar General and Census Commissioner, India.

## Population grid used to split big towns across seats
Balk, D., Montgomery, M. R., Engin, H., Lin, N., Major, E., Jones, B. (2020). India Spatially-Disaggregated Census Data Estimates: 2011 Population Grid, edition 1.00. NASA SEDAC, CIESIN, Columbia University. Used only to compute shares; the grid files are not stored in this repository. See `docs/TOWN_GRID_TEST.md`.

## Registered electors per seat (error test, 24 Dec 2026)
- Election Commission of India, statistical reports of general elections to state assemblies and Lok Sabha 2024 (original source of all elector counts).
- Trivedi Centre for Political Data, Ashoka University: TCPD Indian Elections Data (Lok Dhaba), CC BY-NC-SA 4.0. Used for assembly polls up to May 2023.
- Gaurav Sood and contributors, in-rolls/eci_results (MIT): ECI results for assembly polls November 2023 to May 2026.

## Pre-2008 assembly seats (before/after comparison, 24 Dec 2026)
Sandip Sukhtankar and Manasa Patnam, corrected pre-2008 assembly constituency map (AC_All_Final), research use with attribution. Used only to compute numbers; no outlines stored (data/outlines/SOURCE_PRE2008.md).
