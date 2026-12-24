# Limitations and blockers

What we looked for, what we found, and what is still missing. Search round 1 was on 24 Dec 2026.

Rule used for every source: credit is not permission to redistribute. A file with an open licence goes into the repository with credit. A file with no licence or a restrictive one may be used to compute our numbers and is cited, but the raw file is not stored (as with the bharatlas Delhi ward file). If nothing usable exists, the gap is listed here with the reason.

## A. Gaps with no usable source found (round 1)

| Gap | What was searched | What exists | Why it is not usable | Status |
|---|---|---|---|---|
| Ahmedabad ward polygons in the 2008 order's numbering (seats 45-56) | OpenCity, bharatlas, DataMeet, AMC site, archive projects | OpenCity/bharatlas 48-ward map (CC0-1.0); DataMeet `Ahmedabad/Wards.geojson` (CC BY-SA 2.5 India, 48 features); AMC zone and ward list (names and areas, no polygons) | Both layers are today's ward scheme. The order uses the corporation's 2008 numbering (wards up to 43 plus an outgrowth ward). The pratap1997/Indian-Political-Geo-Data project reached the same conclusion and lists these wards as what would unblock it. | Blocker. Seat counts exist (`states/24/city_seats_from_wards_2011.csv`); shapes, religion and language do not. |
| Surat 2008 ward polygons (seats 160-167) | same | datta07/INDIAN-SHAPEFILES, 30 wards about 2019 (MIT); ML Infomap 2011 wards (Princeton, restricted, academic use only) | The order cites wards up to 66; the open layer has 30. The 2011 layer is restricted and may not be redistributed. | Blocker. |
| Indore 2008 wards | same | None in DataMeet's municipal collection | Not published anywhere we could find. Seats 204-208 use Susewind 2014 shapes instead (approximate). | Partly covered by the patch. |
| Delhi 1997 134-ward map | SEC Delhi, MCD GIS, Stanford/Harvard/NYU PollMap | SEC Delhi pages on the 1997 delimitation and 2007 order maps (PDF); 2022 ward PDFs; ML Infomap 2008 AC layer (restricted) | The 1997 ward shapes are not published as GIS. The 2007 order maps are scanned PDFs; tracing them by hand is possible but not done. | Blocker for Delhi ward-seats; Delhi estimates keep their wide range. |
| Guwahati seats 33, 35, 36 (Assam repo) | OpenCity, GMC, ASDMA atlas | OpenCity "Guwahati Ward Boundaries 2022" and "Proposed Wards Map by GMDA" (KML, Public Domain); GMC notification of 24 Jan 2022 (60 wards); ASDMA atlas says the 31-ward GIS was supplied by GMC | The shell cannot reach data.opencity.in. The 31-ward GIS is not public. Which ward set the 2023 order cites still has to be checked against its text. | Pending: needs host access (section C). |
| Raster for city seats (built-up or population grid) | GHSL, WorldPop, CIESIN/SEDAC | GHS-POP and GHS-BUILT-S (100 m); WorldPop India 100 m (2020); CIESIN 1 km 2011 census grid | The shell cannot reach jeodpp.jrc.ec.europa.eu, data.worldpop.org or sedac.ciesin.columbia.edu (proxy refuses). | Pending: needs host access (section C). |

## A2. Resolved after the files were supplied (24 Dec)

- **Chennai (Tamil Nadu seats 11-26): done.** The OpenCity 2008 ward map (155 wards, CC BY-NC-SA 4.0, credit Arun Ganesh) uses the same numbering as the order and the Census. Seats now have exact people, SC and ST and ward-built shapes (`states/33/README.md`).

- **Guwahati (Assam repo): done.** The supplied 74-polygon ward layer matches the order's 2001 numbering (59 of 60 ward populations equal the order's). Seats 33, 35, 36 are drawn from wards; all 126 Assam seats now have a shape (Assam repo, METHODS section 13).
- **City-seat spreading: partly resolved.** The CIESIN 1 km grid is now the default for splitting big towns (`docs/TOWN_GRID_TEST.md`): it about halves the error in Chennai and Mumbai. It is still approximate: only two cities have ground truth, some city centres come out too large (Dhanbad), and Manipur and Mizoram keep the area split.
- **Bangalore: supplied files do not fit.** The order lists Bangalore seats as wards 1-100 of the old Bangalore city corporation plus ward numbers of the surrounding city municipal councils (Yelahanka, K.R. Pura, Byatarayanapura, Dasarahalli, Mahadevapura, Pattanagere), not the 198 BBMP wards (2009) or the 243 wards (2022) in the files. Census 2011 lists no Bangalore ward rows under that name. The four BBMP delimitation PDFs supplied (2019 note, 2020 and 2022 notifications, 2019 assembly summary) describe the 198- and 243-ward schemes only and give no link to the old numbering. A map of the old 100 wards and of each council's wards is needed.
- **GHSL and WorldPop:** GHSL site down until 3 Jan 2027; the WorldPop file (506 MB) is over the upload limit. Not needed for now, since the CIESIN grid is in hand.

- **Dhanbad and Jharia (Jharkhand seats 40, 41): outlines.** The order (Schedule XIII, 1976 lists still in force) defines the two seats by police stations (Dhanbad, Putki, Kenduadih; Jharia, Jorapokhar). Searched: web, DataMeet, LGD assembly layer (same shapes as DataMeet), Susewind 2014 (different split, does not fit the electorate), Wikipedia police-station lists (names only). No police-station or Dhanbad Municipal Corporation ward-to-police-station map is public. The Census has one row for Dhanbad (M Corp.), 1.16 million people, across both seats. Handled by splitting the pair's joint total by registered electors (2024), not by geometry (`docs/GRID_CROSSCHECK.md`). Needs: DMC ward map with ward numbers per police station, or police-station boundaries.

