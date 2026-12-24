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
python3 -W ignore core/build_indicators.py                        # gerrymandering signals per seat, group and state
python3 core/build_site_data.py
python3 core/add_pcs_to_site.py
python3 core/add_indicators_to_site.py
python3 core/check_outputs.py
if [ "${1:-}" = "--check" ]; then
  if [ -n "$(git status --porcelain states data site docs)" ]; then echo "REBUILD DIFFERS from the committed files:"; git status --short states data site docs | head -30; exit 1; fi
  echo "Rebuild matches the committed files."
fi
