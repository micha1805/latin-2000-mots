#!/usr/bin/env python3
"""Génère catulle5.typ.
Texte : DCC (dcc.dickinson.edu/catullus/5). Scansion : hypotactic.com (hypotactic_c5.json),
recontrôlée à la main. Ictus : positions 1, 3, 6, 8, 10 (Allen & Greenough §625.11)."""
import json, re, os
H = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hypotactic_c5.json')))
TEXT = """Vīvāmus, mea Lesbia, atque amēmus,
rūmōrēsque senum sevēriōrum
omnēs ūnius aestimēmus assis!
Sōlēs occidere et redīre possunt:
nōbīs cum semel occidit brevis lūx,
nox est perpetua ūna dormienda.
Dā mī bāsia mīlle, deinde centum,
dein mīlle altera, dein secunda centum,
deinde usque altera mīlle, deinde centum.
Dein, cum mīlia multa fēcerīmus,
conturbābimus illa, nē sciāmus,
aut nē quis malus invidēre possit,
cum tantum sciat esse bāsiōrum.""".split('\n')
# syllabe accentuée, comptée depuis la fin (2 = pénultième, 3 = antépénultième).
# 0 = monosyllabe (pas de gras) ; None = incertain (⚠).
ACC = dict(vīvāmus=2, mea=2, lesbia=3, atque=2, amēmus=2, rūmōrēsque=2, senum=2, sevēriōrum=2,
  omnēs=2, ūnius=3, aestimēmus=2, assis=2, sōlēs=2, occidere=3, et=0, redīre=2, possunt=2,
  nōbīs=2, cum=0, semel=2, occidit=3, brevis=2, lūx=0, nox=0, est=0, perpetua=3, ūna=2,
  dormienda=2, dā=0, mī=0, bāsia=3, mīlle=2, deinde=None, centum=2, dein=None, altera=3,
  secunda=2, usque=2, mīlia=3, multa=2, fēcerīmus=2, conturbābimus=3, illa=2, nē=0,
  sciāmus=2, aut=0, quis=0, malus=2, invidēre=2, possit=2, tantum=2, sciat=2, esse=2, bāsiōrum=2)
ICTUS = {1, 3, 6, 8, 10}
VOW = 'aeiouyāēīōūȳAEIOUĀĒĪŌŪ'

def esc(s): return re.sub(r'([\\#\[\]*_`$<>@~/"])', r'\\\1', s)

def bold_vowel(syl, diph_ei=False):
    """met en gras le noyau vocalique d'une syllabe (diphtongue = 2 lettres)"""
    m = None
    for pat in (['ae', 'au', 'oe'] + (['ei'] if diph_ei else [])):
        i = syl.lower().find(pat)
        if i >= 0: m = (i, i + 2); break
    if not m:
        s = syl
        start = 0
        if s.lower().startswith('qu'): start = 2
        for i in range(start, len(s)):
            if s[i] in VOW:
                # u de « qu » / « gu » consonne
                m = (i, i + 1); break
    a, b = m
    return esc(syl[:a]) + '#strong[' + esc(syl[a:b]) + ']' + esc(syl[b:])

def word_syllables_prose(w):
    from_end = ACC[w.lower()]
    return from_end

# ---------- version prose ----------
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'scripts'))
from accent import stress, render
def prose_word(w):
    k = ACC[w.lower()]
    if k is None: return esc(w) + '#super[⚠]'
    if k == 0: return esc(w)
    r = stress(w)
    md = render(w, r['idx'], 'md')
    return re.sub(r'\*\*(.+?)\*\*', lambda m: '#strong[' + m.group(1) + ']', esc(md).replace('\\*', '*'))
def prose_line(line):
    return re.sub(r'[^\s,.:!;]+', lambda m: prose_word(m.group(0)), line)

