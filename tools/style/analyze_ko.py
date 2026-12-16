# Rough structure stats for a Korean corpus txt: headings, section shares (by Hangul chars), figure/table captions,
# reference count, sentence-ending counts.
# usage: python -I -X utf8 analyze_ko.py FILE [--head-re REGEX]
import sys, re, collections
path = sys.argv[1]
head_re = re.compile(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[2] == "--head-re" else \
    re.compile(r"^\s*((\d+\.\s*[\uac00-\ud7a3A-Za-z])|(\d+\.\d+(\.\d+)?\s+[\uac00-\ud7a3A-Za-z])|([ⅠⅡⅢⅣⅤⅥⅦ]+\.\s*\S)|([IVX]+\.\s+\S)|(참고문헌|참 고 문 헌|용어해설|약어 정리)\s*$)")
lines = open(path, encoding="utf-8").read().split("\n")[2:]
noise = re.compile(r"^(\[PDF p\.\d+\]|특집원고|\d{4}\. \d+|정보과학회지|\d+|.*전자통신동향분석.*|.*정보과학회지.*\d+)$")
sections = []  # (heading, hangul_count)
cur = "(front)"
cnt = collections.OrderedDict()
cnt[cur] = 0
figs, tabs = set(), set()
refs = 0
in_refs = False
for ln in lines:
    s = ln.strip()
    if not s or noise.match(s):
        continue
    m = head_re.match(s)
    if m and len(s) < 60 and not s.endswith("다.") and not re.match(r"^\d+\.\d+\s*[%배]", s):
        cur = s
        cnt.setdefault(cur, 0)
        in_refs = s.replace(" ", "").startswith("참고문헌")
        continue
    if re.match(r"^\[\s*\d+\s*\]", s) or (in_refs and re.match(r"^\d+\.\s", s)):
        refs += 1
    for f in re.findall(r"(?:^|\s|\[)(그림|Figure|Fig\.)\s*(\d+)", s):
        figs.add(f[1])
    for t in re.findall(r"(?:^|\s|\[)(표|Table)\s*(\d+)", s):
        tabs.add(t[1])
    cnt[cur] += len(re.findall(r"[가-힣]", s))
total = sum(v for k, v in cnt.items() if not k.replace(" ", "").startswith("참고문헌"))
print("FILE", path.split("/")[-1].split("\\")[-1])
print("hangul_total(excl refs)", total)
for k, v in cnt.items():
    share = 100.0 * v / total if total else 0
    print(f"  {share:5.1f}%  {v:6d}  {k[:70]}")
top = collections.OrderedDict()
for k, v in cnt.items():
    mm = re.match(r"^\s*(\d+|[ⅠⅡⅢⅣⅤⅥⅦ]+|[IVX]+)\.", k)
    key = (mm.group(1) + ". " + k[mm.end():].strip()[:30]) if mm and not re.match(r"^\s*\d+\.\d", k) else None
    if key:
        top[key] = top.get(key, 0) + v; last = key
    elif re.match(r"^\s*\d+\.\d", k) and top:
        top[last] += v
    else:
        top[k[:30]] = top.get(k[:30], 0) + v; last = k[:30]
print("TOP-LEVEL:", " | ".join(f"{k} {100.0*v/total:.0f}%" for k, v in top.items() if not k.replace(" ", "").startswith("참고문헌")))
body = " ".join(l.strip() for l in lines)
ends = collections.Counter()
for m in re.finditer(r"([가-힣])[\.\)]?(?=\s|$)", body):
    pass
sent_end = re.findall(r"([가-힣]{1,2})\.(?=\s|$)", body)
c = collections.Counter(w[-1] for w in sent_end)
print("figure numbers seen:", sorted(figs, key=int), " table numbers seen:", sorted(tabs, key=int), " ref-lines:", refs)
print("sentence-final syllable before '.':", c.most_common(12))
nominal = sum(c[x] for x in ["함", "음", "임", "됨", "능", "망", "정", "표", "시", "가", "중", "상", "약"])
print("  '다.' count:", c["다"], " '함/음/임/됨.' count:", c["함"] + c["음"] + c["임"] + c["됨"])
