#!/usr/bin/env bash
set -Eeuo pipefail
source "$(dirname -- "${BASH_SOURCE[0]}")/common.sh"
require_command lake
require_command python3
cd "$REPOSITORY_ROOT"

# Scan the umbrella module as well as every library source. Explicit paths
# also work with shells that lack mapfile, including macOS's system Bash.
lean_sources=(VerifiedAgenticWorkshop.lean)
while IFS= read -r -d '' file; do
  lean_sources+=("$file")
done < <(find VerifiedAgenticWorkshop -type f -name '*.lean' -print0)
shopt -s nullglob
bash "$REPOSITORY_ROOT/scripts/check_forbidden_constructs.sh" \
  "${lean_sources[@]}" playground/*.lean
python3 "$REPOSITORY_ROOT/scripts/browser_workshop.py" check
lake build

# Check standalone examples without touching participants' runtime folders.
for file in playground/*.lean; do
  log "Checking $file"
  lake env lean -DwarningAsError=true "$file"
done
shopt -u nullglob

log "Lean verification passed"
