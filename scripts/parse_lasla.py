"""Parse l'OCR (tesseract) des pages « ordre décroissant de fréquence » du
Dictionnaire fréquentiel LASLA (1981) -> lasla_ocr.tsv (ordre, lemme OCR, qualificatif, total)."""
import re, glob, sys, os
D = os.path.join(os.path.dirname(__file__), '..', 'sources', 'ocr')
rows = []
for p in range(126, 166):
    for side in 'LR':
        f = f'{D}/{side}-{p}.txt'
        if not os.path.exists(f): continue
        for line in open(f, encoding='utf8'):
            line = line.strip()
            if not line or 'Total' in line or 'Dictionnaire' in line or 'L.A.S.L.A' in line: continue
            m = re.search(r'\d', line)
            if not m or not re.search(r'[A-Za-z]{2}', line[:m.start()]):
                continue  # numéros de page, débris
            head, nums = line[:m.start()], line[m.start():]
            toks = head.replace('"', 'M').split()
            lem, qual = [], []
            for t in toks:
                letters = [c for c in t if c.isalpha()]
                if not letters: continue
                if not qual and sum(c.isupper() for c in letters) >= max(1, len(letters) * 0.5):
                    lem.append(t)
                else:
                    qual.append(t)
            if not lem and qual:
                lem, qual = [qual[0]], qual[1:]
            nn = re.findall(r'\d+', nums.replace(' ', ' '))
            rows.append((p, side, ''.join(lem).strip(".,;:'!©"), ' '.join(qual), nums.strip(), ''))
with open(os.path.join(D, '..', 'lasla_ocr.tsv'), 'w', encoding='utf8') as o:
    o.write('ordre\tpage\tcol\tlemme_ocr\tqualif\tnombres\tnote\n')
    for i, r in enumerate(rows, 1):
        o.write('\t'.join(map(str, (i,) + r)) + '\n')
print(len(rows))
