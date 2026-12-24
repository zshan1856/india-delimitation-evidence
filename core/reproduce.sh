#!/usr/bin/env bash
# Rebuild every published estimate, check and indicator from the external inputs, in order. Run from the repo root.
#   bash core/reproduce.sh            rebuild
#   bash core/reproduce.sh --check    rebuild, then fail if anything under states/, data/, site/ or docs/ differs from what is committed
# Needs: inputs/ (docs/REPRODUCE.md), the packages in requirements.txt. About 10 minutes on two cores.
set -euo pipefail
python3 core/check_inputs.py
python3 core/run_all_states.py                                    # estimates for every state (also writes states/*/seat_districts_census2011.csv)
python3 core/grid_crosscheck.py                                   # seat estimates against the 1 km grid
python3 core/build_pc_estimates.py data/pc_2008/pc_estimates_2008.csv   # Lok Sabha seats from Table B of the 2008 order
python3 core/run_before_2008.py                                  # 2011 people on the pre-2008 seats (numbers only); needs inputs/old_ac
python3 core/compare_before_after.py                              # before and after 2008: seat sizes, group concentration, area lineage
python3 core/null_model_2008.py 40                                # equal-size random seats for the before/after comparison
python3 core/null_model_units.py 40                               # same, with random seats built from whole sub-districts and towns
python3 core/electors_test.py                                     # people against registered electors (needs data/electors, committed)
python3 core/truth_units.py                                       # share estimates against sums of whole Census units listed by the order
python3 core/calibrate_ranges.py                                  # working error ranges into states/*/config.json, docs/RANGES_summary.csv
python3 -W ignore core/build_indicators.py                        # gerrymandering signals per seat, group and state
python3 core/build_site_data.py
python3 core/add_pcs_to_site.py
python3 core/add_indicators_to_site.py
python3 core/add_electors_to_site.py
python3 core/add_results_to_site.py                               # past results per seat (data/results, committed; rebuilt by build_results.py when the elector inputs are present)
python3 core/add_before_after_to_site.py
python3 core/test_new_map_tool.py                                # the new-map tool must reproduce the published Bihar before/after row
python3 core/check_outputs.py
if [ "${1:-}" = "--check" ]; then
  if [ -n "$(git status --porcelain states data site docs)" ]; then echo "REBUILD DIFFERS from the committed files:"; git status --short states data site docs | head -30; exit 1; fi
  echo "Rebuild matches the committed files."
fi
