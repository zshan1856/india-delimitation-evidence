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
