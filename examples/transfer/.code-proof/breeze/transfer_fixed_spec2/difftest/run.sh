#!/usr/bin/env bash
# Native-run check for transfer_fixed.py: the encoding (Run.lean) against the Python
# function (driver.py) on cases.txt. Python runs as is. Exit 0: all agreed;
# 1: some disagreed; 2: some failed to run (see bin/difftest-compare).
# PYTHON names the interpreter (default python3), SKILL the skill folder.
# Both outputs are kept beside this script (native.out, lean.out).
set -uo pipefail
here=$(cd "$(dirname "$0")" && pwd)
SKILL=${SKILL:-$here/../../../../../../.claude/skills/code-proof}
PY=${PYTHON:-python3}
"$PY" "$here/driver.py" 2>/dev/null | tr -d '\r' > "$here/native.out"   # a crash leaves lines missing: failed to run
(cd "$SKILL/breeze/lean" && DIFFTEST_CASES="$here/cases.txt" lake env lean "$here/Run.lean") | tr -d '\r' > "$here/lean.out" || exit 2
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
sed 's/ | spec:.*//' "$here/lean.out" > "$tmp/lean.cmp"
total=$(grep -vc '^#' "$here/cases.txt")
echo "encoding side: $(grep -c 'post FAILS' "$here/lean.out") of $total inputs end with post FAILS"
"$SKILL/breeze/bin/difftest-compare" transfer_fixed.py "$here/native.out" "$tmp/lean.cmp" "$total" \
  "native faults observable: Python exceptions only"