# ---------- version poétique ----------
def poetic(li):
    words = H[li]
    latin = [w for w in re.findall(r'[^\s,.:!;]+', TEXT[li])]
    assert len(latin) == len(words), (li, latin, words)
    cells = []   # (texte syllabe typst, poids, est_accent)
    shown = []   # texte avec élisions
    for w, sy in zip(latin, words):
        k = ACC[w.lower()]
        n = len(sy)
        stressed = None if not k else n - k
        # dans le vers, deinde compte 2 syllabes (dein-de) : accent sur la 1re, diphtongue ei
        if w.lower() == 'deinde': stressed = 0
        parts = []
        for i, (t, c) in enumerate(sy):
            clean = re.sub(r'[,.:!;]', '', t)
            if c == 'elided':
                parts.append('#text(fill: luma(140))[(' + esc(clean) + ')]')
                continue
            txt = bold_vowel(clean, diph_ei=True) if i == stressed else esc(clean)
            cells.append((txt, '–' if c == 'long' else '∪', i == stressed))
            parts.append(txt)
        shown.append(''.join(parts))
    return cells, shown

out = []
out.append('''#set document(title: "Catulle 5 — Vīvāmus, mea Lesbia", author: "Michel Plainchamp")
#set text(font: "Libertinus Serif", size: 11pt, lang: "fr")
#set page(paper: "a4", margin: (x: 2cm, top: 2.2cm, bottom: 2cm),
  header: context { if counter(page).get().first() > 1 [
    #set text(size: 8pt, fill: luma(90))
    _Catulle, poème 5_ #h(1fr) accent en gras · ictus ● · ⚠ = accent non vérifié
    #v(-4pt) #line(length: 100%, stroke: 0.4pt + luma(150)) ] },
  footer: context [ #set text(size: 8pt); #h(1fr) #counter(page).display("1 / 1", both: true) #h(1fr) ])
#set par(justify: true)
#show heading.where(level: 1): set text(size: 20pt)
#show heading.where(level: 2): set text(size: 14pt)
#let poeme(lignes, taille: 12pt) = grid(columns: (2.2em, auto), row-gutter: 0.62em, column-gutter: 0.6em,
  ..lignes.enumerate().map(((i, l)) => (align(right, text(size: 8pt, fill: luma(110), str(i + 1))), text(size: taille, l))).flatten())

= Catulle, poème 5
#text(size: 13pt)[_Vīvāmus, mea Lesbia_ — texte, accent, scansion, note de lecture]
#v(4pt)
''')
# 1. texte
out.append('''== 1. Texte latin (avec macrons)
Texte et macrons : _Dickinson College Commentaries_, Catullus, poème 5 (https://dcc.dickinson.edu/catullus/5).
La page de la DCC n'indique pas l'édition critique suivie. Variantes graphiques ailleurs : _quum_ pour _cum_ (v. 5, 10, 13), _ūsque_ pour _usque_ (v. 9) ; le _u_ de _usque_ est bref (Lewis & Short), comme le note la DCC.
#v(6pt)
#poeme((''' + ', '.join('[' + esc(l) + ']' for l in TEXT) + '''))
''')
# 2. prose
out.append('''== 2. Version « prose » : accent de mot
Chaque mot est lu isolément avec son accent normal (règle de la pénultième). Seule la *voyelle* accentuée est en gras (les deux lettres pour une diphtongue) ; les monosyllabes n'ont pas de gras. Avec l'enclitique _-que_, l'accent tombe sur la syllabe qui précède : _rūmōr#strong[ē]sque_. ⚠ = accent non vérifié, laissé sans gras (voir la note).
#v(6pt)
#poeme((''' + ', '.join('[' + prose_line(l) + ']' for l in TEXT) + '''))
#v(4pt)
#text(size: 9.5pt)[
- ⚠ _deinde_, _dein_ : en prose, on hésite entre _ei_ diphtongue (_d#strong[ei]nde_) et hiatus (_de#strong[i]nde_) ; je ne tranche pas. Dans le vers, la métrique impose _dein_ en une syllabe et _deinde_ en deux (voir § 3).
- _ūnius_ (v. 3) : Catulle a ici un _i_ bref (licence poétique attestée par le mètre) ; d'où _#strong[ū]nius_. En prose classique, la forme normale est _ūnīus_ → _ūn#strong[ī]us_.
- _fēcerīmus_ (v. 10) : _ī_ long garanti par le mètre (position 10, lourde) ; d'où _fēcer#strong[ī]mus_. La forme courante _fēcerimus_ (_i_ bref) serait accentuée _fēc#strong[e]rimus_.
]
''')
# 3. poétique
out.append('''== 3. Version poétique : hendécasyllabes phaléciens
Schéma : #box[$times$ $times$ | – ∪ ∪ – | ∪ – | ∪ – $times$] (11 positions ; « base éolienne », choriambe, fin iambique). Chez Catulle 5, la base est toujours – –.

Conventions :
- *–* = syllabe *lourde*, *∪* = syllabe *légère* (c'est le *poids de la syllabe*, pas la longueur de la voyelle).
- *●* = ictus (temps fort du mètre), placé par convention aux positions 1, 3, 6, 8, 10 (Allen & Greenough, _New Latin Grammar_ § 625.11 : pentapodie logaédique avec dactyle en 2#super[e] place).
- *gras* = voyelle portant l'accent de mot ; #text(fill: luma(140))[(gris)] = syllabe élidée, non prononcée ; ‿ = liaison par élision.
- _deinde_ compte deux syllabes dans le vers (_dein-de_) : accent sur la première, _d#strong[ei]nde_ ; _dein_ est un monosyllabe.
- Scansion vérifiée contre hypotactic.com (David Chamberlain, Catullus 5) et recontrôlée syllabe par syllabe.
#v(6pt)
''')
coinc_tot = 0
for li in range(13):
    cells, shown = poetic(li)
    assert len(cells) == 11
    weights = [c[1] for c in cells]
    note = ''
    if li == 5:  # dormienda : -da final léger
        weights[10] = '∪'
        note = '#super[\\*]'
    # ligne affichée avec élisions
    words_shown = []
    for i, w in enumerate(shown):
        words_shown.append(w)
    disp = ' '.join(words_shown)
    disp = re.sub(r'\)\] ', ')]‿', disp)
    coinc = sum(1 for p, c in enumerate(cells, 1) if c[2] and p in ICTUS)
    acc = sum(1 for c in cells if c[2])
    coinc_tot += coinc
    out.append(f'#block(breakable: false)[#text(size: 8pt, fill: luma(110))[{li+1}] #h(0.4em) #text(size: 12pt)[{disp}]\n'
               '#v(-2pt)\n#table(columns: (3.2em,) + (1fr,) * 11, stroke: none, align: center, inset: (x: 1pt, y: 2pt),\n'
               '  [], ' + ', '.join(f'text(size: 6.5pt, fill: luma(130))[{p}]'.join(['[#', ']']) for p in range(1, 12)) + ',\n'
               '  text(size: 8pt)[syll.], ' + ', '.join('[' + c[0] + ']' for c in cells) + ',\n'
               '  text(size: 8pt)[poids], ' + ', '.join('[' + w + (note if (li == 5 and i == 10) else '') + ']' for i, w in enumerate(weights)) + ',\n'
               '  text(size: 8pt)[ictus], ' + ', '.join('[' + ('●' if p in ICTUS else '') + ']' for p in range(1, 12)) + ',\n'
               f')\n#align(right, text(size: 8pt, fill: luma(100))[accent de mot sur un temps fort : {coinc} / {acc}])\n#v(4pt)]\n')
out.append('#text(size: 9pt)[\\* _dormienda_ : la dernière syllabe _-da_ est légère, mais la dernière position du vers est indifférente (_anceps_, « brevis in longo ») ; hypotactic.com note la position comme longue.]\n')
open('catulle5.typ', 'w').write('\n'.join(out) + open('note.typ').read())
print('coincidences', coinc_tot)
