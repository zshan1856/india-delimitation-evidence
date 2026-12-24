# Checks of the outline file against official counts (23 Dec 2026)
Lok Sabha seats and reserved seats per state, 2008 order (MEA table, https://www.mea.gov.in/Uploads/PublicationDocs/19167_State_wise_seats_in_Lok_Sabha_18-03-2009.pdf): Bihar 40/6 SC/0 ST; Gujarat 26/2/4; Karnataka 28/5/2; Kerala 20/2/0; Maharashtra 48/5/4.

Result of `core/check_reserved_seats.py` on the DataMeet file: the number of parliamentary seats and of SC and ST seats matches for all five states. (Gadchiroli-Chimur carries no "(ST)" tag in the file name; it is one of Maharashtra's four ST seats. A name-tag count alone gives 3.)

Assembly seats: Gujarat official 182 = 142 general + 13 SC + 27 ST (Ahmedabad district handbook, https://ahmedabad.gujarat.gov.in/assets/downloads/Hand_Book_Directory_AE_2022.pdf). The file has 162 numbered Gujarat seats; names carry 11 SC and 22 ST tags, but names are sometimes truncated ("Chhota Udaipur (ST"), so reserved AC counts from names are not reliable.

Not yet done: the assembly-level reserved counts for the other four states, and the seat-by-seat definitions in the orders.

## Update, 23 Dec 2026 (afternoon): all 22 states
Official Lok Sabha seats / SC / ST (same MEA table, 2008 columns): UP 80/17/0; West Bengal 42/10/2; Tamil Nadu 39/7/0; Madhya Pradesh 29/4/6; Rajasthan 25/4/3; Orissa 21/3/5; Punjab 13/4/0; Chhattisgarh 11/1/4; Haryana 10/2/0; Delhi 7/1/0; Uttarakhand 5/1/0; Himachal 4/1/0; Meghalaya 2/0/2; Tripura 2/0/1; Goa 2/0/0; Mizoram 1/0/1; Sikkim 1/0/0.

Result of `core/check_reserved_seats.py`: parliamentary seat count, SC count and ST count match in all 22 states once two file quirks are allowed for: names cut off before the closing bracket (Punjab "FATEHGARH SAHIB (SC", Chhattisgarh "JANJGIR-CHAMPA (SC": the script now counts "(SC" and "(ST") and Maharashtra's Gadchiroli-Chimur, which has no tag at all and is counted by hand as ST. What this shows: the file's parliamentary groupings and reserved seats follow the 2008 order. What it does not show: that each assembly outline is in the right place.

Second check, `core/check_pc_population.py` (output `data/audit/pc_population_spread_2011_on_2008_outlines.csv`): Lok Sabha seats drawn in 2008 should hold roughly equal people (on 2001 counts, so 2011 drift is expected). Grouping our estimates by parliamentary seat: Bihar, Odisha, Madhya Pradesh, Chhattisgarh, Kerala and Himachal all sit within about ±20% of their state average; Uttar Pradesh 75 of 80, West Bengal 41 of 42, Maharashtra 42 of 48, Tamil Nadu 36 of 39. Large gaps are mostly big cities that grew fast between 2001 and 2011 (Bangalore North +72, Bangalore South -76, Mumbai North +48, Surat -56 because Surat city seats are missing, Kolkata Uttar -52). A pre-2008 map would not look like this. Still to look at: Kanpur (-54), Alwar (-52) and Bharatpur (+56) in Rajasthan, and Delhi, where two different seats carry the label "SOUTH DELHI" in the file, so Delhi's parliamentary labels cannot be trusted.

Not done: seat-by-seat definitions of the orders for the 17 wave 2 states, and the assembly-level reserved counts.

## Where the orders are
- Gujarat final order, reproduced as text with ward lists for the Ahmedabad and Surat city seats: https://deshgujarat.com/2012/08/11/sharing-the-final-delimitation-order-of-gujarat-and-its-background/ (a news site copy; get the Gazette original before relying on it).
- Bihar: the Chief Electoral Officer, Bihar, publishes an AC-wise comparison of pre- and post-2008 constituencies (PDF under ceoelection.bihar.gov.in, "Special Intensive Revision 2025").
- The 2008 orders were consolidated by the Election Commission; the Commission's orders took effect from 19 Feb 2008 for most states.

## Follow-up, 23 Dec 2026: the four odd seats explained
- Rajasthan (Alwar -52, Bharatpur +56): the parliamentary labels in the DataMeet file are wrong. The "BHARATPUR (SC)" group holds 12 seats, including Alwar Rural, Alwar Urban, Ramgarh and Rajgarh-Laxmangarh; "ALWAR" holds 4. Together the two have 16 seats and about 349,000 people per seat, which is normal. Not an outline problem; our assembly seat estimates do not use the label.
- Delhi: ten seats from different real parliamentary seats (Palam, Bijwasan, Kalkaji, Mehrauli, Badarpur and others) all carry the label "SOUTH DELHI". Same kind of label error. Delhi's parliamentary labels cannot be used.
- Kanpur (-54): a method limit, not an outline error. Kanpur Nagar district's ten seats hold 4.56M people against 4.58M in the Census, but the city seats come out small (Sishamau 54,000; Arya Nagar 97,000) and the seats around the city large (Maharajpur 1.23M). Each town is one shape spread evenly by area, so dense city centres are underestimated and neighbouring seats overestimated. Gujarat's missing city seats, Mumbai, Bangalore, Delhi and Kolkata are affected the same way.
- The explorer now warns on any seat above 1.5 or below 0.5 times the state average size (232 of 3,297 seats, 7%): Delhi 20, Maharashtra 34, Karnataka 29, Uttar Pradesh 24, Madhya Pradesh 16, West Bengal 15, Rajasthan 14, Gujarat 14 and others.
- Fix tried 24 Dec: centre-weighted spreading did not help (docs/TOWN_SPREAD_TEST.md). Still needed: ward polygons with Census ward populations, or a built-up or density raster.

## Update, 24 Dec 2026: Andhra Pradesh and Telangana (undivided), Jharkhand, Arunachal Pradesh, Manipur, Nagaland, Puducherry
Official Lok Sabha seats / SC / ST (MEA table, 2008 columns): undivided Andhra Pradesh 42/7/3; Jharkhand 14/1/5; Arunachal Pradesh 2/0/0; Manipur 2/0/1; Nagaland 1/0/0; Puducherry 1/0/0. `core/check_reserved_seats.py` matches all six. Manipur's ST seat (Outer Manipur) carries no "(ST)" tag in the file name, as with Maharashtra's Gadchiroli-Chimur, and is counted by hand. Telangana's 119 seats are the ten districts Adilabad, Hyderabad, Karimnagar, Khammam, Mahbubnagar, Medak, Nalgonda, Nizamabad, Rangareddi and Warangal; the other 175 seats are Andhra Pradesh, which matches the 2014 split. The Lok Sabha seat checks for Jharkhand, Arunachal, Manipur and Nagaland show the file follows the maps now in force; they are not 2008-order maps.
J&K: not checked; the outline file has the pre-2022 87-seat map, so it is held (docs/STATE_COVERAGE.md).

## Update, 24 Dec 2026: Jammu and Kashmir 2022 order
Order text: ECI, Final Notification of 5 May 2022 (Table A lists the 90 seats by district, Table B groups them into five parliamentary seats of 18). Our copy of Table A is `states/01/order_seats_2022.csv`, read through a web fetch of the ECI PDF (the shell cannot reach eci.gov.in); check it against the Gazette original before relying on it.
- Seat numbers 1 to 90, district of every seat, and SC/ST tags agree with the outline file for all 90 seats. The order has 9 ST (Gurez, Kangan, Kokernag, Mahore, Rajouri, Darhal, Thana Mandi, Suran Kote, Mendhar) and 7 SC (Ramnagar, Kathua South, Ramgarh, Bishnah, Suchetgarh, Marh, Akhnoor); the file has the same.
- 6 spelling differences (Bhaderwah/Bhadarwah, Channapora/Chanapora and similar) and 10 seats whose name in the outline file differs from the order: Rohama/Rafiabad (8), Tangmarg/Gulmarg (11), Kunzer/Wagoora-Kreeri (12), Sonwar/Lal Chowk (22), Zoonimar/Zadibal (24), Mahore/Gulabgarh (56), Kathua North/Jasrota (66), Bhalwal-Nagrota/Nagrota (77), Khour/Chhamb (82), Darhal/Budhal (86). The numbers and districts agree, so these look like later renamings that the outline file already uses; we have not yet found the renaming notification.
- Not done: comparing each seat's extent (tehsils and patwari circles in the order) with the outlines. The outlines are volunteer-drawn from a map picture, so this check matters most for J&K.

## Update, 24 Dec 2026: seat lists of all other states against the 2008 order
Source: the Election Commission's consolidated "Delimitation of Parliamentary and Assembly Constituencies Order, 2008" (Table A of each State's schedule), https://www.eci.gov.in/Documents/Delimitation/DelimitationofParliamentaryAssemblyConstituenciesOrder-2008(English).pdf, also on India Code. We read Table A through a web fetch of the PDF (the shell cannot reach eci.gov.in), so the seat lists in `states/<code>/order_seats_2008.csv` (seat number, name, reserved tag) are our extraction, not a copy of the Gazette: they should be checked against the Gazette original before anyone relies on them. 3,906 seats in 28 states and UTs (Puducherry added later on 24 Dec: 30 seats, 5 SC, matches the order summary; one name cut off in the file). Not done: Assam (own repo, 2023 order) and the tehsil, ward and village extents of every seat.
- Reserved counts. The SC and ST seat counts in our extraction equal the totals printed in the order's own summary table for every state checked (for example Andhra Pradesh 48 SC and 19 ST, Uttar Pradesh 85 SC, West Bengal 68 SC and 16 ST, Tamil Nadu 44 and 2, Maharashtra 29 and 25, Bihar 38 and 2, Karnataka 36 and 15, Kerala 14 and 2). That is a good sign the extraction is complete.
- Seat numbers. Every seat number in the order is in the outline file, with two exceptions: Gujarat's 20 city seats (45-56, 160-167) and Sikkim's seat 32 (Sangha, which is reserved for the Sangha community and has no territory, so nothing to draw). The outline file has no extra seats.
- Names. In 22 states the names differ only by spelling or by cut-off at 20 characters (for example Bellampalli/Bellampalle, Ponnuru/Ponnur). The explorer now shows the order's own name where we have it.
- Wrong or missing SC/ST tags in the outline file's names, which the explorer used before today:
  - Wrong tag: Uttar Pradesh seat 376 Jangipur carries "(SC)" in the file but the order does not reserve it; Kerala seat 133 Vattiyoorkavu carries "(SC)" but is general.
  - Wrong label: Tamil Nadu seat 70 is named "Vandavasi (SC)" in the file, a copy of seat 69; the order names it Gingee.
  - Tag missing in the name: Arunachal (59 ST seats), Nagaland (56), Manipur (19 ST and 1 SC), and single seats in Andhra Pradesh/Telangana, Gujarat (4 ST), Karnataka (Mahadevapura SC), Kerala (Chirayinkeezhu SC), Maharashtra (Nagpur North SC), Rajasthan (Kishanganj ST), Tamil Nadu (3 SC), Uttar Pradesh (Jakhanian SC), West Bengal (2 SC) and names cut off at 20 characters in Chhattisgarh, Mizoram and elsewhere.
  - Bug in our own explorer builder: it read "(Station)" in Ghanpur (Station) (SC), Telangana seat 99, as an ST tag. Fixed.
  The explorer now takes names and SC/ST tags from the order lists for all 27 states and UTs above. State-level SC and ST shares (from Census villages) did not use the tags, so no estimate changed.
- Jharkhand, Arunachal Pradesh, Manipur and Nagaland: the consolidated 2008 document carries the older (1976-order) lists for these, which are the maps still in force and the ones in our file.

## Update, 24 Dec 2026: Andhra Pradesh and Telangana, seat extents (mandals) against the outlines
What we did: took the mandal lists of all 294 seats from Schedule III, Table A of the 2008 order (read through a web fetch as a name index, so mandal names only, no ward or block numbers; saved in `states/28/` and `states/36/` as `order_extents_2008_mandals.csv`). We matched them by name, within the same district, to the Census 2011 sub-districts (mandals), and asked how much of each mandal's rural population our estimate puts in a seat that the order lists it under. Script: `core/check_extents_mandals_ap.py`; per-seat result: `extent_check_mandals.csv` in each state folder.
- 1,099 Census mandals matched by name within their district; 59 did not (names changed or mandals created after the order's 15 Feb 2004 baseline). In the matched mandals 92.4% of rural people sit in a seat the order lists them under. For the 238 seats with enough matched people the median is 93.6%, 61 seats are under 90% and 2 under 70%.
- The remaining gap is mostly the outlines' edges cutting through mandals (the order assigns whole mandals, our outlines are redrawn and approximate), plus mandal names that repeat in a district.
- Cases that look like outline or labelling errors to check by hand: Nawabpet mandal (Rangareddi; order seat 53 Chevella, outline puts 79% in seat 55 Vikarabad); Pellakur mandal (Nellore; order seat 240 Sullurpeta, 72% in seat 288 Satyavedu); Rajahmundry Rural mandal (order seat 170, 81% in seat 168 Rajanagaram, though the city overlap may explain part); Rowthulapudi mandal (order seat 155, 58% in seat 154 Tuni). Jami mandal splits 50/50 between seats 135 and 138, as the order does (12 of its villages go to seat 135).
- Not covered: the city seats (Hyderabad, Vijayawada, Visakhapatnam, Guntur, Nellore, Kurnool, Warangal and others, listed by ward) and village lists inside split mandals. Order mandals are from 2004 and Census mandals from 2011, so the match is by name only.

## Update, 24 Dec 2026: seat extents (taluks, tehsils, blocks) for Karnataka, Maharashtra, Tamil Nadu, Gujarat, Odisha
Same method as Andhra Pradesh and Telangana, now with the general script `core/check_extents_subdistricts.py`: unit names from Table A of the 2008 order (name index only, read through a web fetch; saved as `states/<code>/order_extents_2008_units.csv`) are matched by name to Census 2011 sub-districts, inside the seat's district where the outline file names districts, and we ask how much of each unit's rural population our estimate puts in a seat the order lists it under. Per-seat results: `extent_check_units.csv`.

| State | Units matched / not matched | Rural people in a listed seat | Median seat | Seats under 90% / under 70% |
|---|---|---|---|---|
| Karnataka | 160 / 16 | 95.5% | 98.9% | 7 / 6 (of 173) |
| Maharashtra | 337 / 16 | 97.5% | 98.4% | 6 / 1 (of 210) |
| Gujarat | 206 / 16 | 97.2% | 97.8% | 2 / 1 (of 137) |
| Tamil Nadu | 189 / 24 | 94.1% | 98.2% | 19 / 10 (of 185) |
| Odisha | 240 / 226 | 89.6% | 95.8% | 39 / 15 (of 133) |

What the gaps mostly are: spelling differences between the order and Census (Chikodi/Chikkodi, Chitapur/Chittapur, Homnabad/Humnabad, Tirupattur/Tirupathur) that our name match handles only when close enough; units that several seats share; and outline edges cutting through whole units. Odisha is the weakest check because the order lists many blocks while Census sub-districts are tahasils, so half the units could not be matched. A few cases that look real and are worth checking by hand: Kuthalam (Tamil Nadu, order seat 161, outline puts 82% in seat 162), Kamuthi (order seat 209, 73% in seat 212), Tirupathur (order seat 50, 53% in seat 49), Mundargi (Karnataka, order seat 65, 58% in seat 67), Balangir (Odisha, order seat 68, 70% in seat 66).

Not covered: city and ward seats (Bengaluru, Mumbai, Chennai, Ahmedabad, Surat, Vadodara and others), because the order lists wards. Not in the files: Tamil Nadu seat 71 and the start of 212 (the fetch cut off); Gujarat city seats. The unit lists come from a web fetch that summarised the order, so a few lines may be wrong; every figure here should be rechecked against the Gazette. Still to do: Bihar, Kerala, Madhya Pradesh, Rajasthan, Uttar Pradesh, West Bengal and the smaller states.

## Update, 24 Dec 2026 (second batch): Bihar, Kerala, Rajasthan, Madhya Pradesh, West Bengal, Uttar Pradesh
Same method and script as above (`core/check_extents_subdistricts.py`; files `order_extents_2008_units.csv` and `extent_check_units.csv` in each state folder).

| State | Units matched / not matched | Rural people in a listed seat | Median seat | Seats under 90% / under 70% |
|---|---|---|---|---|
| Kerala (taluks) | 61 / 2 | 98.6% | 99.2% | 2 / 1 (of 116) |
| West Bengal (blocks) | 326 / 15 | 94.6% | 96.3% | 35 / 6 (of 242) |
| Bihar (blocks) | 492 / 42 | 94.6% | 96.2% | 21 / 7 (of 232) |
| Rajasthan (tehsils) | 227 / 16 | 94.9% | 96.2% | 24 / 1 (of 179) |
| Madhya Pradesh (tehsils) | 258 / 84 | 93.0% | 96.0% | 32 / 8 (of 191) |
| Uttar Pradesh (tehsils), seats 1-348 only | 250 / 62 | 92.8% | 96.4% | 47 / 19 (of 313) |

Things to know:
- Kerala is a weak test: the order lists whole taluks and many seats share one taluk, so almost any outline passes.
- Bihar seats 199-202 (Brahampur, Buxar, Dumraon, Rajpur) disagree as a block: Simri, Kesath, Chausa, Chaugain and Itarhi all land one seat away from where the extracted order text puts them. This looks like a shift in how the order lines were read for these four seats, not a mistake in the outlines, but it needs the Gazette to settle.
- Madhya Pradesh: Sihora (order seat 102, outline 94) and Majholi (order seat 95, outline 94) look like the same kind of misreading around seats 91-102. MP seats 205-208 (Indore city, ward-built) had no outline until 24 Dec 2026; they now take Susewind's 2014 shapes (patch `mp_204_208_indore_susewind_2014.geojson`). The order lists them by ward, so the sub-district check cannot score them (seat 208 scores 100% only because one unit is listed); their ward lists stay untested.
- Uttar Pradesh: seats 349-403 were not read (the fetch cut off), and Lucknow, Kanpur, Agra, Allahabad and other city seats are ward-based. The tehsils that the order splits between several seats ("Sadar" tehsils such as Gorakhpur, Sultanpur, Pratapgarh; Saharanpur; Rampur Maniharan) show low agreement because the order lists them under only some of their seats, so those flags are mostly a limit of the method.
- West Bengal: Kolkata and other municipality seats are not checkable; Midnapore block splits 47/46 between seats 228 and 236 on our outlines.
- The unit lists come from a web fetch that summarised the order; treat each figure as a first pass and recheck against the Gazette.

## Update, 24 Dec 2026 (third batch): Haryana, Punjab, Himachal Pradesh, Uttarakhand, Chhattisgarh, Goa, and Uttar Pradesh completed
| State | Units matched / not matched | Rural people in a listed seat | Median seat | Seats under 90% / under 70% |
|---|---|---|---|---|
| Punjab | 60 / 17 | 95.8% | 97.0% | 7 / 0 (of 88) |
| Chhattisgarh | 97 / 51 | 95.3% | 97.7% | 5 / 1 (of 78) |
| Haryana | 58 / 16 | 95.0% | 96.9% | 10 / 1 (of 76) |
| Goa | 11 / 0 | 93.4% | 98.5% | 1 / 1 (of 12) |
| Uttarakhand | 69 / 9 | 92.9% | 97.9% | 11 / 3 (of 65) |
| Himachal Pradesh | 87 / 29 | 92.2% | 98.4% | 7 / 5 (of 62) |
| Uttar Pradesh (all 403 seats read) | 287 / 25 | 93.1% | 96.4% | 53 / 18 (of 362) |

Possible real differences to look at: Pangi (HP, order seat 2, outline seat 1), Shimla (HP, order seat 63, outline 64 and 62), Ghansali (Uttarakhand, order seat 12, outline seat 9), Kotdwara (order 41, outline 36). Seat 16 of Chhattisgarh (Maem) had no extent in the text we could read. Punjab, Haryana and Uttarakhand lists were read in one pass and look plausible but are unverified.

Not checked, and why: Delhi and Puducherry (wards and communes, not sub-district units); Jharkhand, Arunachal Pradesh, Manipur and Nagaland (the order carries the older 1976 lists, which are in a different unit system from Census 2011); Tripura, Meghalaya, Mizoram and Sikkim (not read yet); Assam (the 2023 order is a separate document, checked in the Assam repo).

## Update, 24 Dec 2026 (fourth batch): Meghalaya, Mizoram, Sikkim, Tripura
Unit lists read from Table A of the 2008 order and saved as `order_extents_2008_units.csv` (Meghalaya 60 seats, Mizoram 40, Sikkim 31 of 32 (seat 32 Sangha has no territory), Tripura 60). Results, with how far each can be trusted:
- Meghalaya (blocks): 37 of 39 units matched; 92.9% of rural people in a listed seat; median seat 97.4%; 13 of 49 seats under 90%. Tikrikilla block: order seats 44 and 45, outline puts 61% in seat 40.
- Mizoram (blocks): 22 of 29 matched; 90.4%; only 8 seats have enough matched people to score, so this is a thin check. North Thingdawl block splits between seats 4 and 6 in the order, but the outline puts 85% in seat 4.
- Sikkim: the order lists sub-divisions and towns, so only 9 units and 3 scored seats; 84.7%. Ravong splits 43% seat 9, 35% seat 15 on our outlines. Not a meaningful check.
- Tripura: the order lists gram panchayats and village committees inside sub-divisions, not Census blocks. We reduced each seat to its sub-division, so only 4 of 40 Census units matched and the 98.7% figure covers 7 seats; treat it as no check. A real check needs the village-level lists matched to Census village codes.

## Update, 24 Dec 2026: Delhi and Ahmedabad ward files tried, no check possible
We looked at DataMeet's municipal ward files (github.com/datameet/Municipal_Spatial_Data, CC BY-SA 2.5 India for Delhi, CC BY 4.0 for the rest) as a way to check the ward-based city seats.
- Delhi: the file has 290 features (the 272 MCD wards of the 2007 delimitation plus cantonment charges). The 2008 order defines Delhi's seats by 2001 Census wards and enumeration blocks, not MCD wards, so the two cannot be matched without a crosswalk we do not have. Not used.
- Ahmedabad: the file has 48 wards with a different numbering from the 43 AMC wards the order uses for seats 44-56 (`states/24/order_city_seats_wards_2008.csv`), so seats cannot be built from it. Not used. Surat is not in the repository.
- Still open: Delhi, Puducherry, Jharkhand, Arunachal Pradesh, Manipur, Nagaland, and the Gujarat city seats. Each needs a ward or census-ward crosswalk, or the older 1976 unit lists, which we do not have.

## Update, 24 Dec 2026: flagged mismatches followed up
- Bihar seats 199 to 202: re-read Table A (windows 100,000 to 200,000 of the ECI PDF); our unit lists were right, and Wikipedia's pages for Brahampur, Buxar and Rajpur quote the same blocks. So this is an outline error, not a misreading. In the DataMeet outline, Simri sits 98% in seat 200, Chausa 98% in 202, Itarhi 96% in 201, and Chaugain, Kesath and Chakki 97 to 100% in 199.
- Madhya Pradesh seats 91 to 102: re-read (window 300,000 to 400,000); lists correct. The outline's seat 94 contains the Bahoriband, Rithi, Majholi and Sihora blocks (626,459 rural people). The order puts Majholi in seat 95 and Sihora in seat 102. Outline error.
- Both are recorded in `DATA_GAPS.md`. The Tamil Nadu "Tirupathur" mismatch is partly a name clash (Vellore seat 50 vs Sivaganga seat 185); the rest of the list was not re-read and stays open.

## Update, 24 Dec 2026: Gujarat city seats from Census ward tables
Search for ward boundaries in the order's 2008 numbering found none: open files are OpenCity's 48 Ahmedabad wards (CC0), a 30-ward Surat map (MIT, datta07, today's wards), a Surat 2021 shapefile listed by NIUA, and ML Infomap's 2008 seat boundaries, which are licensed to Stanford and Princeton users only.
Instead, the Census 2011 ward tables give people, SC and ST counts for Ahmedabad wards 1 to 43 and Surat wards 1 to 66. We take those numbers to be the same wards the order lists. Supporting checks: Surat's order lists (seats 159 to 167) use each of wards 1 to 66 exactly once; Ahmedabad's lists use 1 to 43 once each except ward 42, which belongs to a seat outside 44 to 56; seat totals run 239,000 to 355,000 in Ahmedabad and 250,000 to 444,000 in Surat against a state average near 332,000; SC share is highest in the two SC-reserved Ahmedabad seats (Danilimda 21.7%, Asarwa 17.5%). Results in `states/24/city_seats_from_wards_2011.csv`.
Limits: ward numbers were matched by number only (no boundaries to confirm); seats 54, 55, 56 are lower bounds because villages and an outgrowth ward named in the order cannot be separated (Census wards 44 to 57 hold the extension areas); religion is not published by ward. Surat East's ward list (1, 2, 3, 5, 8, 9, 10, 11, 12, 30) comes from the order's text as quoted by Wikipedia and a Scribd copy, and should be checked against the Gazette.

## Update, 24 Dec 2026: Jharkhand (1976-order lists in the consolidated document)
Schedule XIII of the consolidated 2008 order carries the older lists for Jharkhand's 81 seats, written as police stations (thanas) inside sub-divisions, plus gram panchayats, Ranchi and Jamshedpur wards and a few villages. We kept the police station names (`states/20/order_extents_2008_units.csv`; read through a web fetch summary, so recheck against the Gazette) and matched them by name to Census 2011 blocks with `core/check_extents_subdistricts.py`. Many police stations do not share a block name: 125 Census sub-districts matched, 134 did not, so only 14.2 million rural people are scored (about half). Of these, 94.0% sit in a seat the order lists them under; median seat 95.3%; 79 seats scored. Under 70%: seats 14, 23, 32, 34, 39, 40, 41, 43, 48, 57, 63. Most are city or coal-belt seats (Dhanbad, Bokaro, Jamshedpur, Ranchi) where the order splits a police station by gram panchayat or ward, which this check cannot follow. Treat the score as a coarse check. Per-seat results: `states/20/extent_check_units.csv`.

Not done, and why:
- Nagaland: the schedule (XXI) lists villages by circle, with references as of 1 August 1978; there is no Census sub-district level to compare with. Needs village-name matching against SHRUG village names.
- Arunachal Pradesh and Manipur: schedules not located in the consolidated document in this pass.
- Delhi: schedule not located in the windows read; the order defines seats by 2001 Census wards and enumeration blocks, which has no 2011 crosswalk.

## Update, 24 Dec 2026 (later): Arunachal Pradesh, Manipur, Nagaland, Delhi
Where they sit in the consolidated 2008 order: Schedule IV Arunachal Pradesh, XVIII Manipur, XXI Nagaland, XXXI NCT of Delhi (all read through a web fetch summary; recheck against the Gazette). Unit lists are saved as `order_extents_2008_units.csv` (circles, sub-divisions) or `order_villages_*.txt` (village names) in each state folder.

- **Arunachal Pradesh** (60 seats, circle names): 100 Census sub-districts matched, 88 not (the Census has more circles than the old lists). 88.7% of rural people in matched circles sit in a seat the order lists them under; 59 seats scored, median 96.2%. Low: seats 13 (62%), 23 (54%), 47 (59%). Seats listed only by village names inside a circle (10, 11, 16, 17, 30, 31, 37, 38, 43, 52, 53, 55 to 57) are scored by their circle only, so they prove little. Results: `states/12/extent_check_units.csv`.
- **Manipur** (hill seats 40 to 60 only): the order lists sub-divisions for the hills and numbered revenue circles or Imphal wards for the valley, which have no Census equivalent, so seats 1 to 39 are not checked. 24 Census sub-divisions matched; 81.1% of rural people in them sit in a listed seat. Weak: seat 47 (26%), 48 (49%), 50 (50%), all in the Sadar Hills and Mao-Maram area where the order moves villages between seats by appendix lists. Results: `states/14/extent_check_units.csv`.
- **Nagaland** (seats 43 to 60 only, villages): the order lists villages by circle, with territory as of 1978. Seats 1 to 42 were summarised by circle in the fetch, without village names, so they are not checked. New script `core/check_villages_by_name.py` matches listed names to unique SHRUG village names (exact or fuzzy) and asks which outline seat holds the village. 146 of about 330 names matched; 71.2% sit in the seat the order lists. Per seat counts are small (2 to 15). Low: seats 48, 51, 56, 58. Results: `states/13/village_name_check.csv`.
- **Delhi** (villages and census towns only): the order defines seats by 2001 Delhi Municipal Corporation ward numbers and enumeration blocks, which have no polygons here, so the 40-odd urban seats cannot be checked. For the fringe seats it also lists census towns and villages: 195 listed names matched a unique SHRUG village, 89.7% sit in the seat the order lists (175 of 195). Seats with some mismatches: 7 Bawana (2 of 23), 34 Matiala (4 of 31), 46 Chhatarpur (2 of 16), 54 Okhla, 66 Ghonda and 69 Mustafabad (2 of 3 each). Results: `states/07/village_name_check.csv`.

## Update, 24 Dec 2026: how far the order text can be trusted
All unit lists in `states/*/order_extents_2008_*.csv` were read from the ECI consolidated 2008 order through a web fetch that returns a summary of each page window, not the page text. A summary can drop, shorten or reorder names. Two tests, neither a substitute for reading the Gazette:

1. **Spot check against the text.** Seats with no listed unit matching any Census name were looked at. Bihar 62 (Purnia) and 186 (Danapur) turned out to be shortened names in our list; the order says "Purnia East" and "Danapur-Cum-Khagaul". Corrected; both seats now score (92% and 95%) and Bihar overall is 95.4%. Other seats in this group (Gujarat 34, 65, 90, 173; Madhya Pradesh 20, 48, 89, 182, 190; Maharashtra 2, 209 to 215, 225; Karnataka 35, 72 to 74, 200 and others) are probably the same kind of name problem, spelling or renaming, and are not scored. They are not in the explorer's extent score.
2. **Completeness check** (`core/check_order_lists_complete.py`, no outline needed): how much of each state's rural population sits in Census sub-districts that no seat's list names. Low (a few percent) for Bihar 3.8%, Gujarat 4.0%, Maharashtra 3.0%, Karnataka 1.7%, Kerala 1.3%, Tamil Nadu 3.6%, Rajasthan 3.5%, Uttar Pradesh 4.2%, West Bengal 4.7%. High for Odisha 36% (the order lists blocks and tahasils, Census has "Bhadrak Rural", "Dhenkanal Sadar" and similar), Chhattisgarh 22%, Madhya Pradesh 14% (tehsils created after the order, such as Deosar, Barwaha, Khalwa, Punasa), Himachal 16%, Mizoram 19% and the older-list states Jharkhand 29%, Arunachal 38%, Manipur 43%. High values are mostly naming and vintage differences between the 2008 order and the 2011 Census, but a missed line cannot be ruled out without the original text.

What would settle it: the Gazette or the ECI PDF read as text by a program (pdftotext), not through a summary. The ECI PDF is about 1 MB; this workspace cannot reach eci.gov.in, so someone has to download it and add it to the repository's inputs. With the file, every list can be extracted exactly, and the 2008 order seat lists can be re-run in minutes.

## Exact order text vs summary-based lists (24 Dec)

The full 2008 order PDF (`data/order_2008/`) was read directly and the Census 2011
sub-district names found in each seat's text were compared with the earlier lists
(built from web summaries). Share of rural people sitting in a seat that the order lists them under:

| State | earlier list | exact text | exact text + earlier list where none found |
|---|---|---|---|
| Madhya Pradesh | 93.7 | 94.3 | 94.1 |
| Haryana | 95.0 | 95.2 | 95.2 |
| Himachal Pradesh | 92.2 | 96.3 | 95.7 |
| Goa | 93.4 | 98.2 | 98.2 |
| Mizoram | 90.4 | 93.8 | 93.8 |
| Bihar | 95.4 | 95.3 | 95.0 |
| Gujarat | 97.2 | 97.2 | 95.3 |
| Maharashtra | 97.5 | 97.4 | 97.2 |
| Karnataka | 95.5 | 95.4 | 95.3 |
| Kerala | 98.6 | 96.2 | 95.5 |
| Tamil Nadu | 94.1 | 93.2 | 93.0 |
| Odisha | 89.6 | 87.7 | 86.3 |
| Rajasthan | 94.9 | 94.9 | 94.3 |
| Uttar Pradesh | 93.1 | 92.3 | 92.3 |
| Chhattisgarh | 95.3 | 93.8 | 93.8 |
| Punjab | 95.8 | 95.5 | 94.8 |
| Uttarakhand | 92.9 | 93.1 | 91.2 |
| Meghalaya | 92.9 | 92.0 | 92.0 |
| Jharkhand | 94.0 | 94.0 | 93.7 |
| Arunachal Pradesh | 88.7 | 85.4 | 87.4 |
| Manipur | 81.1 | 59.8 | 65.1 |

Findings:
- The earlier summary-based lists were already close to the order text (for Bihar only 1 of 622 listed names was absent from the text).
- Scores barely move, because the limit is matching the order's village, circle and ward names to Census 2011 sub-districts, not the lists themselves. In Manipur, Orissa, West Bengal, Karnataka and Maharashtra many seats name only tehsil parts, circles or wards that Census 2011 does not carry as units.
- The lists were replaced only where the exact text scored at least as well (Madhya Pradesh, Haryana, Himachal Pradesh, Goa, Mizoram; exact text with the earlier list as fallback). Other states keep their earlier lists.
- West Bengal's merged run produced no score and is left unchanged.
- Next: match village and ward names directly (as done for Nagaland and Delhi) for the seats with no Census-named unit.

## Village-name matching from the order PDF (24 Dec)

`core/build_order_villages.py` cuts each seat's text into candidate village names; `core/check_villages_by_name.py` matches names that are unique in the state to SHRUG village shapes and locates them in the outline seats. Coarse check (names are split automatically, wards and towns are not villages).

| State | seats | names matched | inside the listed seat |
|---|---|---|---|
| Nagaland (all 60) | 60 | 617 | 73.7% |
| Arunachal Pradesh | 60 | 318 | 48.4% |
| Manipur | 60 | 164 | 23.2% |

Nagaland seats 1-42 are now covered (earlier only 43-60). Arunachal and Manipur score low: many seats list towns, wards or circles, and the Manipur outline may follow different seat boundaries from this text (seat 60: 85 names, none inside). Not yet explained; treat as unresolved, not as evidence of a boundary error. Files: `states/12|13|14/order_villages_2008text.txt`, `village_name_check_orderpdf.csv`.

### Manipur follow-up (24 Dec)

The low Manipur score was partly a text-cutting fault: seat 60's table text runs on into the order's Appendix, and many hill seats list their villages only there ("villages in X sub-division included in NN constituency"). `core/build_manipur_appendix_villages.py` cuts seat 60 off at the Appendix and gives each appendix block's villages to the seat it names. Result: 306 names matched, 39.9% inside the listed seat (before: 23.2%). Still low. Seat-by-seat, hill villages in seats 30-34 land in seats 35-36 and valley names often land in a neighbouring seat, so the order's village lists and the DataMeet Manipur outline disagree, or the many repeated village names are matched to the wrong place. Unresolved; no outline change is made on this evidence.

### Why Arunachal and Manipur score low on the village-name check (24 Dec)

`core/check_village_distance.py` measures how far each matched village lies from the seat the order lists it under.

| State | matched | inside listed seat | within 5 km | within 10 km | within 25 km | in no seat at all |
|---|---|---|---|---|---|---|
| Nagaland | 617 | 73.7% | 94.2% | 97.2% | 99.4% | 0 |
| Arunachal Pradesh | 318 | 48.4% | 65.7% | 78.0% | 86.8% | 18 |
| Manipur | 306 | 39.9% | 74.2% | 85.0% | 93.1% | 18 |

Reading: seat numbers agree (listed villages land in the right seat or its neighbour, e.g. Arunachal 1-2, 10-11, 52-53), so this is not a numbering error. The low scores come from rough outline edges in these hill states (some villages fall in gaps between seats: 18 each) and from 2011 village points that sit near seat borders. In Arunachal two thirds, and in Manipur three quarters, of the misses are within 5 km of the right seat. Treat the seat borders in these two states as approximate at the 5-10 km scale. Nothing in this test calls for changing a seat's outline.

## Hand-checked outline mismatches (24 Dec, exact order text)
`core/inspect_unit.py` shows, for one Census unit, the seats the order lists it under and where the outline puts its rural people.

Real outline errors, patched (see `data/outlines/SOURCE.md`): Pangi (HP: Churah to Bharmour, 18,868 people), Nawabpet (Rangareddi: Vicarabad to Chevella, 41,283), Pellakur (Nellore: Satyavedu to Sullurpeta, 34,455), Rowthulapudi (East Godavari: Tuni to Prathipadu, 55,235). Himachal seat 1 Churah fell from 122,567 to 103,700 people and Bharmour rose from 76,585 to 95,453.

Not errors (the order itself splits the unit, or the unit system differs):
- Shimla (HP): the order lists Shimla tehsil in seats 59, 62, 63, 64; the outline puts 61% in 64 and 37% in 62.
- Ghansali and Kotdwara (Uttarakhand): the order gives most of Ghansali tehsil to seat 9 and only three circles to seat 12; Kotdwar tehsil is split between seats 36 and 41 (outline 56% / 44%).
- Kamuthi and Mundargi: listed in two seats each, the outline's split follows.
- Kuthalam (TN): carved out of the 2008 Mayiladuthurai taluk later; the order splits that taluk between seats 161 and 162.
- Tirupathur (TN, Vellore): order splits Tiruppattur taluk between seats 49 and 50; outline 53% / 46%.
- Balangir (Odisha): the order lists blocks (Balangir block to seat 68, Loisingha block to 66); the Census unit is the whole tahasil.
- Rajahmundry Rural: city overlap, not a clear error.
Still open: Tikrikilla block (Meghalaya, outline 61% in seat 40; the order's list for 44 and 45 uses village names), North Thingdawl (Mizoram).

## Village-level checks: Meghalaya, Mizoram, Delhi (24 Dec)

Same method as for Nagaland, Arunachal and Manipur (`core/build_order_villages.py`, `check_villages_by_name.py`, `check_village_distance.py`); lists and results in `states/<code>/order_villages_2008text.txt` and `village_name_check_orderpdf.csv`.

| State | names matched | inside listed seat | within 5 km |
|---|---|---|---|
| Meghalaya | 243 | 68.3% | 86.0% |
| Mizoram | 680 | 86.6% | 96.6% |
| Delhi (villages and census towns) | 152 | 90.1% | 100% |

- **North Thingdawl block (Mizoram):** resolved. Seats 4, 5 and 6 list its villages by name; 15 of 15, 6 of 7 and 18 of 18 matched names fall in the right seat. The earlier 85% concentration in seat 40 came from comparing at block level; at village level the outline follows the order.
- **Tikrikilla block (Meghalaya):** unresolved, weak evidence. The order gives the block (by Gram Sevak circles) to seats 44 and 45 only, and lists none of it under seat 40, yet the outline puts 61% of its rural people in Bajengdoba (40). Only a few circle names match village names (seat 44: 4 of 8 land in seat 40, 3 in 44; seat 45: 2 of 6 in 45, 2 in Phulbari 46). Circle names are not village names, so no patch is made; the block is flagged for a ward/circle map.
- **Delhi:** same result as the earlier check (89.7% then, 90.1% now, all misses within 5 km). Seats 54 and 68 have only three matched names each. The **ward lists** (MCD ward numbers, NDMC charges and election blocks of the 70 seats) cannot be checked: no ward polygons or ward populations for the 2007 MCD wards are in the repo, and Census 2011 carries no ward table for Delhi's urban areas. Needs a ward boundary file supplied by hand.

## Delhi ward files tried (24 Dec)

Two ward files were supplied, and neither holds the wards the 2008 order lists:
- `wards_delhi.geojson` (bharatlas; 252 features, 250 with an AC label): the 2022 MCD delimitation (250 wards, `Zone2022`), with Census-based `TotalPop`, total 16.42 M (Delhi is 16.79 M; NDMC and Cantonment are outside MCD).
- Hindustan Times Labs `shapefiles` repo (MIT licence), `city/delhi/ward`: 272 wards of the 2017 delimitation, traced from State Election Commission maps. Its Delhi assembly layer is another copy of the DataMeet-type seats.
The order's lists use the 2007 MCD ward numbers (and NDMC charges), which do not match either numbering, so the order's ward lists still cannot be checked.

What the 2022 file does allow: an outside check of the seat outlines. 206 of 250 wards (82.4%, population-weighted the same) have their interior point inside the seat their AC label names, and all 44 misses are in a neighbouring seat. That fits wards drawn to follow seats loosely, and it agrees with the DataMeet Delhi outlines; the unions of wards match the seat shapes only roughly (median overlap 0.58), so ward totals cannot replace the seat estimates. Seat totals by AC label differ from ours by a median factor 0.93 (10th to 90th percentile 0.47 to 1.73), which is within what such non-nested wards and the missing NDMC/Cantonment areas explain. No change made to Delhi. The ward file is not stored in the repo (no licence stated); script: `core/check_delhi_wards_2022.py`. Credit: bharatlas and Hindustan Times Labs for the files examined.

### Delhi: the order's wards are not the 2007 wards (24 Dec)

Reading the order text: its Delhi lists use "DMC-Ward No." numbers that run only from 1 to 134 (133 distinct numbers, 60 of them listed under more than one seat, many "(Part)" cut by 2001 Census enumeration-block numbers). That is the older 134-ward numbering, not the 272 wards of the 2007 delimitation. A suggestion to rebuild "2007 ward polygons" from the 2007 Gazette therefore would not help: the order's ward lists cannot be mapped to them, and the 2008 seat shapes were not made by dividing seats into wards. The Census 2011 ward table (Population Finder, `DMC (U) (Part)` rows, 289 rows, numbers 1-264, 11.03 M people) uses another numbering again: 104 of its numbers occur in the order's list, 29 order numbers are absent from it. A ward-sum test like Gujarat's is not possible. Delhi stays checked by village and census-town names (90.1%) and the 2022 ward file (82.4%).

## Odisha, Jharkhand names and Meghalaya Tikrikilla (24 Dec)

- **Meghalaya, Tikrikilla block: outline error, patched.** Searching the order's names inside the block only (201 Census villages) settles it: the outline holds 105 of them in Bajengdoba (40), 92 in Raksamgre (44) and 4 in Tikrikila (45). Villages the order names under seat 44 (Bondukmali, Naguapara, Hatogaon, Lower Khongrapara) and the town Tikrikilla itself, which gives seat 45 its name, lie inside seat 40. Seats 40 / 44 / 45 had 88,528 / 24,185 / 29,389 people; after the patch 53,345 / 41,848 / 46,911 (state average 49,000). Meghalaya extent score 92.0% to 92.7%. The 44/45 split is approximate (`data/outlines/SOURCE.md`).
- **Odisha names:** fuzzy spelling matching of block/tahasil names (`FUZZY=1 build_order_units.py`) changed nothing (87.7% to 87.5%): the order lists blocks and gram panchayats, Census tahasils have other boundaries, and no block-to-village table is available here. Gram panchayat and block names matched to village names (548 names): 80.7% inside the listed seat, 85.6% within 5 km. Weak seats (13 Rajgangpur, 107 Puri, 126 Khalikote, 142 Kotpad) trace to common village names found elsewhere, not to a boundary error. Seats 34-36, 42 and 43 list too few names to test. No outline change.
- **Jharkhand names:** the 1976 lists use police stations; their names are not village names. Name matching (231 names) gives 45.9% inside the listed seat, 62.8% within 5 km: not informative, not used. Fuzzy unit matching changed the sub-district score 94.0% to 94.4% only. The weak seats (23, 32, 36, 55, 57) stay unresolved; they need a police-station boundary map.
