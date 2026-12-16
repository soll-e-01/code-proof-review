#!/bin/bash
# 맥에서 시연을 준비한다. 저장소 뿌리에서 한 번 실행한다:  bash 시연/맥_설치.sh
#
# 1. 파이썬 3.11 이상이 있는지 본다(없으면 안내하고 멈춘다).
# 2. 서브모듈(vendor/ 의 메타 저장소 셋)을 받는다.
# 3. elan(Lean 설치 도구)이 없으면 공식 설치 스크립트로 설치한다.
# 4. 스킬을 vendor/code-proof/skills/code-proof 에서 .claude/skills/code-proof 로 복사한다.
# 5. 스킬의 Lean 패키지를 빌드한다. Lean 4.35.0 툴체인을 처음 받을 때 시간이 걸린다.
# 6. 시연을 멈추지 않고 끝까지 한 번 돌려(리허설) 결과를 보여 준다.
set -e
cd "$(dirname "$0")/.."

PY=""
for c in python3.13 python3.12 python3.11 python3; do
  if command -v "$c" >/dev/null 2>&1 && "$c" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)'; then
    PY="$c"
    break
  fi
done
if [ -z "$PY" ]; then
  echo "파이썬 3.11 이상이 없다. https://www.python.org/downloads/macos/ 에서 3.12 를 설치하거나"
  echo "Homebrew 가 있으면 brew install python@3.12 를 실행한 뒤 이 스크립트를 다시 실행한다."
  exit 1
fi
echo "[1/6] 파이썬: $("$PY" --version)"

echo "[2/6] 서브모듈"
git submodule update --init

echo "[3/6] elan"
export PATH="$HOME/.elan/bin:$PATH"
if ! command -v lake >/dev/null 2>&1; then
  curl -sSfL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh | sh -s -- -y --default-toolchain none
  export PATH="$HOME/.elan/bin:$PATH"
fi

echo "[4/6] 스킬 복사"
if [ ! -f .claude/skills/code-proof/breeze/bin/breeze_check.py ]; then
  mkdir -p .claude/skills
  cp -R vendor/code-proof/skills/code-proof .claude/skills/code-proof
fi

echo "[5/6] lake build (처음에는 Lean 4.35.0 을 받는다)"
(cd .claude/skills/code-proof/breeze/lean && lake build)

echo "[6/6] 리허설"
"$PY" -I -X utf8 시연/demo.py --auto | tail -8
echo
echo "끝. 「예상과 다른 것 0건」이면 준비가 된 것이다. 시연은 Finder 에서 시연/시연_시작.command 를 두 번 누른다."
