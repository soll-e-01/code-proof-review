# 도구

이 폴더의 도구 5개는 예시를 윈도우에서 실행하고, 글의 용어를 대조하고, 그림과 리뷰 논문 파일을 만드는 데 사용했다.

## 도구 목록

표. 도구와 하는 일

| 도구 | 하는 일 |
|---|---|
| `breeze_win.py` | 스킬의 Breeze 검사·재현 스크립트를 윈도우에서 실행한다(원본을 수정하지 않고 프로세스 관리 부분만 변경) |
| `term_check.py` | 글의 한국어 단어와 명사 결합이 이 분야 문헌 말뭉치에 있는지 대조한다 |
| `figures.py` | 리뷰 논문의 그림 2개를 그린다 |
| `docs_figures.py` | `docs/images/` 의 그림 7개를 그리고, 그림 안 글자의 위치가 영역 안에 있는지, 다른 글자와 겹치지 않는지 자동으로 점검한다 |
| `paper_build.ps1` | 본문 원고를 워드 문서로 만든다(그림·표·참고문헌 포함) |

## 사용 방법

각 도구의 머리 주석에 있는 첫 번째 실행 명령이다. 저장소 뿌리에서 실행한다.

```sh
python -X utf8 tools/breeze_win.py check  <Verify.lean> [--freeze]
python -X utf8 tools/term_check.py <글 파일> [...] [--phrases <표현목록.txt>] [--out <결과.tsv>] [--where]
python -I -X utf8 tools/figures.py
python -I -X utf8 tools/docs_figures.py
```

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File tools\paper_build.ps1 -Body <txt> -Out <docx> [-Base <dir>]
```

`breeze_win.py` 를 실행하기 전에 PATH 에 elan 의 `bin` 을 추가해야 한다. 이 도구에 대한 설명은 [docs/12-windows.md](../docs/12-windows.md) 에 있다. `figures.py` 와 `docs_figures.py` 는 matplotlib 을 사용한다. `term_check.py` 와 그것이 읽는 말뭉치(`corpus/`)는 저장소에 두지 않는다(말뭉치는 다른 문헌의 원문이다).
