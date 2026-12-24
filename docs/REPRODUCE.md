# Reproducing the numbers (24 Dec 2026)

Everything in `states/`, `data/pc_2008/`, `site/data/` and the generated CSVs in `docs/` can be rebuilt from the repository plus five external inputs. One command does it, and `--check` fails if a rebuild differs from what is committed:

```
pip install -r requirements.txt
# put the inputs in inputs/ (table below), then from the repo root:
python3 core/check_inputs.py --hash      # inputs are where they should be and byte-identical to ours
bash core/reproduce.sh --check           # about 10 minutes on two cores
```

The estimator is deterministic (no random numbers), so a rebuild from identical inputs and the pinned package versions in `requirements.txt` gives identical files. We ran it end to end on 24 Dec 2026 (see the log in the commit message of the reproducibility commit).

## Inputs (not stored in the repository)

| Put at | What | Who and terms | Where to get it |
|---|---|---|---|
| `inputs/census/pca_village.csv`, `pca_town.csv` | Census 2011 village and town counts (people, SC, ST) in the Primary Census Abstract column layout | Office of the Registrar General and Census Commissioner, India. Government data; credit given in `CREDITS.md` | censusindia.gov.in, Population Finder (village and town directories). **Gap:** the conversion that turned the downloaded Population Finder files into these two CSVs was done by hand in an earlier working session and is not scripted here. Our copies are pinned by checksum in `data/INPUTS_SHA256.txt`. |
| `inputs/shrug-village-pc11.geojsonl` | 2011 village polygons with Census codes (1.2 GB) | SHRUG, Development Data Lab (CC BY-NC-SA 4.0 as recorded 15 Dec 2026; recheck before each release) | devdatalab.org/shrug |
| `inputs/datameet/India_AC.shp` (+ `.dbf .shx .prj`) | Assembly seat outlines | DataMeet, built from Election Commission data (CC BY 2.5 India) | github.com/datameet/maps, `assembly-constituencies` |
| `inputs/grid/india-spatial-india-census-2011_population-<xx>.tif` (35 state files) | 1 km 2011 population grid used to split towns across seats | Balk et al. 2020, NASA SEDAC / CIESIN, Columbia University | sedac.ciesin.columbia.edu, "Spatial Data from the 2011 India Census" |
| `inputs/electors/inrolls_AE_2023_2026.csv.gz`, `tcpd_All_States_AE.csv.gz` | Registered electors per assembly seat (only for `core/build_electors.py` and `core/build_results.py`; the derived `data/electors/electors_by_seat.csv` is committed) | in-rolls/eci_results (MIT) from Election Commission of India reports; TCPD Lok Dhaba archive, Ashoka University (CC BY-NC-SA 4.0) | `data/electors/SOURCE.md` |
| `inputs/old_ac/AC_All_Final.{shp,dbf,shx,prj}` | Pre-2008 assembly seats (only for `core/run_before_2008.py`) | Sandip Sukhtankar and Manasa Patnam; research use with attribution, no redistribution grant | `data/outlines/SOURCE_PRE2008.md` |
| (in repo) `data/census2011/` | C-01 religion and C-16 mother tongue tables, tidy | Census of India; built by `core/build_census_tables.py` from the Census workbooks (workbooks not stored) | `data/census2011/SOURCE.md` |

Other outlines, patches and order text that the pipeline needs are in `data/outlines/` and `data/order_2008/` with their credits. Paths can be changed with the environment variables `CENSUS_DIR`, `SHRUG`, `DM_AC` and `TOWN_GRID_DIR`. Without the grid, towns are split by area and the estimates differ (`docs/TOWN_GRID_TEST.md`).

## What `reproduce.sh` runs, in order

1. `check_inputs.py`: inputs present.
2. `run_all_states.py`: estimates for every state; Andhra Pradesh and Telangana run as one and split; Dhanbad/Jharia and Chennai exact-count steps; writes `states/<code>/seat_estimates_*`, `seat_languages_*`, `seat_districts_census2011.csv`.
3. `grid_crosscheck.py`: each seat against the 1 km grid.
4. `build_pc_estimates.py`: Lok Sabha seats from Table B of the 2008 order.
5. `run_before_2008.py`, `compare_before_after.py`, `null_model_2008.py`, `null_model_units.py`: 2011 people on the pre-2008 seats, the before/after comparison and the equal-size random-seat comparison (docs/BEFORE_AFTER_2008.md, docs/NULL_MODEL_2008.md, docs/NULL_MODEL_UNITS.md).
6. `electors_test.py`, `truth_units.py`, `calibrate_ranges.py`: the error tests and the working ranges written into `states/*/config.json` (docs/RANGES.md).
7. `build_indicators.py`: size, shape, neighbour, district, reservation and group indicators.
8. `build_site_data.py`, `add_pcs_to_site.py`, `add_indicators_to_site.py`, `add_electors_to_site.py`, `add_results_to_site.py`, `add_before_after_to_site.py`: the explorer's data.
9. `test_new_map_tool.py`: the new-map tool (docs/NEW_MAP_TOOL.md) must reproduce the published Bihar before/after row.
10. `check_outputs.py`: scripts compile, no workspace paths, state files and site data complete, credit files clean (also runs in CI, which has no inputs).

## Not part of the one-command rebuild

These are run by hand when needed (each script's header has its usage): the 5 km outline-shift tests (`test_outline_shift.py`, about 5 minutes a state), the district-mix fallback test, the truth tests on Chennai and Mumbai (`test_city_truth.py` reads `work/run_all_27.csv` and `work/run_all_33.csv` that `run_all_states.py` leaves behind), the order extent checks (`check_extents_*.py`, `build_order_*.py`), the Census table builder, and the patch makers (`make_*_patch.py`). Scratch output goes to `work/` (not tracked).

## Known limits of reproducibility

- The two Census CSVs above (see the gap), and the Chennai, Guwahati, Gujarat ward files, which are checked into `data/` but whose original downloads are listed in `CREDITS.md` only.
- Results depend on the pinned versions of shapely, rasterio and pyproj; other versions may move a few seats by rounding.
- The input files come from third parties and can change at the source; the checksums show whether yours differ from ours.
