"""docs/ 의 그림을 그린다(리뷰 페이퍼 그림과 같은 색·글꼴·칸 모양, tools/figures.py 의 도구를 씀).

    python -I -X utf8 tools/docs_figures.py              -> docs/images/*.png (그림 7장) + 리뷰 페이퍼 그림 둘의 사본
    python -I -X utf8 tools/docs_figures.py methods      -> 이름을 준 그림만

그림마다 저장하기 전에 겹침을 자동으로 본다(`audit`): 글자가 캔버스나 칸을 넘는지, 글자끼리 겹치는지,
선·화살표가 글자 위를 지나는지. 하나라도 있으면 그 그림 이름과 함께 찍고 끝에 0 이 아닌 값으로 끝난다.
그림 안의 말은 `_작업/docs/그림글자.txt` 에 모아 `tools/term_check.py` 로 대조한다.

그림 안의 말은 `_작업/docs/docs_뼈대.md` 의 사실(D 번호)과 `paper/사실표_cp.md` 의 줄만 옮긴다. 용어는
`paper/뼈대_cp.md` 4장 표를 따른다. 설명 문장은 그림에 넣지 않는다(그림 설명은 docs 글이 쓴다).
깃허브 본문 폭(약 880 px)에서 읽히게 16 cm 캔버스에 7.0~8.6 pt 글자를 쓰고 250 dpi 로 저장한다.

  release-map        공개물 지도: 보고서 → LHL 저장소, 블로그 → 저장소 셋, code-proof 안의 사본 둘, 이 저장소   (B8, D13, D30, D35, D40)
  embedding          shallow 와 deep embedding 에서 커널 밖에 남는 것                                    (T5, T34, T35, D12)
  methods            네 방법의 `_ok` 명제, 에이전트가 대는 것, 동치 정리, 반박                              (T19, T21, T29, D15–D18, D20, D29)
  grading-pipeline   채점 흐름: splice → lhl-elab → lhl-check → 판정                                      (D19–D26)
  success-rates      Lean 검사 예산별 성공률(보고서 본문의 값만, 점)                                         (T9, T11, T13)
  breeze-steps       Breeze 절차 1~5 와 단계마다 무엇이 확인하는지                                          (C8, D37, BREEZE.md 54–110)
  transfer-runs      이 저장소 예시의 실행 셋과 명세 점검                                                  (E3–E6, E12–E16, E21, D42)

12-17 04:5x: 처음 그린 판(04:3x)을 열어 보니 칸을 넘는 글자·겹친 글자·선 위 글자가 여럿이라 다시 짰다.
release-map 은 보고서가 거는 곳을 LHL 저장소 하나로 바로잡고(보고서 1205–1206), 아래 저장소로는 셋 다에서 선을 모았다.
methods 는 반박을 아래 줄로 내려 방법 칸을 넓혔다. breeze-steps 는 BREEZE.md 의 절차 번호 1~5 를 열로 두고
단계 안의 일을 칸으로 쌓았다. success-rates 는 예산 사이를 넓혀 차이 숫자가 옆 점과 닿지 않게 했다.
"""
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import figures as F  # noqa: E402  (같은 폴더의 그림 도구: box, arrow, 색)

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402
from matplotlib.transforms import Bbox  # noqa: E402

ROOT = F.ROOT
OUT = ROOT / "docs" / "images"
WORDS = ROOT / "_작업" / "docs" / "그림글자.txt"
DPI = 250
PT = 2.54 / 72.0                                 # 1 pt 의 cm

INK, GREY = F.INK, F.GREY
CHECK_EDGE, TRUST_EDGE = F.CHECK_EDGE, F.TRUST_EDGE
BAD, GOOD = F.BAD, F.GOOD
RUN_FILL, RUN_EDGE = "#edf5ee", "#2f6b3a"        # 원본 코드를 실행한 증거(커널 밖, 실행)
REPO_FILL = "#f6f6f6"
box, arrow = F.box, F.arrow
STYLE = dict(F.STYLE, run=dict(fill=RUN_FILL, edge=RUN_EDGE, lw=0.8))

# 성공률 그림의 방법 색: 검증한 범주 색 셋(파랑·주황·청록, 모든 쌍 통과)과 기준선 opsem 의 회색, 모양을 같이 쓴다.
METHOD = (("opsem", "#6e6e6e", "o"), ("hoare", "#257de0", "s"), ("wp", "#f47230", "D"), ("vcgen", "#00b894", "^"))

PROBLEMS = []
LABELS = []


