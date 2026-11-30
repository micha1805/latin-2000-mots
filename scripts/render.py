#!/usr/bin/env python3
"""Génère liste.md et liste.typ à partir de data/liste2000.tsv."""
import csv, re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(os.path.join(ROOT, 'data', 'liste2000.tsv')), delimiter='\t'))
STEP = 250
PROB_OVERRIDE = {'deinde/dein': 'd**ei**nde / d**ei**n (ei diphtongue) ou de**i**nde (hiatus)',
                 'proinde': 'pr**oi**nde (oi diphtongue) ou pro**i**nde (hiatus)'}

def dedupe(r):
    seen = []
    for x in r.split(' | '):
        x = x.replace('contestée (Lewis & Short : ancipite)', 'donnée commune (ancipite) par Lewis & Short')
        if x and x not in seen: seen.append(x)
    return ' ; '.join(seen)

def mdcell(s): return s.replace('|', '\\|')

# ---------- Markdown ----------
n_inc = sum(r['accent'] == 'incertain' for r in rows)
out = ["# Les 2000 mots latins les plus fréquents", "",
       "Voyelle tonique en **gras** (accent restitué, règle de la pénultième). "
       "Pas de gras sur les monosyllabes. ⚠️ = accent non vérifié, laissé sans gras "
       f"({n_inc} mots, voir la [dernière section](#accent-non-vérifié)).", "",
       "Sources et méthode : voir [README.md](README.md).", "", "## Sommaire", ""]
for a in range(0, len(rows), STEP):
    b = min(a + STEP, len(rows))
    out.append(f"- [{a+1}–{b}](#mots-{a+1}{b})")
out.append("- [Accent non vérifié](#accent-non-vérifié)")
for a in range(0, len(rows), STEP):
    b = min(a + STEP, len(rows))
    out += ["", f"## Mots {a+1}–{b}", "", "| n° | lemme | formes | nature | sens | source |", "|---:|---|---|---|---|---|"]
    for r in rows[a:b]:
        lem = r['lemme_md'] + (' ⚠️' if r['accent'] == 'incertain' else '')
        out.append('| ' + ' | '.join(mdcell(x) for x in [r['n'], lem, r['formes'], r['nature'], r['sens'], r['source']]) + ' |')
out += ["", "## Accent non vérifié", "",
        "Ces mots sont laissés **sans gras** dans la liste. L'accent « probable » est donné à titre indicatif, il n'est pas garanti.", "",
        "| n° | lemme | raison | accent probable (non garanti) |", "|---:|---|---|---|"]
for r in rows:
    if r['accent'] == 'incertain':
        prob = PROB_OVERRIDE.get(r['lemme'], r['accent_probable'])
        out.append('| ' + ' | '.join(mdcell(x) for x in [r['n'], r['lemme'], dedupe(r['raison']), prob]) + ' |')
open(os.path.join(ROOT, 'liste.md'), 'w').write('\n'.join(out) + '\n')

# ---------- Typst ----------
def tesc(s):
    return re.sub(r'([\\#\[\]*_`$<>@~/"])', r'\\\1', s) if s else s
def tlem(s):  # convertit le gras Markdown en #strong[] en échappant le reste
    parts = re.split(r'\*\*(.+?)\*\*', s)
    return ''.join(tesc(p) if i % 2 == 0 else '#strong[' + tesc(p) + ']' for i, p in enumerate(parts))

T = ['''#set document(title: "Les 2000 mots latins les plus fréquents", author: "Michel Plainchamp")
#set text(font: "Libertinus Serif", size: 9pt, lang: "fr")
#set page(paper: "a4", margin: (x: 1.4cm, top: 2cm, bottom: 1.8cm),
  header: context { if counter(page).get().first() > 1 [
    #set text(size: 8pt, fill: luma(90))
    _Les 2000 mots latins les plus fréquents_ #h(1fr) voyelle tonique en gras · ⚠ = accent non vérifié
    #v(-4pt) #line(length: 100%, stroke: 0.4pt + luma(150)) ] },
  footer: context [ #set text(size: 8pt); #h(1fr) #counter(page).display("1 / 1", both: true) #h(1fr) ])
#show heading.where(level: 1): set text(size: 18pt)
#show heading.where(level: 2): it => { pagebreak(weak: true); set text(size: 13pt); it; v(4pt) }

= Les 2000 mots latins les plus fréquents

Lemmes avec macrons ; la *voyelle tonique* est en gras (accent restitué de la prose classique, règle de la pénultième).
Les monosyllabes n'ont pas de gras. Les mots marqués ⚠ (''' + str(n_inc) + ''') sont laissés sans gras : leur accent n'a pas pu être vérifié (voir la dernière section).
Rangs 1–997 : Dickinson College Commentaries, _Latin Core Vocabulary_ ; suite : LASLA, _Dictionnaire fréquentiel et index inverse de la langue latine_ (Liège, 1981). Détails dans le README du dépôt.

#v(6pt)
''']
def table(rs):
    t = ['#table(columns: (auto, auto, 1.3fr, auto, 1.6fr), stroke: none, inset: (x: 3pt, y: 2.2pt),',
         '  fill: (_, y) => if y > 0 and calc.even(y) { luma(242) },',
         '  table.header([*n°*], [*lemme*], [*formes*], [*nature*], [*sens*]),']
    for r in rs:
        lem = tlem(r['lemme_md']) + (' ⚠' if r['accent'] == 'incertain' else '')
        t.append('  [' + '], ['.join([r['n'], lem, tesc(r['formes']), tesc(r['nature']), tesc(r['sens'])]) + '],')
    t.append(')')
    return '\n'.join(t)
for a in range(0, len(rows), STEP):
    b = min(a + STEP, len(rows))
    T.append(f'\n== Mots {a+1}–{b}\n' + table(rows[a:b]))
T.append('\n== Accent non vérifié\nCes mots sont laissés sans gras dans la liste. L\'accent « probable » est indicatif, non garanti.\n')
T.append('#table(columns: (auto, auto, 1fr, auto), stroke: none, inset: 3pt, fill: (_, y) => if y > 0 and calc.even(y) { luma(242) },')
T.append('  table.header([*n°*], [*lemme*], [*raison*], [*accent probable*]),')
for r in rows:
    if r['accent'] == 'incertain':
        prob = PROB_OVERRIDE.get(r['lemme'], r['accent_probable'])
        T.append('  [' + '], ['.join([r['n'], tesc(r['lemme']), tesc(dedupe(r['raison'])), tlem(prob)]) + '],')
T.append(')')
open(os.path.join(ROOT, 'liste.typ'), 'w').write('\n'.join(T) + '\n')
print('ok', len(rows), n_inc)
