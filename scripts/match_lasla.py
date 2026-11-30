"""Associe chaque lemme OCR du LASLA à une entrée du Wiktionnaire (kaikki) -> lasla_matched.tsv"""
import json, sys, csv, difflib, itertools, os
sys.path.insert(0, os.path.dirname(__file__))
from common import norm, variants
H = os.path.join(os.path.dirname(__file__), '..')
idx = json.load(open('/tmp/kidx.json'))
bylen = {}
for k in idx: bylen.setdefault((k[0], len(k)), []).append(k)
MAXROW = int(sys.argv[1]) if len(sys.argv) > 1 else 3400
def clean(s):
    import re
    s = re.split(r'(?<=[A-Z])[a-z]\.|\.', s)[0] if re.search(r'[a-z]\.|\.', s) and len(re.split(r'(?<=[A-Z])[a-z]\.|\.', s)[0])>1 else s
    s = s.replace('#', 'M').replace('0', 'O').replace('1', 'I').replace('!', 'I').replace('|', 'I').replace('l', 'I')
    s = ''.join(c for c in s if c.isalpha()).upper()
    return s
def cands(s):
    base = {s}
    for a, b in [('Y', 'V'), ('II', 'M'), ('IJ', 'M'), ('HM', 'M'), ('VH', 'VM'), ('H', 'M'), ('U', 'V'), ('B', 'R'), ('R', 'B'), ('E', 'F'), ('F', 'E'), ('C', 'G'), ('G', 'C'), ('O', 'Q'), ('Q', 'O'), ('N', 'M'), ('M', 'N')]:
        for x in list(base):
            if a in x: base.add(x.replace(a, b))
    out = []
    for x in base:
        for v in variants(norm(x)): out.append(v)
    return out
rows = list(csv.DictReader(open(f'{H}/sources/lasla_ocr.tsv'), delimiter='\t'))
out = open(f'{H}/sources/lasla_matched.tsv', 'w')
out.write('ordre\tlemme_ocr\tqualif\tcle\tmethode\tcandidats\n')
stats = {}
for r in rows[:MAXROW]:
    s = clean(r['lemme_ocr']); k0 = norm(s)
    method = ''; key = ''
    if k0 in idx: key, method = k0, 'exact'
    else:
        for v in variants(k0):
            if v in idx: key, method = v, 'graphie'; break
    if not key:
        for v in cands(s):
            if v in idx: key, method = v, 'ocr'; break
    if not key and k0:
        pool = list(itertools.chain.from_iterable(bylen.get((k0[0], L), []) for L in range(len(k0) - 2, len(k0) + 3)))
        m = difflib.get_close_matches(k0, pool, n=3, cutoff=0.75)
        if m: key, method = m[0], 'flou:' + ','.join(m)
    stats[method.split(':')[0]] = stats.get(method.split(':')[0], 0) + 1
    c = '; '.join(f'{w}/{p}' for w, p in idx.get(key, []))
    out.write(f"{r['ordre']}\t{r['lemme_ocr']}\t{r['qualif']}\t{key}\t{method}\t{c}\n")
print(stats)
