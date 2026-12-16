# Style metrics for Korean corpus files: sentence length, term-in-parentheses, captions, reference examples
# usage: python -I -X utf8 style_metrics.py FILE CODE JOIN(""|" ")
import sys, re, statistics
f, code, join = sys.argv[1], sys.argv[2], sys.argv[3]
raw = open(f, encoding="utf-8").read().split("\n", 2)[2]
lines = raw.split("\n")
# captions
caps = [l.strip() for l in lines if re.match(r"^\s*(\[?그림\]?|\[?표\]?|<그림|<표|Fig\.|Table)\s*\d+", l.strip())]
# body before references
body = raw
m = re.search(r"\n\s*(참고문헌|References|참 고 문 헌)\s*\n", raw)
refs = raw[m.end():].split("\n") if m else []
if m:
    body = raw[:m.start()]
body = re.sub(r"\[PDF p\.\d+\]", " ", body)
t = (join).join(body.split("\n"))
t = re.sub(r"\s+", " ", t)
sents = re.split(r"(?<=다\.)\s|(?<=다\?)\s|(?<=까\?)\s", t)
das = [s.strip() for s in sents if s.strip().endswith("다.")]
lens = [len(s) for s in das]
paren = re.findall(r"[가-힣]+\s?\((?:[A-Za-z][A-Za-z0-9 \-/,]+)\)", t)
print(f"{code}: 다.-sentences={len(das)} median_len={statistics.median(lens) if lens else 0} mean_len={round(statistics.mean(lens),1) if lens else 0} p90={sorted(lens)[int(len(lens)*0.9)] if lens else 0}")
print(f"{code}: 한글(English) first-use pattern count={len(paren)} e.g. {paren[:6]}")
print(f"{code}: captions({len(caps)}): " + " || ".join(c[:70] for c in caps[:8]))
rl = [r.strip() for r in refs if r.strip()]
print(f"{code}: ref sample: " + " || ".join(x[:120] for x in rl[:3]))
