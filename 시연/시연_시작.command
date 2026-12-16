#!/bin/bash
# code-proof 시연(맥). Finder 에서 두 번 누르면 터미널에서 열린다.
# 처음 한 번은 시연/맥_설치.sh 로 Lean 과 스킬을 준비한다.
cd "$(dirname "$0")/.." || exit 1
export PATH="$HOME/.elan/bin:$PATH"
PY=""
for c in python3.13 python3.12 python3.11 python3; do
  if command -v "$c" >/dev/null 2>&1 && "$c" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)'; then
    PY="$c"
    break
  fi
done
if [ -z "$PY" ]; then
  echo "파이썬 3.11 이상이 필요하다. 시연/맥_설치.sh 의 안내를 따른다."
  exit 1
fi
"$PY" -I -X utf8 시연/demo.py "$@"
