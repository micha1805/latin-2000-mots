"""Outil de vérification : montage des lignes scannées du LASLA pour des numéros d'ordre donnés."""
import csv, sys, os
from PIL import Image, ImageDraw
H = os.path.join(os.path.dirname(__file__), '..', 'sources')
rows = {r['ordre']: r for r in csv.DictReader(open(f'{H}/lasla_ocr.tsv'), delimiter='\t')}
def lines(page, col):
    f = f'{H}/ocr/{col}-{page}.tsv'
    if not os.path.exists(f):
        os.system(f'tesseract {H}/ocr/{col}-{page}.png {H}/ocr/{col}-{page} --psm 6 tsv >/dev/null 2>&1')
    L = {}
    for r in csv.DictReader(open(f), delimiter='\t', quoting=csv.QUOTE_NONE):
        if r['level'] != '5' or not r['text'].strip(): continue
        k = (r['block_num'], r['par_num'], r['line_num'])
        x, y, w, h = map(int, (r['left'], r['top'], r['width'], r['height']))
        a = L.setdefault(k, [x, y, x + w, y + h, []])
        a[0] = min(a[0], x); a[1] = min(a[1], y); a[2] = max(a[2], x + w); a[3] = max(a[3], y + h); a[4].append(r['text'])
    return list(L.values())
ids = sys.argv[2:]; out = sys.argv[1]
crops = []
for i in ids:
    r = rows[i]; first = r['nombres'].split()[0] if r['nombres'] else ''
    best = None
    for x0, y0, x1, y1, t in lines(r['page'], r['col']):
        txt = ' '.join(t)
        if first and first in txt and r['lemme_ocr'][:3] in txt: best = (x0, y0, x1, y1); break
    if not best:
        for x0, y0, x1, y1, t in lines(r['page'], r['col']):
            if r['lemme_ocr'][:4] in ' '.join(t): best = (x0, y0, x1, y1); break
    im = Image.open(f"{H}/ocr/{r['col']}-{r['page']}.png")
    if best:
        c = im.crop((max(0, best[0] - 10), best[1] - 12, min(im.size[0], best[0] + 1300), best[3] + 12)).convert('L')
    else:
        c = Image.new('L', (1300, 60), 255)
    c = c.resize((c.size[0] // 2, c.size[1] // 2))
    lab = Image.new('L', (130, c.size[1]), 255); ImageDraw.Draw(lab).text((5, 5), i, fill=0)
    row = Image.new('L', (130 + c.size[0], c.size[1]), 255); row.paste(lab, (0, 0)); row.paste(c, (130, 0)); crops.append(row)
W = max(c.size[0] for c in crops); Ht = sum(c.size[1] for c in crops)
m = Image.new('L', (W, Ht), 255); y = 0
for c in crops: m.paste(c, (0, y)); y += c.size[1]
m.save(out); print(m.size)