def canvas(w, h):
    fig = plt.figure(figsize=(w / 2.54, h / 2.54), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


def T(ax, x, y, s, size=7.4, weight="normal", color=INK, ha="center", va="center", mono=False, z=5, ls=1.25):
    """글자. 한 줄 글은 기준선에 맞춰 놓아(아래로 내려가는 획이 있든 없든) 같은 줄의 글이 같은 높이에 선다."""
    if va == "center" and "\n" not in s:
        va, y = "baseline", y - 0.34 * size * PT
    return ax.text(x, y, s, fontsize=size, fontweight=weight, color=color, ha=ha, va=va,
                   family=F.MONO if mono else F.SANS, zorder=z, linespacing=ls)


def width(fig, ax, t):
    """그린 글의 폭(cm)."""
    bb = t.get_window_extent(fig.canvas.get_renderer()).transformed(ax.transData.inverted())
    return bb.x1 - bb.x0


def legend(fig, ax, y, items, x0=0.15, gap=0.5, size=7.4):
    """칸 표시(작은 네모 + 말)를 한 줄로. 다음 표시는 앞 말의 실제 폭 뒤에 둔다."""
    x = x0
    for st, label in items:
        box(ax, x, y - 0.14, x + 0.42, y + 0.14, **STYLE[st])
        t = T(ax, x + 0.55, y, label, size=size, ha="left")
        x = x + 0.55 + width(fig, ax, t) + gap


# ---------------------------------------------------------------------------------------------------
# 겹침 점검
def _segments(ax):
    out = []
    for p in ax.patches:
        if isinstance(p, FancyArrowPatch):
            a, b = p._posA_posB
            d = ax.transData.transform([a, b])
            out.append((d[0], d[1]))
    for ln in ax.lines:
        if ln.get_linestyle() in ("None", "none", "", " "):
            continue
        d = ln.get_transform().transform(ln.get_xydata())
        out += [(d[i], d[i + 1]) for i in range(len(d) - 1)]
    return out


def _hits(p, q, b):
    """선분 p→q 가 상자 b 를 지나는가(Liang–Barsky)."""
    x0, y0 = p
    dx, dy = q[0] - x0, q[1] - y0
    t0, t1 = 0.0, 1.0
    for pp, qq in ((-dx, x0 - b.x0), (dx, b.x1 - x0), (-dy, y0 - b.y0), (dy, b.y1 - y0)):
        if pp == 0:
            if qq < 0:
                return False
            continue
        t = qq / pp
        if pp < 0:
            t0 = max(t0, t)
        else:
            t1 = min(t1, t)
        if t0 > t1:
            return False
    return True


def _ink(t, r):
    """글자 상자에서 줄 높이의 위아래 여백을 뺀 부분(글자 획이 있는 곳에 가깝게)."""
    b = t.get_window_extent(r)
    h = b.height / max(1, t.get_text().count("\n") + 1)
    return Bbox.from_extents(b.x0, b.y0 + 0.14 * h, b.x1, b.y1 - 0.14 * h)


def audit(fig, name):
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    cm = fig.dpi / 2.54
    found = []
    for ax in fig.axes:
        tb = [(t, _ink(t, r)) for t in ax.texts if t.get_visible() and t.get_text().strip()]
        LABELS.extend(t.get_text() for t, _ in tb)
        boxes = [p.get_window_extent(r) for p in ax.patches if isinstance(p, FancyBboxPatch)]
        for t, b in tb:
            s = t.get_text().replace("\n", " / ")
            if b.x0 < 0.08 * cm or b.x1 > fig.bbox.width - 0.08 * cm or b.y0 < 0.03 * cm or b.y1 > fig.bbox.height - 0.03 * cm:
                found.append(f"캔버스 끝에 닿음: {s}")
            for q in boxes:
                if b.overlaps(q):
                    pad = 0.08 * cm
                    inside = b.x0 >= q.x0 + pad and b.x1 <= q.x1 - pad and b.y0 >= q.y0 + 0.03 * cm and b.y1 <= q.y1 - 0.03 * cm
                    if not inside:
                        found.append(f"칸 경계에 걸림: {s}")
        for i in range(len(tb)):
            for j in range(i + 1, len(tb)):
                if tb[i][1].overlaps(tb[j][1]):
                    found.append(f"글자끼리 겹침: {tb[i][0].get_text()!r} × {tb[j][0].get_text()!r}")
        segs = _segments(ax)
        for t, b in tb:
            bb = Bbox.from_extents(b.x0 + 1, b.y0 + 1, b.x1 - 1, b.y1 - 1)
            if any(_hits(p, q, bb) for p, q in segs):
                found.append(f"선이 글자를 지남: {t.get_text()!r}")
    for f in found:
        PROBLEMS.append(f"{name}: {f}")
    return found


def save(fig, name, check=True):
    found = audit(fig, name) if check else []
    p = OUT / f"{name}.png"
    fig.savefig(p, dpi=DPI, facecolor="white")
    plt.close(fig)
    print("그림", p.relative_to(ROOT), "점검", "0건" if not found else f"{len(found)}건")
    for f in found:
        print("   ", f)
    return p


# ---------------------------------------------------------------------------------------------------
def release_map():
    W, H = 16.0, 8.8
    fig, ax = canvas(W, H)
    # 맨 위: 기술 보고서(왼쪽, LHL 저장소 위)와 블로그
    tr, bl = (0.15, 6.75), (7.25, 15.85)
    for (x0, x1), title, sub in ((tr, "기술 보고서 「Leanified Hoare Logic」", "arXiv 2612.19763 · 2026-12-12 제출 · 32쪽"),
                                 (bl, "블로그 「Code Proof For Everybody」", "2026-12-14 · Meta Superintelligence Labs")):
        box(ax, x0, 7.75, x1, 8.65, fill="white", edge=INK, lw=0.8)
        T(ax, (x0 + x1) / 2, 8.38, title, size=8.4, weight="bold")
        T(ax, (x0 + x1) / 2, 8.0, sub, size=7.2, color=GREY)

    # 가운데: 저장소 셋
    y0, y1 = 3.1, 6.45
    cols = {"lhl": (0.15, 4.65), "cp": (5.05, 10.95), "pc": (11.35, 15.85)}
    mid = {k: (a + b) / 2 for k, (a, b) in cols.items()}
    for k, (x0, x1) in cols.items():
        box(ax, x0, y0, x1, y1, fill=REPO_FILL, edge=GREY, lw=0.8)
        T(ax, mid[k], y1 - 0.32, "facebookresearch/", size=7.0, color=GREY, mono=True)
    T(ax, mid["lhl"], y1 - 0.68, "leanified-hoare-logic", size=8.4, weight="bold", mono=True)
    for i, s in enumerate(("LHL 언어와 의미구조(Core.lean)", "증명 방법 넷", "평가 절차 · 하네스(lhl-harness)",
                           "Textbook · SVD 과제", "동시성 확장(LHLConc)")):
        T(ax, mid["lhl"], y1 - 1.15 - 0.4 * i, s, size=7.4)
    T(ax, mid["pc"], y1 - 0.68, "proofcert", size=8.4, weight="bold", mono=True)
    for i, s in enumerate(("CompCert 3.17 의 C 의미구조", "(Csem)를 Lean 으로 옮긴 것", "C 코드 추출 · 검증")):
        T(ax, mid["pc"], y1 - 1.15 - 0.4 * i, s, size=7.4)
    T(ax, mid["cp"], y1 - 0.68, "code-proof", size=8.4, weight="bold", mono=True)
    T(ax, mid["cp"], y1 - 1.06, "에이전트 스킬: Breeze · Flight · Cert", size=7.4)
    sub = (("breeze/lean/", "LHL 복사본"), ("semantics/", "Flight 의미구조(15개 언어)"), ("proofcert/", "proofcert 복사본"))
    cx0, cx1 = cols["cp"][0] + 0.3, cols["cp"][1] - 0.3
    rows = []
    for i, (path, what) in enumerate(sub):
        top = y1 - 1.42 - 0.5 * i
        box(ax, cx0, top - 0.4, cx1, top, fill="white", edge=GREY, lw=0.6)
        T(ax, cx0 + 0.15, top - 0.2, path, size=7.2, ha="left", mono=True)
        T(ax, cx1 - 0.15, top - 0.2, what, size=7.2, ha="right")
        rows.append(top - 0.2)
    arrow(ax, (cols["lhl"][1], rows[0]), (cx0, rows[0]), color=GREY, lw=0.8, head=5)
    arrow(ax, (cols["pc"][0], rows[2]), (cx1, rows[2]), color=GREY, lw=0.8, head=5)
    T(ax, mid["cp"], y0 + 0.26, "PINS.toml 이 복사본마다 커밋을 고정", size=7.0, color=GREY)

    # 보고서 → LHL 저장소(보고서가 거는 저장소는 이것 하나)
    xa = 1.2
    arrow(ax, (xa, 7.75), (xa, y1), color=GREY, lw=0.8, head=5)
    T(ax, xa + 0.16, 7.28, "벤치마크·명세·평가 스크립트", size=7.2, color=GREY, ha="left")
    # 블로그의 시작하기 → 저장소 셋
    bus, xb = 6.85, 11.55
    ax.plot([xb, xb], [7.75, bus], color=GREY, lw=0.8, zorder=2)
    drops = (3.85, mid["cp"], mid["pc"])
    ax.plot([drops[0], drops[-1]], [bus, bus], color=GREY, lw=0.8, zorder=2)
    for x in drops:
        arrow(ax, (x, bus), (x, y1), color=GREY, lw=0.8, head=5)
    T(ax, xb + 0.16, 7.28, "「Get Started」의 저장소 셋", size=7.2, color=GREY, ha="left")

    # 맨 아래: 이 저장소(셋 다 받은 사본)
    by1 = 2.1
    rake = 2.72
    for k in ("lhl", "cp", "pc"):
        ax.plot([mid[k], mid[k]], [y0, rake], color=GOOD, lw=0.9, zorder=2)
    ax.plot([mid["lhl"], mid["pc"]], [rake, rake], color=GOOD, lw=0.9, zorder=2)
    arrow(ax, (mid["cp"], rake), (mid["cp"], by1), color=GOOD, lw=0.9, head=5)
    T(ax, mid["cp"] + 0.16, 2.4, "셋 다 12-16 23:01 에 받음(--depth 1), 수정하지 않음", size=7.2, color=GOOD, ha="left")
    box(ax, 0.15, 0.15, 15.85, by1, fill="#eef4ee", edge=GOOD, lw=0.9)
    T(ax, 0.4, 1.76, "이 저장소(code-proof-review)", size=8.2, weight="bold", ha="left", color=GOOD)
    items = (("vendor/", "저장소 셋의 복사본"), (".claude/skills/code-proof/", "스킬 설치"),
             ("examples/transfer/", "Breeze 실행 셋"), ("paper/ · docs/", "리뷰 논문과 문서"))
    for (path, what), x in zip(items, (0.4, 4.15, 8.6, 12.4)):
        T(ax, x, 1.18, path, size=7.4, ha="left", mono=True)
        T(ax, x, 0.7, what, size=7.4, ha="left")
    return save(fig, "release-map")


# ---------------------------------------------------------------------------------------------------
def embedding():
    W, H = 16.0, 7.6
    fig, ax = canvas(W, H)
    legend(fig, ax, 7.35, (("check", "신뢰하지 않음(커널이 검사)"), ("trust", "신뢰함(커널이 검사하지 않음)"),
                           ("out", "Lean 밖(커널이 보지 않음)")))
    for x0, t in ((0.15, "shallow embedding"), (8.25, "deep embedding(LHL)")):
        T(ax, x0, 6.8, t, size=8.4, weight="bold", ha="left", color=GREY)
    ax.plot([8.0, 8.0], [0.2, 6.95], color="#d0d0d0", lw=0.8, zorder=0)

    def node(x0, yc, st, lines, h=1.0, w=3.4, mono_line=None):
        box(ax, x0, yc - h / 2, x0 + w, yc + h / 2, **STYLE[st])
        n = len(lines)
        for i, s in enumerate(lines):
            T(ax, x0 + w / 2, yc + (n - 1) * 0.19 - i * 0.38, s, size=7.8 if i == 0 else 7.3,
              weight="bold" if i == 0 else "normal", mono=(i == mono_line))
        return yc - h / 2, yc + h / 2

    def down(x, a, b, color=GREY):
        arrow(ax, (x, a), (x, b), color=color, lw=0.8, head=5)

    rows = (5.8, 4.2, 2.5, 0.85)
    # 왼쪽: 번역기가 구문마다 뜻을 정해 Lean 함수로 옮김 → 명제는 그 함수에 대한 성질
    L = 0.15
    b0 = node(L, rows[0], "plain", ["원본 프로그램", "C · Rust 등"])
    b1 = node(L, rows[1], "out", ["번역기", "구문마다 뜻을 정해", "Lean 함수로 옮김"], h=1.3)
    b2 = node(L, rows[2], "trust", ["명제", "Lean 함수 f 에 대한 성질"])
    b3 = node(L, rows[3], "check", ["증명", "커널이 검사"])
    for (lo, _), (_, hi) in ((b0, b1), (b1, b2), (b2, b3)):
        down(L + 1.7, lo, hi)
    T(ax, L + 3.7, rows[1] + 0.19, "언어의 뜻이", size=7.4, ha="left", color=GREY)
    T(ax, L + 3.7, rows[1] - 0.19, "번역기 안에 있음", size=7.4, ha="left", color=GREY)
    T(ax, L + 3.7, rows[2] + 0.19, "Lean 안에 원래 언어의", size=7.4, ha="left", color=GREY)
    T(ax, L + 3.7, rows[2] - 0.19, "의미구조가 없음", size=7.4, ha="left", color=GREY)

    # 오른쪽: 번역기는 구문만 옮기고, 의미구조는 Lean 안에 한 번 정의
    R = 8.25
    c0 = node(R, rows[0], "plain", ["원본 프로그램", "C · Rust 등"])
    c1 = node(R, rows[1], "out", ["번역기", "구문만 옮김"])
    c2 = node(R, rows[2], "trust", ["명제", "Holds spec prog"], mono_line=1)
    c3 = node(R, rows[3], "check", ["증명", "커널이 검사"])
    for (lo, _), (_, hi) in ((c0, c1), (c1, c2), (c2, c3)):
        down(R + 1.7, lo, hi)
    T(ax, R + 1.86, 3.42, "prog : Program(Lean 데이터)", size=7.2, ha="left", color=GREY)
    sx0, sx1 = 12.2, 15.85
    box(ax, sx0, rows[2] - 0.55, sx1, rows[2] + 0.55, **STYLE["trust"])
    T(ax, (sx0 + sx1) / 2, rows[2] + 0.3, "의미구조 정의", size=7.8, weight="bold")
    T(ax, (sx0 + sx1) / 2, rows[2] - 0.02, "LHL/Core.lean(big-step)", size=7.2)
    T(ax, (sx0 + sx1) / 2, rows[2] - 0.32, "모든 프로그램에 같은 정의", size=7.2)
    arrow(ax, (sx0, rows[2]), (R + 3.4, rows[2]), color=TRUST_EDGE, lw=0.8, head=5)
    T(ax, sx0 + 0.05, rows[1] + 0.19, "번역이 원본과 같은 일을", size=7.4, ha="left", color=GREY)
    T(ax, sx0 + 0.05, rows[1] - 0.19, "하는지는 커널 밖", size=7.4, ha="left", color=GREY)
    return save(fig, "embedding")


# ---------------------------------------------------------------------------------------------------
def methods():
    W, H = 16.0, 8.3
    fig, ax = canvas(W, H)
    # 과제 파일
    box(ax, 0.15, 7.2, 15.85, 8.1, fill="white", edge=INK, lw=0.8)
    T(ax, 0.4, 7.65, "과제 파일", size=8.4, weight="bold", ha="left")
    T(ax, 2.05, 7.65, "prog · spec(과제가 줌)", size=7.6, ha="left")
    T(ax, 6.0, 7.65, "정리 둘:", size=7.6, ha="left")
    T(ax, 7.25, 7.65, "<name>_ok,  <name>_not_ok", size=7.4, ha="left", mono=True)
    T(ax, 10.95, 7.65, "→  참인 쪽 하나만 증명해 남김", size=7.6, ha="left")

    cols = (("opsem", "Holds spec prog", ("증명 전체", "(의미구조에 대한", "보조 정리 없이)")),
            ("hoare", "Hoare.ProgramProvable", ("루프 불변식,", "절차의 명세")),
            ("wp", "WP.ProgramProvable", ("중간 단언, 루프 불변식,", "절차의 명세")),
            ("vcgen", "Vcgen.ProgramProvable", ("루프 불변식, cut 단언,", "절차의 명세")))
    cw, gap = 3.45, 0.2
    top, bot = 6.65, 3.75
    xs = []
    x = 0.15
    for name, stmt, gives in cols:
        x0, x1 = x, x + cw
        xm = (x0 + x1) / 2
        xs.append((x0, x1))
        box(ax, x0, bot, x1, top, **STYLE["check"])
        T(ax, xm, top - 0.36, name, size=8.6, weight="bold", mono=True)
        T(ax, xm, top - 0.78, "_ok :", size=7.2, color=GREY, mono=True)
        T(ax, xm, top - 1.12, stmt, size=7.4, mono=True)
        T(ax, xm, top - 1.6, "에이전트가 제공하는 것", size=7.2, color=GREY)
        for i, s in enumerate(gives):
            T(ax, xm, top - 1.96 - 0.34 * i, s, size=7.5)
        arrow(ax, (xm, 7.2), (xm, top), color=GREY, lw=0.8, head=5)
        x = x1 + gap

    # 동치 정리: hoare · wp · vcgen 의 명제 ↔ Holds (과제에 주지 않음)
    ey0, ey1 = 2.55, 3.35
    ex0, ex1 = xs[1][0], xs[3][1]
    box(ax, ex0, ey0, ex1, ey1, fill="white", edge=CHECK_EDGE, lw=0.8, ls=F.DASH)
    T(ax, (ex0 + ex1) / 2, ey1 - 0.24, "programProvable_iff_holds :  ProgramProvable S P ↔ Holds S P", size=7.3, mono=True)
    T(ax, (ex0 + ex1) / 2, ey0 + 0.22, "방법마다 <M>SoundAndComplete.lean 에서 증명, 과제의 import 에 넣지 않음", size=7.2,
      color=CHECK_EDGE)
    for (x0, x1) in xs[1:]:
        arrow(ax, ((x0 + x1) / 2, bot), ((x0 + x1) / 2, ey1), color=CHECK_EDGE, lw=0.7, head=4)

    # 맨 아래: Holds(네 방법의 목표가 같은 사실)와 반박
    hy0, hy1 = 0.3, 1.9
    hx1 = 10.35
    box(ax, 0.15, hy0, hx1, hy1, **STYLE["trust"])
    T(ax, (0.15 + hx1) / 2, 1.3, "Holds spec prog", size=8.4, weight="bold", mono=True)
    T(ax, (0.15 + hx1) / 2, 0.86, "LHL/Core.lean 의 의미구조에 대한 명제: 네 방법의 목표는 같은 사실", size=7.4)
    arrow(ax, (sum(xs[0]) / 2, bot), (sum(xs[0]) / 2, hy1), color=INK, lw=0.8, head=5)
    arrow(ax, (7.0, ey0), (7.0, hy1), color=CHECK_EDGE, lw=0.8, head=5)

    rx0, rx1 = 11.0, 15.85
    box(ax, rx0, hy0, rx1, hy1, **STYLE["check"])
    rm = (rx0 + rx1) / 2
    T(ax, rm, 1.6, "반박", size=8.4, weight="bold")
    T(ax, rm, 1.25, "_not_ok : ¬ Holds spec prog", size=7.2, mono=True)
    T(ax, rm, 0.9, "네 방법에서 같음", size=7.3)
    T(ax, rm, 0.58, "인터프리터로 반례를 실행", size=7.3)
    arrow(ax, (rx0, 1.1), (hx1, 1.1), color=INK, lw=0.8, head=5)
    T(ax, (rx0 + hx1) / 2, 1.38, "부정", size=7.0, color=GREY)
    # 과제 파일의 _not_ok → 반박(방법 칸 오른쪽 길)
    lane = 15.2
    arrow(ax, (lane, 7.2), (lane, hy1), color=GREY, lw=0.8, head=5)
    return save(fig, "methods")


# ---------------------------------------------------------------------------------------------------
def grading_pipeline():
    W, H = 16.0, 6.1
    fig, ax = canvas(W, H)
    legend(fig, ax, 5.85, (("check", "신뢰하지 않음(커널이 검사)"), ("trust", "신뢰함(커널이 검사하지 않음)"),
                           ("out", "판정에 쓰지 않음")))
    yc, h = 3.5, 1.9

    def node(x0, x1, st, lines, mono_first=False, y=yc, hh=h):
        box(ax, x0, y - hh / 2, x1, y + hh / 2, **STYLE[st])
        n = len(lines)
        for i, s in enumerate(lines):
            T(ax, (x0 + x1) / 2, y + (n - 1) * 0.2 - i * 0.4, s, size=7.8 if i == 0 else 7.2,
              weight="bold" if i == 0 else "normal", mono=(mono_first and i == 0))

    X = {"sub": (0.15, 2.1), "spl": (2.46, 5.46), "elab": (5.82, 8.87), "outs": (9.23, 11.13),
         "chk": (11.49, 13.74), "ver": (14.1, 15.85)}
    node(*X["sub"], "check", ["제출한 구역", "에이전트가 쓴", "증명·반박"])
    node(*X["spl"], "plain", ["splice", "표시한 구역에만 삽입,", "나머지는 템플릿 그대로"], mono_first=True)
    node(*X["elab"], "plain", ["lhl-elab", "elaboration 한 번", "샌드박스, 네트워크 없음"], mono_first=True)
    ox0, ox1 = X["outs"]
    box(ax, ox0, yc + 0.15, ox1, yc + 0.95, **STYLE["check"])
    T(ax, (ox0 + ox1) / 2, yc + 0.55, "Task.olean", size=7.6, mono=True)
    box(ax, ox0, yc - 0.95, ox1, yc - 0.15, **STYLE["out"])
    T(ax, (ox0 + ox1) / 2, yc - 0.42, "elab.json", size=7.6, mono=True)
    T(ax, (ox0 + ox1) / 2, yc - 0.73, "진단 기록", size=6.9, color=GREY)
    node(*X["chk"], "trust", ["lhl-check", "새 프로세스", "사용자 코드 없음", "검사 C1–C7"], mono_first=True)
    node(*X["ver"], "plain", ["판정", "pass · fail", "cheat · error"])
    for a, b in (("sub", "spl"), ("spl", "elab"), ("chk", "ver")):
        arrow(ax, (X[a][1], yc), (X[b][0], yc), color=INK, lw=0.9, head=5)
    arrow(ax, (X["elab"][1], yc + 0.3), (ox0, yc + 0.55), color=INK, lw=0.8, head=5)
    arrow(ax, (X["elab"][1], yc - 0.3), (ox0, yc - 0.55), color=GREY, lw=0.8, head=5)
    arrow(ax, (ox1, yc + 0.55), (X["chk"][0], yc + 0.55), color=INK, lw=0.9, head=5)

    # lhl-check 의 신뢰하는 입력(읽기 전용)
    cm = sum(X["chk"]) / 2
    box(ax, cm - 1.85, 0.15, cm + 1.85, 1.45, **STYLE["trust"])
    T(ax, cm, 1.12, "신뢰하는 라이브러리 .olean", size=7.4)
    T(ax, cm, 0.78, "Template.olean(고정한 명제)", size=7.4)
    T(ax, cm, 0.44, "읽기 전용, 시도 밖에서 빌드", size=7.0, color=GREY)
    arrow(ax, (cm, 1.45), (cm, yc - h / 2), color=TRUST_EDGE, lw=0.8, head=5)

    # 최종 판정: comparator 도 통과해야 한다
    fx0, fx1 = 11.49, 15.85
    box(ax, fx0, 4.95, fx1, 5.45, fill="white", edge=GREY, lw=0.6)
    T(ax, (fx0 + fx1) / 2, 5.2, "comparator 도 통과해야 최종 pass", size=7.2)
    vm = sum(X["ver"]) / 2
    arrow(ax, (vm, yc + h / 2), (vm, 4.95), color=GREY, lw=0.7, head=4)
    return save(fig, "grading-pipeline")


# ---------------------------------------------------------------------------------------------------
def success_rates():
    """보고서 본문의 값만(T9, T11, T13). 점 = 그 예산에서의 성공률, 세로 막대 = 가장 높은 방법과 opsem 의 차이."""
    data = {
        "Textbook-83": {"5회": dict(opsem=57.8, hoare=62.7, wp=62.7, vcgen=80.7),
                        "11회": dict(opsem=71.1, hoare=83.1, wp=86.7, vcgen=95.2),
                        "25회": dict(opsem=89.2, hoare=95.2, wp=94.0, vcgen=96.4)},
        "SVD-100": {"11회": dict(opsem=56.0, hoare=76.0, wp=74.0, vcgen=76.0),
                    "25회": dict(opsem=78.0, hoare=89.0, wp=90.0, vcgen=85.0)},
        "CLIB-106": {"20회": dict(vcgen=48.1), "50회": dict(opsem=58.5, hoare=64.2, wp=65.1, vcgen=65.1)},
    }
    step, dodge, left, right = 1.5, 0.14, 0.55, 1.0          # 예산 사이, 방법 사이, 축 왼쪽·오른쪽 여백(같은 단위)
    spans = [(len(by) - 1) * step + left + right for by in data.values()]
    plt.rcParams["font.family"] = F.SANS
    fig, axes = plt.subplots(1, 3, figsize=(16 / 2.54, 7.6 / 2.54), dpi=300,
                             gridspec_kw=dict(width_ratios=spans, wspace=0.06))
    fig.subplots_adjust(left=0.07, right=0.99, top=0.80, bottom=0.17)
    off = {m: (i - 1.5) * dodge for i, (m, _, _) in enumerate(METHOD)}
    marks = []
    for ax, (bench, by) in zip(axes, data.items()):
        cats = list(by)
        for ci, c in enumerate(cats):
            xi = ci * step
            vals = by[c]
            for m, col, mk in METHOD:
                if m in vals:
                    ln, = ax.plot(xi + off[m], vals[m], marker=mk, ms=4.6, color=col, mec="white", mew=0.6, ls="none", zorder=4)
                    marks.append(ln)
            if len(vals) == 4:
                hi, lo = max(vals.values()), vals["opsem"]
                xb = xi + 1.5 * dodge + 0.13
                ax.plot([xb, xb], [lo, hi], color=GREY, lw=0.8, zorder=2)
                for yy in (lo, hi):
                    ax.plot([xb - 0.05, xb], [yy, yy], color=GREY, lw=0.8, zorder=2)
                ax.text(xb + 0.07, (lo + hi) / 2, f"{hi - lo:.1f}%p", fontsize=6.6, color=INK, va="center", ha="left")
        if bench == "CLIB-106":   # 20회: vcgen 48.1, 나머지 셋은 범위만 보고됨(34.0–41.5)
            x0, x1 = off["opsem"] - 0.07, off["wp"] + 0.07
            ax.add_patch(plt.Rectangle((x0, 34.0), x1 - x0, 7.5, fc="#e3e3e3", ec="none", zorder=1))
            ax.text(x1 + 0.1, 37.75, "나머지 셋\n34.0–41.5", fontsize=6.4, color=GREY, ha="left", va="center", linespacing=1.15)
        ax.set_xlim(-left, (len(cats) - 1) * step + right)
        ax.set_xticks([i * step for i in range(len(cats))], cats, fontsize=7.2)
        ax.set_ylim(25, 100)
        ax.set_yticks([30, 40, 50, 60, 70, 80, 90, 100])
        ax.grid(axis="y", color="#e5e5e5", lw=0.6)
        ax.set_axisbelow(True)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.spines["left"].set_color("#999999")
        ax.spines["bottom"].set_color("#999999")
        ax.tick_params(axis="both", colors="#555555", labelsize=7.0, length=2.5, direction="in")
        ax.set_title(bench, fontsize=7.8, fontweight="bold", color=INK, pad=4)
        if ax is not axes[0]:
            ax.tick_params(labelleft=False)
    axes[0].set_ylabel("성공률(%)", fontsize=7.2, color="#333333")
    fig.text(0.53, 0.035, "Lean 검사 예산(검사기 호출 횟수)", fontsize=7.2, color="#333333", ha="center")
    handles = [Line2D([], [], marker=mk, color=col, mec="white", mew=0.6, ls="none", ms=5.2, label=m) for m, col, mk in METHOD]
    handles.append(Line2D([], [], color=GREY, lw=0.8, label="가장 높은 방법과 opsem 의 차이"))
    fig.legend(handles=handles, loc="upper center", ncol=5, frameon=False, fontsize=7.2, bbox_to_anchor=(0.53, 1.0),
               handletextpad=0.3, columnspacing=1.3)

    # 점검: 숫자 글이 점·축 밖에 걸리지 않는지
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    found = []
    for ax in axes:
        LABELS.extend(t.get_text() for t in ax.texts)
        for t in ax.texts:
            b = _ink(t, r)
            if b.x1 > ax.bbox.x1 - 1 or b.x0 < ax.bbox.x0 + 1 or b.y0 < ax.bbox.y0 + 1:
                found.append(f"축 밖에 걸림: {t.get_text()!r}")
            for ln in marks:
                if ln.axes is not ax:
                    continue
                (px, py), = ln.get_transform().transform(ln.get_xydata())
                rad = ln.get_markersize() / 2 * fig.dpi / 72 + 1
                nx, ny = min(max(px, b.x0), b.x1), min(max(py, b.y0), b.y1)
                if (nx - px) ** 2 + (ny - py) ** 2 < rad ** 2:
                    found.append(f"점과 겹침: {t.get_text()!r}")
    for f in found:
        PROBLEMS.append(f"success-rates: {f}")
    LABELS.extend(["성공률(%)", "Lean 검사 예산(검사기 호출 횟수)", "가장 높은 방법과 opsem 의 차이"])
    p = OUT / "success-rates.png"
    fig.savefig(p, dpi=DPI, facecolor="white")
    plt.close(fig)
    print("그림", p.relative_to(ROOT), "점검", "0건" if not found else f"{len(found)}건")
    for f in found:
        print("   ", f)
    return p


# ---------------------------------------------------------------------------------------------------
def breeze_steps():
    W, H = 16.0, 5.4
    fig, ax = canvas(W, H)
    legend(fig, ax, 5.15, (("check", "Lean 커널이 검사"), ("run", "원본 코드를 실행해 대조"), ("out", "커널 밖(번역·기록)")))
    # BREEZE.md 의 절차 1~5(54–110). 칸 = (표시, 파일, 말 줄)
    steps = (
        ("1 읽기", (("out", "INPUT.md", ("함수와 자연어 명세,", "테스트, 명세가", "정하지 않은 선택")),)),
        ("2 인코딩", (("out", "Verify.lean", ("LHL 언어로 옮김",)),
                      ("out", "LEDGER.md", ("근사를 줄마다 분류",)))),
        ("3 명세와 점검", (("check", "Verify.lean", ("기대 출력 받아들임,", "틀린 출력 거부")),
                           ("run", "difftest/", ("원본과 인코딩을", "같은 입력으로 실행")),
                           ("out", "breeze-freeze", ("명세까지 해시로 고정",)))),
        ("4 반박 또는 증명", (("check", "_not_ok · _ok", ("반박을 먼저 시도,", "컴파일 25회까지")),
                              ("check", "breeze_check.py", ("명제·공리·해시 감사,", "PASS 뒤에만 판정")))),
        ("5 재현과 보고", (("run", "breeze_replay.py", ("반례를 수정하지 않은", "원본에서 다시 실행")),
                           ("out", "REPORT.md", ("판정, 반례, 신뢰 표",)))),
    )
    # 단계 이름은 위 칸 한 줄(화살표로 이음), 그 단계의 일은 아래로 쌓는다(빈 큰 틀은 두지 않음).
    cw, gap = 2.86, 0.35
    htop, hbot = 4.7, 4.15
    pitch = 0.33
    x = 0.15
    for i, (title, chips) in enumerate(steps):
        x0, x1 = x, x + cw
        box(ax, x0, hbot, x1, htop, fill="white", edge=GREY, lw=0.8)
        T(ax, (x0 + x1) / 2, (hbot + htop) / 2, title, size=8.2, weight="bold")
        y = hbot - 0.18
        for st, f, lines in chips:
            hh = 0.24 + pitch * (len(lines) + 1)
            box(ax, x0 + 0.06, y - hh, x1 - 0.06, y, **STYLE[st])
            T(ax, (x0 + x1) / 2, y - 0.12 - pitch / 2, f, size=7.0, mono=True, color="#333333")
            for k, s in enumerate(lines):
                T(ax, (x0 + x1) / 2, y - 0.12 - pitch / 2 - pitch * (k + 1), s, size=7.0)
            y -= hh + 0.15
        if i < len(steps) - 1:
            arrow(ax, (x1, (hbot + htop) / 2), (x1 + gap, (hbot + htop) / 2), color=INK, lw=0.9, head=5)
        x = x1 + gap
    T(ax, 9.78, 0.8, "반례는 원본에서 재현되어야 bug confirmed", size=7.2, ha="left", color=GREY)
    T(ax, 9.78, 0.4, "컴파일 25회 안에 판정이 나지 않으면 inconclusive", size=7.2, ha="left", color=GREY)
    return save(fig, "breeze-steps")


# ---------------------------------------------------------------------------------------------------
def transfer_runs():
    W, H = 16.0, 7.7
    fig, ax = canvas(W, H)
    legend(fig, ax, 7.45, (("check", "Lean 커널이 검사"), ("run", "원본 코드를 실행해 대조")))
    hdr = 6.85
    cols = ((0.15, 1.55), (1.75, 5.3), (5.65, 9.25), (9.6, 13.35), (13.6, 15.85))
    for (x0, x1), t in zip(cols, ("때", "실행(함수 · 명세)", "Lean 결과", "원본 쪽 증거", "판정")):
        T(ax, x0 + 0.05, hdr, t, size=7.6, weight="bold", ha="left", color=GREY)
    rows = (
        ("12-16 23:1x", ("transfer", "버그가 있는 함수 · 명세 ①"),
         (("반박 transfer_not_ok", False), ("[5, 0], 0, 0, 3 → [8, 0]", True)),
         ("반례가 원본에서 재현됨", "입력 108개 일치", "후조건 위반 38"), ("bug confirmed", BAD)),
        ("12-16 23:3x", ("transfer_fixed", "수정한 함수 · 명세 ①"),
         (("증명 transfer_ok", False), ("컴파일 6회", False)),
         ("입력 108개 일치", "후조건 위반 0"), ("no bug found\nin the encoding", GOOD)),
        ("12-17 00:5x", ("spec_check/SpecGap.lean", "아무 일도 하지 않는 함수"),
         (("명세 ①은 만족(증명)", False), ("명세 ②는 반박", False)),
         ("테스트 3개 가운데", "2개 틀림"), ("명세 ①의\n빈틈 확인", INK)),
        ("12-17 00:5x", ("transfer_fixed_spec2", "수정한 함수 · 명세 ②"),
         (("증명 transfer_ok", False), ("컴파일 5회", False)),
         ("입력 108개 일치", "후조건 위반 0"), ("no bug found\nin the encoding", GOOD)),
    )
    rh, rg = 1.25, 0.28
    y = hdr - 0.35
    for i, (when, run, lean, native, (verdict, vcol)) in enumerate(rows):
        y1, y0 = y, y - rh
        ym = (y0 + y1) / 2
        T(ax, cols[0][0] + 0.05, ym, when, size=7.3, ha="left", color=GREY)
        box(ax, cols[1][0], y0, cols[1][1], y1, fill="white", edge=GREY, lw=0.7)
        T(ax, cols[1][0] + 0.15, ym + 0.2, run[0], size=7.2, ha="left", mono=True, weight="bold")
        T(ax, cols[1][0] + 0.15, ym - 0.22, run[1], size=7.3, ha="left")
        box(ax, cols[2][0], y0, cols[2][1], y1, **STYLE["check"])
        for k, (s, mono) in enumerate(lean):
            T(ax, cols[2][0] + 0.15, ym + 0.2 - 0.42 * k, s, size=7.0 if mono else 7.3, ha="left", mono=mono)
        box(ax, cols[3][0], y0, cols[3][1], y1, **STYLE["run"])
        n = len(native)
        for k, s in enumerate(native):
            T(ax, cols[3][0] + 0.15, ym + (n - 1) * 0.18 - 0.36 * k if n == 3 else ym + 0.2 - 0.42 * k, s, size=7.3, ha="left")
        T(ax, cols[4][0] + 0.05, ym, verdict, size=7.4, ha="left", color=vcol, weight="bold", mono=(vcol is not INK))
        arrow(ax, (cols[1][1], ym), (cols[2][0], ym), color=GREY, lw=0.7, head=4)
        arrow(ax, (cols[2][1], ym), (cols[3][0], ym), color=GREY, lw=0.7, head=4)
        y = y0 - rg
        if i == 1:   # 둘째와 셋째 사이: 명세 ①의 빈틈을 다른 모델 세션이 지적(E21)
            T(ax, cols[1][0], y - 0.12, "12-17 00:4x  개요를 처음 보는 독자(다른 모델 세션)가 명세 ①이 docstring 문장 1 을 뺀 것을 지적",
              size=7.2, ha="left", color=TRUST_EDGE)
            y -= 0.42
    return save(fig, "transfer-runs")


def copies():
    for src, dst in (("k01_LHL구조.png", "lhl-structure.png"), ("k02_이체예시.png", "transfer-spec.png")):
        shutil.copyfile(ROOT / "paper" / "figures" / src, OUT / dst)
        print("사본", (OUT / dst).relative_to(ROOT))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    only = sys.argv[1:]
    for f in (release_map, embedding, methods, grading_pipeline, success_rates, breeze_steps, transfer_runs):
        if not only or f.__name__ in only or f.__name__.replace("_", "-") in only:
            f()
    if not only or "copies" in only:
        copies()
    if not only:
        words = sorted(set(" ".join(s.split()) for s in LABELS if s.strip()))
        WORDS.write_text("\n".join(words) + "\n", encoding="utf-8")
        print("그림 글자", WORDS.relative_to(ROOT), len(words), "줄")
    if PROBLEMS:
        print(f"점검: {len(PROBLEMS)}건 남음")
        sys.exit(1)
    print("점검: 모든 그림 0건")


if __name__ == "__main__":
    main()
