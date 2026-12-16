"""리뷰 페이퍼의 그림 두 개를 그린다(사실표 `paper/사실표_cp.md`의 줄만 옮김).

    python -I -X utf8 tools/figures.py            -> paper/figures/k01_LHL구조.png, k02_이체예시.png
    python -I -X utf8 tools/figures.py --page     -> 같은 그림을 A4 쪽 폭(본문 16 cm)에 얹은 미리보기도 만든다

그림 안의 말은 아래 LABEL 한 곳에서만 고친다. 용어는 `paper/뼈대_cp.md` 4절 용어 표
(`research/02_terms_ko.md`와 말뭉치 건수)를 따른다. 설명하는 문장은 그림에 넣지 않는다(그림 제목·주는 글 실행이 쓴다).

12-17 3회차(2회차 새 Opus 점검 반영): 그림 1 위는 LHL과 기술 보고서의 실험(명제 → 증명·반박 → 채점·커널 → 정리)에
신뢰 표시 셋을 얹은 것이고, 아래는 위와 선으로 잇지 않는 갈래 표(코드를 Lean으로, 신뢰하는 의미구조, 증명하는 정리,
명세를 정하는 쪽)다. 갈래마다 증명하는 정리가 달라 보고서 실험의 흐름을 세 갈래의 흐름처럼 그리지 않는다(사실표 C12–C14, T40).
그림 2는 코드와 인코딩, 명세 ②에만 있는 후조건, 테스트 3개·명세 ①·명세 ② × 세 프로그램의 판정 칸이다(E2, E13–E16, E20).

12-17 4회차(3회차 두 새 독자 반영): 그림 1 갈래 표의 「명세를 정하는 쪽」 칸도 노랑(신뢰함), 노랑 표시의 말을
「신뢰함(커널이 검사하지 않음)」으로(커널·채점 프로그램도 노랑이라). 그림 2는 LHL 인코딩 칸과 Lean 후조건 칸을 빼고
docstring 세 문장과 명세 ①·②가 담은 문장 표시, 명세 ②가 더한 후조건 한 줄을 넣었다(이야기의 중심이 docstring 문장이라).
판정 칸의 Lean 컴파일 횟수는 4절의 검사 예산과 견주어 읽혀 뺐다. 그림 안 말은 말뭉치 대조로 바꿨다(판·잔액·합계·감춤 → 함수·원소·합·주지 않음).
3회차 새 Opus 반영(12-17 03:4x): 증명과 반박을 가운데 줄로 가른 한 칸으로 묶어 신뢰하지 않는 도구의 화살표가 둘 다에 닿게 했다
(반박도 에이전트가 쓴다, T29). Flight 의미구조 칸은 블로그(프로그램마다)와 스킬(언어별로 늘림)에 다 맞게 「필요한 부분만」으로.
지면에서 읽히게 가장 작은 글자를 6.5pt 이상으로 올렸다.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "paper" / "figures"

SANS = ["Malgun Gothic"]
MONO = ["Consolas", "Cambria Math", "Segoe UI Symbol", "Malgun Gothic"]
INK, GREY = "#1a1a1a", "#666666"
CHECK_FILL, CHECK_EDGE = "#eaf1f8", "#4a6fa5"      # 신뢰하지 않음(커널이 검사)
TRUST_FILL, TRUST_EDGE = "#fbf3e4", "#a8781f"      # 신뢰함(커널이 검사하지 않음: 커널·채점 프로그램·의미구조 정의·명제)
OUT_FILL, OUT_EDGE = "#efefef", "#8a8a8a"          # Lean 밖(커널이 보지 않음)
BAD, GOOD = "#9b2c2c", "#2f6b3a"
DASH = (0, (3, 2))

# 그림 안의 말(용어 표에서 확정한 말만). 키는 코드에서만 쓴다. 두 줄 칸은 "\n"으로 나눈다.
LABEL = {
    # 그림 1
    "leg_check": "신뢰하지 않음(커널이 검사)",
    "leg_trust": "신뢰함(커널이 검사하지 않음)",
    "leg_out": "Lean 밖(커널이 보지 않음)",
    "sec_top": "LHL과 기술 보고서의 실험",
    "sec_lane": "실제 코드로 가는 세 갈래(code-proof 스킬)",
    "stmt": ("명제", "prog · spec", "LHL 언어, deep embedding"),
    "prove": ("증명", "opsem · hoare · wp · vcgen"),
    "refute": ("반박", "인터프리터로 반례를 실행"),
    "helpers": ("신뢰하지 않는 도구(설계)", "LLM 에이전트 · 정적 분석 · SMT solver"),
    "helpers_note": "실험에서는 LLM 에이전트뿐",
    "equiv": "hoare · wp · vcgen ≡ Holds (Lean으로 증명, 에이전트에게는 주지 않음)",
    "check": ("채점 프로그램", "Lean 커널"),
    "theorem": ("정리", "Holds spec prog", "¬ Holds spec prog"),
    "semantics": "의미구조 정의(LHL: big-step, 규칙 39개)",
    "lane_cols": ("갈래", "코드를 Lean으로", "신뢰하는 의미구조", "증명하는 정리", "명세를 정하는 쪽"),
    "lanes": (
        ("Breeze", "LLM이 LHL 언어로 옮김\n근사는 기록 파일(LEDGER.md)에", "LHL 의미구조(위와 같음)",
         "Holds spec prog\n또는 반례", "에이전트\n(사람의 승인 없음)"),
        ("Flight", "LLM이 아닌 도구로 번역", "LLM이 필요한 부분만 만들고\n컴파일러 적합성 시험으로 검사",
         "함수 = 모델,\n모델 위의 성질", "사람이 승인"),
        ("Cert", "C 코드를 추출해 옮김", "CompCert의 C 의미구조(Csem)를\nLean으로 옮겨 적은 것",
         "Csem에서 정의되지 않은\n동작 없음, 사후 조건", "사람이 승인"),
    ),
    # 그림 2
    "buggy": ("버그가 있는 함수", "transfer.py"),
    "fixed": ("수정한 함수", "transfer_fixed.py"),
    "doc_title": ("docstring", "transfer.py 9–13"),
    "doc_cols": ("명세 ①", "명세 ②"),
    "sent": ("문장 1", "문장 2", "문장 3"),
    "spec2_add": "명세 ②가 문장 1로 더한 후조건:  모든 k에서  bal′[k] = bal[k] - (k = src이면 amount) + (k = dst이면 amount),  len(bal) 보존",
    "has": "●",
    "lacks": "–",
    "col_test": "테스트 3개",
    "col1": "명세 ①(문장 2·3)",
    "col2": "명세 ②(문장 1~3)",
    "rows": ("버그가 있는 함수", "수정한 함수", "아무 일도 하지 않는 함수"),
    "refuted": "반박",
    "proved": "증명",
    "passed": "3개 모두 통과",
    "failed": "2개 틀림",
    "replayed": "재현됨",
    "same_input": "같은 입력",
    "mark_run": "●",
    "mark_file": "○",
    "leg_run": "● breeze 실행(breeze_check.py PASS)",
    "leg_file": "○ Lean 파일 하나(SpecGap.lean)",
    "leg_test": "테스트 칸: run_tests.py(CPython 3.12)",
}

CODE_BUG = ["new_src = bal[src] - amount",
            "new_dst = bal[dst] + amount",
            "bal[src] = new_src",
            "bal[dst] = new_dst"]
CODE_FIX = ["bal[src] = bal[src] - amount",
            "bal[dst] = bal[dst] + amount"]
# docstring 세 문장(transfer.py 9–13, 글자 그대로)과 명세 ①·②가 담은 문장(E11, E13, 두 실행의 LEDGER.md Spec 표)
DOC = ["Move `amount` from account `src` to account `dst`.",
       "Requires 0 <= src < len(bal), 0 <= dst < len(bal), 0 <= amount <= bal[src], and every balance non-negative.",
       "Afterwards the sum of all balances is unchanged and no balance is negative."]
DOC_IN = ((False, True), (True, True), (True, True))      # (명세 ①, 명세 ②)

# 판정 칸: (행, 열) -> (판정, 둘째 줄, 표시). 열 0 테스트(E2, E20), 열 1 명세 ①, 열 2 명세 ②(E3, E5, E13–E16).
GRID = {
    (0, 0): ("passed", "", "test"),
    (0, 1): ("refuted", "[5, 0], 0, 0, 3 → [8, 0]", "run"),
    (0, 2): ("refuted", "같은 입력", "file"),
    (1, 0): ("passed", "", "test"),
    (1, 1): ("proved", "", "run"),
    (1, 2): ("proved", "", "run"),
    (2, 0): ("failed", "", "test"),
    (2, 1): ("proved", "", "file"),
    (2, 2): ("refuted", "[5, 0], 0, 1, 3 → [5, 0]", "file"),
}


def canvas(w, h):
    fig = plt.figure(figsize=(w / 2.54, h / 2.54), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w); ax.set_ylim(0, h); ax.axis("off")
    return fig, ax


def box(ax, x0, y0, x1, y1, fill="white", edge=INK, lw=0.7, ls="-", r=0.08, z=1):
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle=f"round,pad=0,rounding_size={r}",
                                fc=fill, ec=edge, lw=lw, ls=ls, zorder=z))


def text(ax, x, y, s, size=7.4, weight="normal", color=INK, ha="center", va="center", mono=False, z=5,
         linespacing=1.15):
    ax.text(x, y, s, fontsize=size, fontweight=weight, color=color, ha=ha, va=va,
            family=MONO if mono else SANS, zorder=z, linespacing=linespacing)


def arrow(ax, p, q, color=INK, lw=0.8, ls="-", rad=0.0, z=3, head=6):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=f"-|>,head_length={head/10},head_width={head/20}",
                                 connectionstyle=f"arc3,rad={rad}", color=color, lw=lw, ls=ls,
                                 shrinkA=0, shrinkB=0, zorder=z, mutation_scale=10))


STYLE = {"check": dict(fill=CHECK_FILL, edge=CHECK_EDGE, lw=0.8),
         "trust": dict(fill=TRUST_FILL, edge=TRUST_EDGE, lw=0.8),
         "out": dict(fill=OUT_FILL, edge=OUT_EDGE, lw=0.8, ls=DASH),
         "plain": dict(fill="white", edge=GREY, lw=0.7)}


def fig1():
    W, H = 16.0, 8.0
    fig, ax = canvas(W, H)

    # 맨 위: 표시 셋
    for x, k, st in ((0.15, "leg_check", "check"), (4.55, "leg_trust", "trust"), (10.25, "leg_out", "out")):
        box(ax, x, 7.62, x + 0.42, 7.9, **STYLE[st])
        text(ax, x + 0.55, 7.76, LABEL[k], size=7.0, ha="left")

    # 위: LHL과 기술 보고서의 실험
    text(ax, 0.12, 7.28, LABEL["sec_top"], size=7.0, weight="bold", ha="left", color=GREY)
    y0, y1 = 5.0, 6.2
    ym = (y0 + y1) / 2
    xs = {"stmt": (0.1, 3.3), "pr": (3.75, 9.6), "chk": (10.05, 12.55), "thm": (12.95, 15.9)}

    name, mono, sub = LABEL["stmt"]
    a, b = xs["stmt"]
    box(ax, a, y0, b, y1, **STYLE["trust"])
    text(ax, (a + b) / 2, ym + 0.33, name, weight="bold")
    text(ax, (a + b) / 2, ym, mono, size=6.9, mono=True)
    text(ax, (a + b) / 2, ym - 0.33, sub, size=6.6, color=GREY)

    # 증명과 반박: 한 칸을 가운데 줄로 가른다(둘 다 신뢰하지 않는 도구가 쓰고 커널이 검사한다)
    px0, px1 = xs["pr"]
    split = ym
    box(ax, px0, y0, px1, y1, **STYLE["check"])
    ax.plot([px0, px1], [split, split], color=CHECK_EDGE, lw=0.6, zorder=2)
    for (b0, b1), k in (((split, y1), "prove"), ((y0, split), "refute")):
        n, s = LABEL[k]
        text(ax, px0 + 0.15, (b0 + b1) / 2, n, weight="bold", ha="left")
        text(ax, px0 + 0.85, (b0 + b1) / 2, s, size=6.7 if k == "prove" else 6.9, ha="left", mono=(k == "prove"))
    text(ax, (px0 + px1) / 2, 4.76, LABEL["equiv"], size=6.6, color=CHECK_EDGE)

    # 신뢰하지 않는 도구: 증명을 대고, 그 증명은 커널이 검사한다
    hy0, hy1 = 6.5, 7.08
    box(ax, px0, hy0, px1, hy1, **STYLE["check"])
    h1, h2 = LABEL["helpers"]
    text(ax, (px0 + px1) / 2, hy1 - 0.16, h1, size=6.6, weight="bold")
    text(ax, (px0 + px1) / 2, hy0 + 0.16, h2, size=6.6)
    text(ax, px1 + 0.15, (hy0 + hy1) / 2, LABEL["helpers_note"], size=6.6, ha="left", color=GREY)
    arrow(ax, ((px0 + px1) / 2, hy0), ((px0 + px1) / 2, y1), color=CHECK_EDGE, lw=0.7, head=4)

    cx0, cx1 = xs["chk"]
    box(ax, cx0, y0, cx1, y1, **STYLE["trust"])
    n1, n2 = LABEL["check"]
    text(ax, (cx0 + cx1) / 2, ym + 0.22, n1, weight="bold")
    text(ax, (cx0 + cx1) / 2, ym - 0.22, n2, weight="bold")

    # 정리: 커널을 지난 결과(칸 없이 글로 둔다)
    tx0, tx1 = xs["thm"]
    n, a1, b1 = LABEL["theorem"]
    text(ax, tx0 + 0.2, ym + 0.35, n, weight="bold", ha="left")
    text(ax, tx0 + 0.2, ym, a1, size=6.6, mono=True, ha="left")
    text(ax, tx0 + 0.2, ym - 0.33, b1, size=6.6, mono=True, ha="left")
    arrow(ax, (cx1, ym), (tx0 + 0.1, ym))

    for yy in ((split + y1) / 2, (y0 + split) / 2):
        arrow(ax, (xs["stmt"][1], ym), (px0, yy), lw=0.7)
        arrow(ax, (px1, yy), (cx0, ym), lw=0.7)

    # 의미구조 정의(신뢰함): 명제와 커널 검사가 모두 기대는 정의
    sx0, sx1, sy0, sy1 = xs["stmt"][0], cx1, 3.95, 4.45
    box(ax, sx0, sy0, sx1, sy1, **STYLE["trust"])
    text(ax, (sx0 + sx1) / 2, (sy0 + sy1) / 2, LABEL["semantics"], weight="bold")
    for x in (sum(xs["stmt"]) / 2, (cx0 + cx1) / 2):
        ax.plot([x, x], [sy1, y0], color=TRUST_EDGE, lw=0.7, ls=(0, (1.5, 1.5)), zorder=2)

    # 아래: 갈래 표(위와 선으로 잇지 않는다)
    ax.plot([0.1, 15.9], [3.6, 3.6], color=GREY, lw=0.5, zorder=2)
    text(ax, 0.12, 3.36, LABEL["sec_lane"], size=7.0, weight="bold", ha="left", color=GREY)
    cols = ((0.1, 1.35), (1.45, 5.2), (5.3, 9.95), (10.05, 13.55), (13.65, 15.9))
    hy = 3.0
    for (a0, a1), k in zip(cols, LABEL["lane_cols"]):
        text(ax, a0 + 0.1, hy, k, size=6.8, weight="bold", ha="left", color=GREY)
    RH, RG = 0.74, 0.08
    for i, row in enumerate(LABEL["lanes"]):
        r1 = hy - 0.22 - i * (RH + RG); r0 = r1 - RH; rm = (r0 + r1) / 2
        text(ax, cols[0][0] + 0.1, rm, row[0], weight="bold", ha="left")
        box(ax, cols[1][0], r0, cols[1][1], r1, **STYLE["out"])
        text(ax, cols[1][0] + 0.12, rm, row[1], size=6.7, ha="left")
        box(ax, cols[2][0], r0, cols[2][1], r1, **STYLE["trust"])
        text(ax, cols[2][0] + 0.12, rm, row[2], size=6.7, ha="left")
        lines = row[3].split("\n")                                        # 정리 이름만 고정폭, 나머지 말은 본문 글꼴
        for j, s in enumerate(lines):
            yy = rm + (len(lines) - 1) * 0.15 - j * 0.3
            text(ax, cols[3][0] + 0.1, yy, s, size=6.7, ha="left", mono=s.startswith("Holds"))
        box(ax, cols[4][0], r0, cols[4][1], r1, **STYLE["trust"])          # 명세도 커널이 검사하지 않는다
        text(ax, cols[4][0] + 0.12, rm, row[4], size=6.7, ha="left")
        if i < len(LABEL["lanes"]) - 1:
            ax.plot([0.1, 15.9], [r0 - RG / 2, r0 - RG / 2], color="#d0d0d0", lw=0.4, zorder=1)
    return fig


def fig2():
    W, H = 16.0, 7.2
    fig, ax = canvas(W, H)
    LS, HEAD, PAD = 0.29, 0.42, 0.1
    nmax = max(len(CODE_BUG), len(CODE_FIX))

    def code_panel(x0, x1, ytop, title, lines, size=7.2):
        name, file = title
        hgt = HEAD + LS * nmax + PAD                       # 두 칸의 높이를 맞춘다
        box(ax, x0, ytop - hgt, x1, ytop, fill="#fafafa", edge=GREY, lw=0.6)
        text(ax, x0 + 0.18, ytop - 0.21, name, size=7.2, weight="bold", ha="left")
        text(ax, x1 - 0.18, ytop - 0.21, file, size=6.6, mono=True, ha="right", color=GREY)
        for i, s in enumerate(lines):
            text(ax, x0 + 0.3, ytop - HEAD - LS * (i + 0.5) + 0.02, s, size=size, mono=True, ha="left")
        return ytop - hgt

    top = H - 0.08
    cur = min(code_panel(0.1, 7.8, top, LABEL["buggy"], CODE_BUG),
              code_panel(8.1, 15.9, top, LABEL["fixed"], CODE_FIX)) - 0.15

    # 가운데: docstring 세 문장과 명세 ①·②가 담은 문장(명세도 커널이 검사하지 않으니 노랑)
    RS = 0.3
    by1 = cur; by0 = by1 - (0.4 + RS * len(DOC) + 0.12 + 0.34)
    box(ax, 0.1, by0, 15.9, by1, fill=TRUST_FILL, edge=TRUST_EDGE, lw=0.7)
    n, f = LABEL["doc_title"]
    text(ax, 0.3, by1 - 0.2, n, size=7.2, weight="bold", ha="left", color=TRUST_EDGE)
    text(ax, 1.55, by1 - 0.2, f, size=6.6, mono=True, ha="left", color=GREY)
    mx = (13.95, 15.2)
    for x, k in zip(mx, LABEL["doc_cols"]):
        text(ax, x, by1 - 0.2, k, size=6.6, weight="bold", color=TRUST_EDGE)
    for i, (s, ins) in enumerate(zip(DOC, DOC_IN)):
        yy = by1 - 0.4 - RS * (i + 0.5)
        text(ax, 0.3, yy, LABEL["sent"][i], size=6.6, weight="bold", ha="left")
        text(ax, 1.15, yy, s, size=6.6, ha="left")
        for x, has in zip(mx, ins):
            text(ax, x, yy, LABEL["has" if has else "lacks"], size=7.0 if has else 7.4,
                 color=INK if has else BAD, weight="normal" if has else "bold")
    ly2 = by0 + 0.2
    ax.plot([0.3, 15.7], [ly2 + 0.17, ly2 + 0.17], color=TRUST_EDGE, lw=0.4, zorder=2)
    text(ax, 0.3, ly2, LABEL["spec2_add"], size=6.6, ha="left", color=INK)
    cur = by0 - 0.2

    # 아래: 테스트 3개 · 명세 ① · 명세 ② × 세 프로그램 판정
    rx = (0.1, 3.55); cols = ((3.7, 6.35), (6.5, 11.12), (11.28, 15.9))
    hy = cur - 0.15
    for (x0, x1), k in zip(cols, ("col_test", "col1", "col2")):
        text(ax, (x0 + x1) / 2, hy, LABEL[k], size=7.2, weight="bold")
    RH, RG = 0.74, 0.1
    for r, name in enumerate(LABEL["rows"]):
        r1 = hy - 0.2 - r * (RH + RG); r0 = r1 - RH
        box(ax, rx[0], r0, rx[1], r1, **STYLE["plain"])
        text(ax, rx[0] + 0.15, (r0 + r1) / 2, name, size=7.0, weight="bold", ha="left")
        for c, (x0, x1) in enumerate(cols):
            verdict, sub, mark = GRID[(r, c)]
            gap = (r, c) == (2, 1)
            box(ax, x0, r0, x1, r1, fill="white", edge=TRUST_EDGE if gap else GREY, lw=1.6 if gap else 0.6)
            color = BAD if verdict in ("refuted", "failed") else (GOOD if verdict == "proved" else INK)
            ymid = (r0 + r1) / 2
            yv = ymid + (0.16 if sub else 0)
            text(ax, x0 + 0.18, yv, LABEL[verdict], size=7.2, weight="bold", ha="left", color=color)
            if (r, c) == (0, 1):
                text(ax, x0 + 0.95, yv, LABEL["replayed"], size=6.6, ha="left", color=GREY)
            if mark != "test":
                text(ax, x1 - 0.18, yv, LABEL["mark_run" if mark == "run" else "mark_file"], size=7.0, ha="right",
                     color=GREY)
            if sub:
                text(ax, x0 + 0.18, ymid - 0.19, sub, size=6.6, ha="left", mono=sub.startswith("["))
    ly = hy - 0.2 - 3 * (RH + RG) + RG - 0.22
    text(ax, 3.7, ly, LABEL["leg_test"], size=6.5, ha="left", color=GREY)
    text(ax, 7.85, ly, LABEL["leg_run"], size=6.5, ha="left", color=GREY)
    text(ax, 12.3, ly, LABEL["leg_file"], size=6.5, ha="left", color=GREY)
    return fig


def page_preview(pngs, out):
    """A4 쪽(21 cm) 위에 본문 폭 16 cm로 얹어 실제 크기에서 글자가 읽히는지 본다."""
    from PIL import Image
    dpi = 150
    pw, ph = int(21 / 2.54 * dpi), int(29.7 / 2.54 * dpi)
    page = Image.new("RGB", (pw, ph), "white")
    y = int(2.5 / 2.54 * dpi)
    for p in pngs:
        im = Image.open(p)
        w = int(16 / 2.54 * dpi); h = int(im.height * w / im.width)
        page.paste(im.resize((w, h), Image.LANCZOS), (int(2.5 / 2.54 * dpi), y))
        y += h + int(1.0 / 2.54 * dpi)
    page.save(out)


def main():
    global OUT
    if "--out" in sys.argv:                      # 미리보기만: 지면에 쓰는 그림(paper/figures)을 덮지 않는다
        OUT = Path(sys.argv[sys.argv.index("--out") + 1]).resolve()
    OUT.mkdir(parents=True, exist_ok=True)
    paths = []
    for name, f in (("k01_LHL구조", fig1), ("k02_이체예시", fig2)):
        fig = f(); p = OUT / f"{name}.png"
        fig.savefig(p, dpi=300, facecolor="white"); plt.close(fig); paths.append(p)
        print("그림", p)
    if "--page" in sys.argv:
        out = ROOT / "paper" / "작업" / "그림_쪽미리보기.png"
        out.parent.mkdir(exist_ok=True)
        page_preview(paths, out); print("쪽 미리보기", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
