# Census 2011 tables in this folder: source and credit
Source: Office of the Registrar General and Census Commissioner, India (Census of India 2011), Ministry of Home Affairs, Government of India. Downloaded from censusindia.gov.in (data tables, Primary Census Abstract and C-series). All counts are the Census's; the files here only reshape them.

| File | Census table | What it holds | Built by |
|---|---|---|---|
| `c01_religion_2011_subdistrict.csv` | C-01, Population by religious community (one .XLS per state, 34 states and UTs; Chandigarh not in the upload) | Total, rural, urban persons by religion for each state, district and sub-district. Stops at sub-district: no town or village religion. City rows that carry a town code are left out on purpose, because they share a key with the district's urban row. | `core/build_census_tables.py` |
| `c16_mother_tongue_2011.csv.gz` | C-16, Population by mother tongue, sub-district level and town level (one .XLSX per state) | Persons (total, rural, urban) by mother tongue for each state, district, sub-district and town. | `core/build_census_tables.py` |

Notes
- The upload of 24 Dec 2026 had no Karnataka sub-district C-16 file; its rows come from the earlier upload of the same Census table (the builder takes them from a previous output). Karnataka town-level C-16 is from the new upload.
- Exact duplicate rows in the source workbooks are written once.
- Checks run: religions add up to the total in every C-01 row; seat estimates reproduce each state's Census religion shares within 0.13 points; wave 1 outputs rebuilt from the new tables agree with the earlier ones except Kerala (seat shares up to 7 points), where the old table let city rows override the district urban mix.
- The Population Finder (Primary Census Abstract) village and town counts used with these tables are kept outside the repo (large); see `core/estimate_seats.py` for the expected files.
