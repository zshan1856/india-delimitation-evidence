# Source: Jammu and Kashmir assembly outlines, 2022 order

`jk_assembly_2022.geojson` holds the 90 assembly seats of the Union Territory of Jammu and Kashmir under the Delimitation Commission's final order of 5 May 2022 (43 seats in Jammu division, 47 in Kashmir; 9 ST and 7 SC).

- Outlines: made by **Shijith Kunhitty (@shijithpk)** and published at https://github.com/shijithpk/2024_maps_supplement (file `j_and_k_assembly_new_borders.geojson`, update of 9 Aug 2024), released under the Unlicense. Per that repository's README the file is based on the map PDF on the J&K Chief Electoral Officer's website and a GeoJSON from the NIC map server (webgis1.nic.in), with seat numbers and names corrected against the government PDF.
- We kept the English seat name, district, reserved tag and seat number. We dropped the Hindi and Urdu names (the author says they were machine-generated) and the extra feature 9999 (the part of J&K administered by Pakistan).
- The order itself: ECI, "Delimitation of Constituencies in Union Territory of Jammu & Kashmir, Final Notification", 5 May 2022, https://www.eci.gov.in/files/file/14157-delimitation-of-constituencies-in-union-territory-of-jammu-kashmir-%E2%80%93-final-notification-%E2%80%93-regarding/
- Checks done here: 90 seats, numbers 1 to 90 once each, district counts, reserved counts. Not yet done: a seat-by-seat comparison of the outlines with the order's tehsil and patwari-circle text.
- These are outlines redrawn by a volunteer from a map picture, not the official boundary file. Treat edges as approximate.

# Source: per-seat patches (data/outlines/patches/)

Files here replace the shape of the listed seats in the DataMeet base layer. Scripts apply them automatically (`core/estimate_seats.py`, `core/build_site_data.py`).

- `bihar_199_202_susewind_2014.geojson`: Bihar seats 199 Brahampur, 200 Buxar, 201 Dumraon and 202 Rajpur (SC). Shapes by **Raphael Susewind**, "Where to Vote: Indian Lok Sabha and Vidhan Sabha Constituency Boundaries (2014)", Bielefeld University (https://pub.uni-bielefeld.de/record/2674065), licence **CC BY-NC-SA 4.0**, obtained through the release files of https://github.com/ramSeraph/indian_admin_boundaries (collected by ramSeraph). Coordinates rounded to 5 decimals; nothing else changed. Reason: the DataMeet outline has these four seats mixed up (see DATA_GAPS.md). Order-check score for these seats: 26-56% with DataMeet, 90-99% with the patch; Bihar overall 94.6% to 95.4%.

- `mp_94_95_102_split.geojson`: Madhya Pradesh seats 94 Bahoriband, 95 Patan and 102 Sihora (ST). The DataMeet outline gives seat 94 the Majholi and Sihora blocks as well as Bahoriband and Rithi (684,580 people against a state average of about 320,000), while seats 95 and 102 lack them. We cut seat 94's DataMeet shape along the village polygons of the Census 2011 Majholi and Sihora sub-districts (SHRUG, CC BY-NC-SA 4.0), gave the Majholi part to seat 95 and the Sihora part to seat 102, and merged small leftover fragments into the neighbouring part. Edges follow village boundaries, not the true constituency lines, so treat them as approximate. Order-check score for seat 94: 50% to 96%; Madhya Pradesh overall 93.0% to 93.7%. Estimated people: seat 94 684,580 to 327,715; seat 95 163,597 to 332,785; seat 102 124,803 to 312,584.

## Per-seat patches from the 2008 order (24 Dec 2026)
Made with `core/make_split_patch.py`: a whole Census 2011 sub-district is moved from one seat to another where the 2008 Delimitation Order (Election Commission of India) plainly gives it to the other seat. Shapes of the villages: SHRUG (CC BY-NC-SA 4.0). Base seats: DataMeet (CC BY 2.5 India).
- `hp_pangi_to_bharmour.geojson`: Pangi tehsil, Churah (1) to Bharmour (2).
- `ap_nawabpet_to_chevella.geojson`: Nawabpet mandal (Rangareddi), Vicarabad (55) to Chevella (53).
- `ap_pellakur_to_sullurpeta.geojson`: Pellakur mandal, Satyavedu (288) to Sullurpeta (240).
- `ap_rowthulapudi_to_prathipadu.geojson`: Rowthulapudi mandal, Tuni (154) to Prathipadu (155).
- `ml_tikrikila_block_to_44_45.geojson` (Meghalaya): the 105 Tikrikila C.D. Block villages that the DataMeet outline puts in Bajengdoba (40) are given to Raksamgre (44) or Tikrikila (45), as the 2008 order lists the block under 44 and 45 only. Block level is certain; the split between 44 and 45 follows the nearest village whose name the order lists, so it is approximate. Made with `core/make_tikrikila_patch.py`.
- `mp_204_208_indore_susewind_2014.geojson` (24 Dec 2026): Madhya Pradesh seats 204 Indore-1, 205 Indore-2, 206 Indore-3, 207 Indore-4 and 208 Indore-5 take the shapes of Raphael Susewind's "Where to Vote" layer (2014, Bielefeld University, CC BY-NC-SA 4.0). DataMeet has no shapes for 205 to 208 and a city-wide shape for 204 (about 0.13 degrees across, of which only 73% falls in Susewind's five city seats). Seats 203 Depalpur, 210 Rau and 211 Sanwer keep their DataMeet shapes with the Indore city area removed. Made with `core/make_susewind_patch.py`. The order builds these seats from municipal wards, which we could not test; the shapes are approximate.
- Sikkim seat 32 (Sangha) is deliberately without a shape: the seat has no territory.

## Tamil Nadu seats 11-26 (Chennai): ward polygons, 24 Dec 2026
Patch `patches/tn_chennai_11_26_wards_2008.geojson`: each seat is the union of the Chennai (M Corp.) wards the 2008 order lists for it. Ward polygons: "Chennai GCC Ward Map - 2008" (155 wards, 2008 numbering), OpenCity (data.opencity.in), credit Arun Ganesh, licence CC BY-NC-SA 4.0; the file is kept unchanged in `sources/chennai_gcc_wards_2008_opencity.kml`. Neighbouring DataMeet seats 9, 10, 27 and 28 are trimmed so nothing overlaps (they lose under 2% of their shape). Script: `core/build_chennai_city_seats.py`.