## A3. Round 2 (24 Dec, step 5): nothing new found
Searched again for each blocked item. No open ward or police-station polygons exist for them.
- **Dhanbad / Jharia (seats 40, 41):** only the ML Infomap 2011 Dhanbad ward layer (restricted) and Wikipedia's DMC ward table (55 wards, 2015 election; neighbourhood names only; a police station is named for just two wards). Ward-to-police-station assignment cannot be built from it without guessing, so the split stays at the electors ratio.
- **Ahmedabad, Surat:** same sources as round 1 (AMC had 43 wards until 2008, 64 from 2008 to 2015; the 2001 and 2011 ward layers are ML Infomap, Biond or MIT, all restricted). No change.
- **Indore:** nothing. **Delhi 1997 wards:** only the SEC Delhi PDFs and today's ward maps; nothing new.
- **Bangalore:** Wikipedia has the 100 old BMP wards (2001 population, assembly seat, zone) and OpenCity has a constituency-to-ward table for 198 and 243 wards, but no table linking old BMP ward numbers to 198-ward numbers, and no old-ward polygons (a datameet thread confirms none is published). The assembly seat alone cannot split a seat's wards. Still blocked.
- What would unblock: request the files from the corporations or state election commissions (not online), or trace the ward maps in the 2007 and 2008 orders by hand.

## B. Found but not suitable

- **DataMeet Bangalore `BBMP.geojson`**: 243 wards (the 2022 scheme), CC BY 4.0 per the project page. The 2008 order uses the 198-ward scheme, so it does not fit. The 198-ward map (2015) is on OpenCity (licence not shown on the page we saw).
- **DataMeet Chennai `Wards.geojson`**: 201 features, post-2011 scheme. OpenCity has a "Chennai GCC Ward Map - 2008" (credit: Arun Ganesh, CC BY-NC-SA 4.0), which would suit the 2008 order and our licence, but OpenCity is blocked from the shell.
- **ML Infomap 2011 ward layers** (Ahmedabad, Bangalore, Chennai, Delhi, Hyderabad, Indore, Kolkata, Mumbai, Pune, Surat and others; Princeton, Baruch CUNY): restricted to academic access with a "must cite" term; cannot be stored or redistributed. Not used.
- **bharatlas / OpenCity ward maps** carry mixed vintages, mostly today's wards.
- **Census 2011 ward tables** (Population Finder "Town with Ward"): numbering is the Census's own, not the corporations' 2008 numbering (Ahmedabad 63 wards, Surat 107). Used where the order's numbers happen to match; otherwise no crosswalk exists.

## C. What would unblock the pending items

1. Allow these hosts for the workspace: `data.opencity.in` (Chennai 2008, BBMP 198, Guwahati KMLs), `sedac.ciesin.columbia.edu`, `jeodpp.jrc.ec.europa.eu`, `data.worldpop.org`.
2. Or attach the files by hand. Check each licence before it goes into the repository.
3. Ahmedabad, Surat and Indore 2008 ward maps: ask the corporations or the state election commissions (a formal request; none of these is online).
4. Delhi 1997 wards: trace from the SEC Delhi 2007-order PDFs, or request the GIS from SEC Delhi.

## D. Other known limits (unchanged)

Order unit lists came from PDF text and summaries and are not compared with the Gazette. Jharkhand police-station boundaries, Manipur and Arunachal edges are rough. Working error ranges are placeholders; shift tests are not re-run for Andhra Pradesh, Telangana and Jammu and Kashmir. Lok Sabha constituencies for Jammu and Kashmir, Assam and six union territories are not built.

## Sources (round 1)

- pratap1997/Indian-Political-Geo-Data, pull request #1 (github.com/pratap1997/Indian-Political-Geo-Data/pull/1)
- OpenCity: Guwahati Wards Information; BBMP Ward Information; GCC Ward Information (data.opencity.in)
- bharatlas: Ahmedabad and Surat ward pages (bharatlas.com)
- DataMeet Municipal Spatial Data (github.com/datameet/Municipal_Spatial_Data; project page projects.datameet.org/Municipal_Spatial_Data)
- Princeton / AGSL GeoDiscovery and Baruch CUNY listings of ML Infomap ward layers
- Guwahati Municipal Corporation notification, 24 Jan 2022 (gmc.assam.gov.in); ASDMA Complete Atlas (onlineasdma.assam.gov.in)
- State Election Commission Delhi, delimitation pages (sec.delhi.gov.in)
- CIESIN/SEDAC, Spatial Data from the 2011 India Census; WorldPop India 100 m; GHSL (JRC)

- **Delhi seat sizes follow the grid by construction.** Delhi's town shapes overlap and do not match the Census rows, so all towns are pooled and split by the 1 km grid. The grid cross-check is therefore not an independent test for Delhi, and the seats that come out very small (Shahdara 51,000, Gandhi Nagar 54,000) may point to outline problems that were not checked. See `docs/GRID_CROSSCHECK.md`.
- **Still more than 2 times from the grid:** Jharia (outline), Aizawl West-I (area split) and Chanapora in Srinagar (0.36, slipped after the fuller growth, not looked at). Pimpri (SC) and Bangalore South are about 0.6 of the grid.

- **Past results are seat-level only.** Booth-level results re-counted inside new lines (the proposal's "electoral effect" layer) are not built: the polling-station dataset (Scientific Data 2025) links booths to villages for 2009 to 2019 national elections only, and Form 20 is scanned PDFs.
