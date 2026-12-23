# Checks of the outline file against official counts (23 Dec 2026)
Lok Sabha seats and reserved seats per state, 2008 order (MEA table, https://www.mea.gov.in/Uploads/PublicationDocs/19167_State_wise_seats_in_Lok_Sabha_18-03-2009.pdf): Bihar 40/6 SC/0 ST; Gujarat 26/2/4; Karnataka 28/5/2; Kerala 20/2/0; Maharashtra 48/5/4.

Result of `core/check_reserved_seats.py` on the DataMeet file: the number of parliamentary seats and of SC and ST seats matches for all five states. (Gadchiroli-Chimur carries no "(ST)" tag in the file name; it is one of Maharashtra's four ST seats. A name-tag count alone gives 3.)

Assembly seats: Gujarat official 182 = 142 general + 13 SC + 27 ST (Ahmedabad district handbook, https://ahmedabad.gujarat.gov.in/assets/downloads/Hand_Book_Directory_AE_2022.pdf). The file has 162 numbered Gujarat seats; names carry 11 SC and 22 ST tags, but names are sometimes truncated ("Chhota Udaipur (ST"), so reserved AC counts from names are not reliable.

Not yet done: the assembly-level reserved counts for the other four states, and the seat-by-seat definitions in the orders.

## Where the orders are
- Gujarat final order, reproduced as text with ward lists for the Ahmedabad and Surat city seats: https://deshgujarat.com/2012/08/11/sharing-the-final-delimitation-order-of-gujarat-and-its-background/ (a news site copy; get the Gazette original before relying on it).
- Bihar: the Chief Electoral Officer, Bihar, publishes an AC-wise comparison of pre- and post-2008 constituencies (PDF under ceoelection.bihar.gov.in, "Special Intensive Revision 2025").
- The 2008 orders were consolidated by the Election Commission; the Commission's orders took effect from 19 Feb 2008 for most states.
