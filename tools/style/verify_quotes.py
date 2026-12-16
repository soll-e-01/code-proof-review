# Verify that quoted phrases occur in the source texts (whitespace-insensitive), print actual span
# usage: python -I -X utf8 verify_quotes.py QUOTES_TSV  (lines: file<TAB>quote)
import sys, re
def load(p):
    t = open(p, encoding="utf-8").read()
    return t
for line in open(sys.argv[1], encoding="utf-8"):
    line = line.rstrip("\n")
    if not line.strip() or line.startswith("#"):
        continue
    f, q = line.split("\t", 1)
    t = load(f)
    chars = [re.escape(c) for c in q if not c.isspace()]
    pat = r"\s*".join(chars)
    m = re.search(pat, t)
    if m:
        span = m.group(0).replace("\n", "⏎")
        same = "EXACT" if m.group(0) == q else "WS-DIFF"
        print(f"OK   {same:7s} {f.split('/')[-1][:38]:38s} | {span[:140]}")
    else:
        # try partial: first 15 non-space chars
        pat2 = r"\s*".join(chars[:12])
        m2 = re.search(pat2, t)
        hint = t[m2.start():m2.start()+160].replace("\n", "⏎") if m2 else "-"
        print(f"MISS         {f.split('/')[-1][:38]:38s} | {q[:60]} || hint: {hint}")
