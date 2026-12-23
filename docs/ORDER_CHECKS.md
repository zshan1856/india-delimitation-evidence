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
- Fix to try later: spread town people by ward or by built-up area instead of evenly over the town shape (needs ward polygons or a built-up layer).

## Update, 24 Dec 2026: Andhra Pradesh and Telangana (undivided), Jharkhand, Arunachal Pradesh, Manipur, Nagaland, Puducherry
Official Lok Sabha seats / SC / ST (MEA table, 2008 columns): undivided Andhra Pradesh 42/7/3; Jharkhand 14/1/5; Arunachal Pradesh 2/0/0; Manipur 2/0/1; Nagaland 1/0/0; Puducherry 1/0/0. `core/check_reserved_seats.py` matches all six. Manipur's ST seat (Outer Manipur) carries no "(ST)" tag in the file name, as with Maharashtra's Gadchiroli-Chimur, and is counted by hand. Telangana's 119 seats are the ten districts Adilabad, Hyderabad, Karimnagar, Khammam, Mahbubnagar, Medak, Nalgonda, Nizamabad, Rangareddi and Warangal; the other 175 seats are Andhra Pradesh, which matches the 2014 split. The Lok Sabha seat checks for Jharkhand, Arunachal, Manipur and Nagaland show the file follows the maps now in force; they are not 2008-order maps.
J&K: not checked; the outline file has the pre-2022 87-seat map, so it is held (docs/STATE_COVERAGE.md).

## Update, 24 Dec 2026: Jammu and Kashmir 2022 order
Order text: ECI, Final Notification of 5 May 2022 (Table A lists the 90 seats by district, Table B groups them into five parliamentary seats of 18). Our copy of Table A is `states/01/order_seats_2022.csv`, read through a web fetch of the ECI PDF (the shell cannot reach eci.gov.in); check it against the Gazette original before relying on it.
- Seat numbers 1 to 90, district of every seat, and SC/ST tags agree with the outline file for all 90 seats. The order has 9 ST (Gurez, Kangan, Kokernag, Mahore, Rajouri, Darhal, Thana Mandi, Suran Kote, Mendhar) and 7 SC (Ramnagar, Kathua South, Ramgarh, Bishnah, Suchetgarh, Marh, Akhnoor); the file has the same.
- 6 spelling differences (Bhaderwah/Bhadarwah, Channapora/Chanapora and similar) and 10 seats whose name in the outline file differs from the order: Rohama/Rafiabad (8), Tangmarg/Gulmarg (11), Kunzer/Wagoora-Kreeri (12), Sonwar/Lal Chowk (22), Zoonimar/Zadibal (24), Mahore/Gulabgarh (56), Kathua North/Jasrota (66), Bhalwal-Nagrota/Nagrota (77), Khour/Chhamb (82), Darhal/Budhal (86). The numbers and districts agree, so these look like later renamings that the outline file already uses; we have not yet found the renaming notification.
- Not done: comparing each seat's extent (tehsils and patwari circles in the order) with the outlines. The outlines are volunteer-drawn from a map picture, so this check matters most for J&K.
