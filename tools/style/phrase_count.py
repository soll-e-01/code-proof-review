# Count review-type Korean phrases across corpus files (presence per file + total occurrences)
# usage: python -I -X utf8 phrase_count.py CORPUS_DIR
import sys, re, os, glob, json
d = sys.argv[1]
files = sorted(glob.glob(os.path.join(d, "*.txt")))

def load(p):
    t = open(p, encoding="utf-8").read().split("\n", 2)[2]
    t = re.sub(r"\[PDF p\.\d+\]", " ", t)
    # drop running headers / page numbers
    t = re.sub(r"(?m)^(특집원고|\d{4}\. \d+|정보과학회지|\d+|.*전자통신동향분석 제\d+권.*|조영후 외 /.*|KISTEP 브리프 \d+|AI 자율제조)\s*$", "", t)
    if "spri" in os.path.basename(p) or "kistep" in os.path.basename(p):
        t = t.replace("\n", " ")
    else:
        t = t.replace("\n", "")
    return re.sub(r"[ \t]+", " ", t)

P = [
 ("이 글에서는", r"이 글에서는"), ("본 글에서는", r"본 글에서는"), ("본고에서는/본 고에서는", r"본\s?고에서는"),
 ("본 원고에서는", r"본 원고에서는"),
 ("~를 소개한다/소개하였다/소개하고자", r"소개한다|소개하였다|소개하고자|소개하고 "),
 ("살펴본다/살펴보았다/살펴보고자", r"살펴본다|살펴보았다|살펴보고자"), ("살펴보자", r"살펴보자"),
 ("~장에서는 (구성 안내)", r"[2-6]장에서는"), ("구성은 다음과 같다", r"구성은 다음과 같다"),
 ("요약하면 다음과 같다", r"요약하면 다음과 같다"),
 ("예를 들어", r"예를 들어"), ("즉,", r"즉,"), ("따라서", r"따라서"), ("그러나", r"그러나"), ("하지만", r"하지만"),
 ("이러한 한계", r"이러한 한계"), ("한계가 있다/한계를 보이", r"한계가 있다|한계가 있었|한계를 보이|한계를 지닌|한계점"),
 ("~를 의미한다/뜻한다", r"의미한다|뜻한다"), ("~라고 부른다/부르며", r"라고 부른다|이라고 부른다|라고 부르|이라고 한다"),
 ("~를 가정한다", r"가정한다|가정하자|가정하며"),
 ("제안되었다/제안하였다/제안한다", r"제안되었다|제안하였다|제안한다|제안되었으나|제안된"),
 ("발표되었다/발표", r"발표되었다|발표했|발표한"),
 ("~에 따르면", r"에 따르면"),
 ("후속 연구/향후 연구/앞으로의 연구", r"후속 연구|향후 연구|앞으로의 연구|향후에는"),
 ("필요가 있다/필요하다", r"필요가 있다|필요가 있음|필요하다"),
 ("기대한다/기대해 본다/기대된다", r"기대한다|기대해 본다|기대된다|기대할 수 있다"),
 ("~되기를 바란다", r"되기를 바란다|바랍니다"),
 ("시사점/시사하는 바", r"시사점|시사하는 바"),
 ("주목받고 있다/주목", r"주목받고 있다|주목받았|주목할"),
 ("열린 문제/남아 있다", r"열린 문제|남아 있다"),
 ("~로 보인다/예상된다", r"로 보인다|것으로 보인다|예상된다|전망된다"),
 ("~임(개조식)", r"[가-힣]임(?=[\s.,)]|$)"), ("~함(개조식)", r"[가-힣]함(?=[\s.,)]|$)"),
]
rows = []
CODE = {"kiise_2026-10_triosecuris_kimyh": "K1", "kiise_2025-10_optimuzz_jang_heo": "K2", "kiise_2024-08_llm_spec_kimmj": "K3",
        "kiise_2025-10_symexec_limits_so": "K4", "kiise_2026-10_secure_codegen_kimhs": "K5", "etri_trends_2025-40-5_binary_code_analysis": "K6",
        "spri_aibrief_2026-11_p15-16_research_items": "K7", "kistep_brief183_ai_manufacturing": "K8"}
names = [os.path.basename(f)[:-4] for f in files]
texts = {n: load(f) for n, f in zip(names, files)}
for label, rx in P:
    pres = {}
    for n in names:
        c = len(re.findall(rx, texts[n]))
        if c:
            pres[n] = c
    rows.append((label, len(pres), sum(pres.values()), pres))
out = {"files": names, "rows": [{"phrase": r[0], "n_files": r[1], "total": r[2], "per_file": r[3]} for r in rows]}
for r in rows:
    print(f"{r[1]:2d}/{len(names)}  tot={r[2]:4d}  {r[0]}  " + ", ".join(f"{CODE.get(k, k[:12])}:{v}" for k, v in r[3].items()))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), "phrase_counts.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# sentence-final style per file
print()
for n in names:
    t = texts[n]
    da = len(re.findall(r"[가-힣]다\.(?=\s|$|[^가-힣])", t))
    nom = len(re.findall(r"[가-힣](?:함|음|임|됨)(?=\s|$|\.)", t))
    print(f"{n[:45]:45s}  '~다.' {da:4d}   '~함/음/임/됨' {nom:4d}")
