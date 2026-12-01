#set document(title: "Catulle 5 — Vīvāmus, mea Lesbia", author: "Michel Plainchamp")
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

== 1. Texte latin (avec macrons)
Texte et macrons : _Dickinson College Commentaries_, Catullus, poème 5 (https://dcc.dickinson.edu/catullus/5).
La page de la DCC n'indique pas l'édition critique suivie. Variantes graphiques ailleurs : _quum_ pour _cum_ (v. 5, 10, 13), _ūsque_ pour _usque_ (v. 9) ; le _u_ de _usque_ est bref (Lewis & Short), comme le note la DCC.
#v(6pt)
#poeme(([Vīvāmus, mea Lesbia, atque amēmus,], [rūmōrēsque senum sevēriōrum], [omnēs ūnius aestimēmus assis!], [Sōlēs occidere et redīre possunt:], [nōbīs cum semel occidit brevis lūx,], [nox est perpetua ūna dormienda.], [Dā mī bāsia mīlle, deinde centum,], [dein mīlle altera, dein secunda centum,], [deinde usque altera mīlle, deinde centum.], [Dein, cum mīlia multa fēcerīmus,], [conturbābimus illa, nē sciāmus,], [aut nē quis malus invidēre possit,], [cum tantum sciat esse bāsiōrum.]))

== 2. Version « prose » : accent de mot
Chaque mot est lu isolément avec son accent normal (règle de la pénultième). Seule la *voyelle* accentuée est en gras (les deux lettres pour une diphtongue) ; les monosyllabes n'ont pas de gras. Avec l'enclitique _-que_, l'accent tombe sur la syllabe qui précède : _rūmōr#strong[ē]sque_. ⚠ = accent non vérifié, laissé sans gras (voir la note).
#v(6pt)
#poeme(([Vīv#strong[ā]mus, m#strong[e]a L#strong[e]sbia, #strong[a]tque am#strong[ē]mus,], [rūmōr#strong[ē]sque s#strong[e]num sevēri#strong[ō]rum], [#strong[o]mnēs #strong[ū]nius aestim#strong[ē]mus #strong[a]ssis!], [S#strong[ō]lēs occ#strong[i]dere et red#strong[ī]re p#strong[o]ssunt:], [n#strong[ō]bīs cum s#strong[e]mel #strong[o]ccidit br#strong[e]vis lūx,], [nox est perp#strong[e]tua #strong[ū]na dormi#strong[e]nda.], [Dā mī b#strong[ā]sia m#strong[ī]lle, deinde#super[⚠] c#strong[e]ntum,], [dein#super[⚠] m#strong[ī]lle #strong[a]ltera, dein#super[⚠] sec#strong[u]nda c#strong[e]ntum,], [deinde#super[⚠] #strong[u]sque #strong[a]ltera m#strong[ī]lle, deinde#super[⚠] c#strong[e]ntum.], [Dein#super[⚠], cum m#strong[ī]lia m#strong[u]lta fēcer#strong[ī]mus,], [conturb#strong[ā]bimus #strong[i]lla, nē sci#strong[ā]mus,], [aut nē quis m#strong[a]lus invid#strong[ē]re p#strong[o]ssit,], [cum t#strong[a]ntum sc#strong[i]at #strong[e]sse bāsi#strong[ō]rum.]))
#v(4pt)
#text(size: 9.5pt)[
- ⚠ _deinde_, _dein_ : en prose, on hésite entre _ei_ diphtongue (_d#strong[ei]nde_) et hiatus (_de#strong[i]nde_) ; je ne tranche pas. Dans le vers, la métrique impose _dein_ en une syllabe et _deinde_ en deux (voir § 3).
- _ūnius_ (v. 3) : Catulle a ici un _i_ bref (licence poétique attestée par le mètre) ; d'où _#strong[ū]nius_. En prose classique, la forme normale est _ūnīus_ → _ūn#strong[ī]us_.
- _fēcerīmus_ (v. 10) : _ī_ long garanti par le mètre (position 10, lourde) ; d'où _fēcer#strong[ī]mus_. La forme courante _fēcerimus_ (_i_ bref) serait accentuée _fēc#strong[e]rimus_.
]

== 3. Version poétique : hendécasyllabes phaléciens
Schéma : #box[$times$ $times$ | – ∪ ∪ – | ∪ – | ∪ – $times$] (11 positions ; « base éolienne », choriambe, fin iambique). Chez Catulle 5, la base est toujours – –.

Conventions :
- *–* = syllabe *lourde*, *∪* = syllabe *légère* (c'est le *poids de la syllabe*, pas la longueur de la voyelle).
- *●* = ictus (temps fort du mètre), placé par convention aux positions 1, 3, 6, 8, 10 (Allen & Greenough, _New Latin Grammar_ § 625.11 : pentapodie logaédique avec dactyle en 2#super[e] place).
- *gras* = voyelle portant l'accent de mot ; #text(fill: luma(140))[(gris)] = syllabe élidée, non prononcée ; ‿ = liaison par élision.
- _deinde_ compte deux syllabes dans le vers (_dein-de_) : accent sur la première, _d#strong[ei]nde_ ; _dein_ est un monosyllabe.
- Scansion vérifiée contre hypotactic.com (David Chamberlain, Catullus 5) et recontrôlée syllabe par syllabe.
#v(6pt)

#block(breakable: false)[#text(size: 8pt, fill: luma(110))[1] #h(0.4em) #text(size: 12pt)[Vīv#strong[ā]mus m#strong[e]a L#strong[e]sbi#text(fill: luma(140))[(a)]‿#strong[a]t#text(fill: luma(140))[(que)]‿am#strong[ē]mus]
#v(-2pt)
#table(columns: (3.2em,) + (1fr,) * 11, stroke: none, align: center, inset: (x: 1pt, y: 2pt),
  [], [#text(size: 6.5pt, fill: luma(130))[1]], [#text(size: 6.5pt, fill: luma(130))[2]], [#text(size: 6.5pt, fill: luma(130))[3]], [#text(size: 6.5pt, fill: luma(130))[4]], [#text(size: 6.5pt, fill: luma(130))[5]], [#text(size: 6.5pt, fill: luma(130))[6]], [#text(size: 6.5pt, fill: luma(130))[7]], [#text(size: 6.5pt, fill: luma(130))[8]], [#text(size: 6.5pt, fill: luma(130))[9]], [#text(size: 6.5pt, fill: luma(130))[10]], [#text(size: 6.5pt, fill: luma(130))[11]],
  text(size: 8pt)[syll.], [Vī], [v#strong[ā]], [mus], [m#strong[e]], [a], [L#strong[e]s], [bi], [#strong[a]t], [a], [m#strong[ē]], [mus],
  text(size: 8pt)[poids], [–], [–], [–], [∪], [∪], [–], [∪], [–], [∪], [–], [–],
  text(size: 8pt)[ictus], [●], [], [●], [], [], [●], [], [●], [], [●], [],
)
#align(right, text(size: 8pt, fill: luma(100))[accent de mot sur un temps fort : 3 / 5])
#v(4pt)]

#block(breakable: false)[#text(size: 8pt, fill: luma(110))[2] #h(0.4em) #text(size: 12pt)[rūmōr#strong[ē]sque s#strong[e]num sevēri#strong[ō]rum]
#v(-2pt)
#table(columns: (3.2em,) + (1fr,) * 11, stroke: none, align: center, inset: (x: 1pt, y: 2pt),
  [], [#text(size: 6.5pt, fill: luma(130))[1]], [#text(size: 6.5pt, fill: luma(130))[2]], [#text(size: 6.5pt, fill: luma(130))[3]], [#text(size: 6.5pt, fill: luma(130))[4]], [#text(size: 6.5pt, fill: luma(130))[5]], [#text(size: 6.5pt, fill: luma(130))[6]], [#text(size: 6.5pt, fill: luma(130))[7]], [#text(size: 6.5pt, fill: luma(130))[8]], [#text(size: 6.5pt, fill: luma(130))[9]], [#text(size: 6.5pt, fill: luma(130))[10]], [#text(size: 6.5pt, fill: luma(130))[11]],
  text(size: 8pt)[syll.], [rū], [mō], [r#strong[ē]s], [que], [s#strong[e]], [num], [se], [vē], [ri], [#strong[ō]], [rum],
  text(size: 8pt)[poids], [–], [–], [–], [∪], [∪], [–], [∪], [–], [∪], [–], [–],
  text(size: 8pt)[ictus], [●], [], [●], [], [], [●], [], [●], [], [●], [],
)
#align(right, text(size: 8pt, fill: luma(100))[accent de mot sur un temps fort : 2 / 3])
#v(4pt)]

#block(breakable: false)[#text(size: 8pt, fill: luma(110))[3] #h(0.4em) #text(size: 12pt)[#strong[o]mnēs #strong[ū]nius aestim#strong[ē]mus #strong[a]ssis]
#v(-2pt)
#table(columns: (3.2em,) + (1fr,) * 11, stroke: none, align: center, inset: (x: 1pt, y: 2pt),
  [], [#text(size: 6.5pt, fill: luma(130))[1]], [#text(size: 6.5pt, fill: luma(130))[2]], [#text(size: 6.5pt, fill: luma(130))[3]], [#text(size: 6.5pt, fill: luma(130))[4]], [#text(size: 6.5pt, fill: luma(130))[5]], [#text(size: 6.5pt, fill: luma(130))[6]], [#text(size: 6.5pt, fill: luma(130))[7]], [#text(size: 6.5pt, fill: luma(130))[8]], [#text(size: 6.5pt, fill: luma(130))[9]], [#text(size: 6.5pt, fill: luma(130))[10]], [#text(size: 6.5pt, fill: luma(130))[11]],
  text(size: 8pt)[syll.], [#strong[o]m], [nēs], [#strong[ū]], [ni], [us], [aes], [ti], [m#strong[ē]], [mus], [#strong[a]s], [sis],
  text(size: 8pt)[poids], [–], [–], [–], [∪], [∪], [–], [∪], [–], [∪], [–], [–],
  text(size: 8pt)[ictus], [●], [], [●], [], [], [●], [], [●], [], [●], [],
)
#align(right, text(size: 8pt, fill: luma(100))[accent de mot sur un temps fort : 4 / 4])
#v(4pt)]

#block(breakable: false)[#text(size: 8pt, fill: luma(110))[4] #h(0.4em) #text(size: 12pt)[s#strong[ō]lēs occ#strong[i]de#text(fill: luma(140))[(re)]‿et red#strong[ī]re p#strong[o]ssunt]
#v(-2pt)
#table(columns: (3.2em,) + (1fr,) * 11, stroke: none, align: center, inset: (x: 1pt, y: 2pt),
  [], [#text(size: 6.5pt, fill: luma(130))[1]], [#text(size: 6.5pt, fill: luma(130))[2]], [#text(size: 6.5pt, fill: luma(130))[3]], [#text(size: 6.5pt, fill: luma(130))[4]], [#text(size: 6.5pt, fill: luma(130))[5]], [#text(size: 6.5pt, fill: luma(130))[6]], [#text(size: 6.5pt, fill: luma(130))[7]], [#text(size: 6.5pt, fill: luma(130))[8]], [#text(size: 6.5pt, fill: luma(130))[9]], [#text(size: 6.5pt, fill: luma(130))[10]], [#text(size: 6.5pt, fill: luma(130))[11]],
  text(size: 8pt)[syll.], [s#strong[ō]], [lēs], [oc], [c#strong[i]], [de], [et], [red], [#strong[ī]], [re], [p#strong[o]s], [sunt],
  text(size: 8pt)[poids], [–], [–], [–], [∪], [∪], [–], [∪], [–], [∪], [–], [–],
  text(size: 8pt)[ictus], [●], [], [●], [], [], [●], [], [●], [], [●], [],
)
#align(right, text(size: 8pt, fill: luma(100))[accent de mot sur un temps fort : 3 / 4])
#v(4pt)]

#block(breakable: false)[#text(size: 8pt, fill: luma(110))[5] #h(0.4em) #text(size: 12pt)[n#strong[ō]bīs cum s#strong[e]mel #strong[o]ccidit br#strong[e]vis lūx]
#v(-2pt)
#table(columns: (3.2em,) + (1fr,) * 11, stroke: none, align: center, inset: (x: 1pt, y: 2pt),
  [], [#text(size: 6.5pt, fill: luma(130))[1]], [#text(size: 6.5pt, fill: luma(130))[2]], [#text(size: 6.5pt, fill: luma(130))[3]], [#text(size: 6.5pt, fill: luma(130))[4]], [#text(size: 6.5pt, fill: luma(130))[5]], [#text(size: 6.5pt, fill: luma(130))[6]], [#text(size: 6.5pt, fill: luma(130))[7]], [#text(size: 6.5pt, fill: luma(130))[8]], [#text(size: 6.5pt, fill: luma(130))[9]], [#text(size: 6.5pt, fill: luma(130))[10]], [#text(size: 6.5pt, fill: luma(130))[11]],
  text(size: 8pt)[syll.], [n#strong[ō]], [bīs], [cum], [s#strong[e]], [mel], [#strong[o]c], [ci], [dit], [br#strong[e]], [vis], [lūx],
  text(size: 8pt)[poids], [–], [–], [–], [∪], [∪], [–], [∪], [–], [∪], [–], [–],
  text(size: 8pt)[ictus], [●], [], [●], [], [], [●], [], [●], [], [●], [],
)
#align(right, text(size: 8pt, fill: luma(100))[accent de mot sur un temps fort : 2 / 4])
#v(4pt)]

#block(breakable: false)[#text(size: 8pt, fill: luma(110))[6] #h(0.4em) #text(size: 12pt)[nox est perp#strong[e]tu#text(fill: luma(140))[(a)]‿#strong[ū]na dormi#strong[e]nda]
#v(-2pt)
#table(columns: (3.2em,) + (1fr,) * 11, stroke: none, align: center, inset: (x: 1pt, y: 2pt),
  [], [#text(size: 6.5pt, fill: luma(130))[1]], [#text(size: 6.5pt, fill: luma(130))[2]], [#text(size: 6.5pt, fill: luma(130))[3]], [#text(size: 6.5pt, fill: luma(130))[4]], [#text(size: 6.5pt, fill: luma(130))[5]], [#text(size: 6.5pt, fill: luma(130))[6]], [#text(size: 6.5pt, fill: luma(130))[7]], [#text(size: 6.5pt, fill: luma(130))[8]], [#text(size: 6.5pt, fill: luma(130))[9]], [#text(size: 6.5pt, fill: luma(130))[10]], [#text(size: 6.5pt, fill: luma(130))[11]],
  text(size: 8pt)[syll.], [nox], [est], [per], [p#strong[e]], [tu], [#strong[ū]], [na], [dor], [mi], [#strong[e]n], [da],
  text(size: 8pt)[poids], [–], [–], [–], [∪], [∪], [–], [∪], [–], [∪], [–], [∪#super[\*]],
  text(size: 8pt)[ictus], [●], [], [●], [], [], [●], [], [●], [], [●], [],
)
#align(right, text(size: 8pt, fill: luma(100))[accent de mot sur un temps fort : 2 / 3])
#v(4pt)]

#block(breakable: false)[#text(size: 8pt, fill: luma(110))[7] #h(0.4em) #text(size: 12pt)[dā mī b#strong[ā]sia m#strong[ī]lle d#strong[ei]nde c#strong[e]ntum]
#v(-2pt)
#table(columns: (3.2em,) + (1fr,) * 11, stroke: none, align: center, inset: (x: 1pt, y: 2pt),
  [], [#text(size: 6.5pt, fill: luma(130))[1]], [#text(size: 6.5pt, fill: luma(130))[2]], [#text(size: 6.5pt, fill: luma(130))[3]], [#text(size: 6.5pt, fill: luma(130))[4]], [#text(size: 6.5pt, fill: luma(130))[5]], [#text(size: 6.5pt, fill: luma(130))[6]], [#text(size: 6.5pt, fill: luma(130))[7]], [#text(size: 6.5pt, fill: luma(130))[8]], [#text(size: 6.5pt, fill: luma(130))[9]], [#text(size: 6.5pt, fill: luma(130))[10]], [#text(size: 6.5pt, fill: luma(130))[11]],
  text(size: 8pt)[syll.], [dā], [mī], [b#strong[ā]], [si], [a], [m#strong[ī]l], [le], [d#strong[ei]n], [de], [c#strong[e]n], [tum],
  text(size: 8pt)[poids], [–], [–], [–], [∪], [∪], [–], [∪], [–], [∪], [–], [–],
  text(size: 8pt)[ictus], [●], [], [●], [], [], [●], [], [●], [], [●], [],
)
#align(right, text(size: 8pt, fill: luma(100))[accent de mot sur un temps fort : 4 / 4])
#v(4pt)]

#block(breakable: false)[#text(size: 8pt, fill: luma(110))[8] #h(0.4em) #text(size: 12pt)[dein m#strong[ī]l#text(fill: luma(140))[(le)]‿#strong[a]ltera dein sec#strong[u]nda c#strong[e]ntum]
#v(-2pt)
#table(columns: (3.2em,) + (1fr,) * 11, stroke: none, align: center, inset: (x: 1pt, y: 2pt),
  [], [#text(size: 6.5pt, fill: luma(130))[1]], [#text(size: 6.5pt, fill: luma(130))[2]], [#text(size: 6.5pt, fill: luma(130))[3]], [#text(size: 6.5pt, fill: luma(130))[4]], [#text(size: 6.5pt, fill: luma(130))[5]], [#text(size: 6.5pt, fill: luma(130))[6]], [#text(size: 6.5pt, fill: luma(130))[7]], [#text(size: 6.5pt, fill: luma(130))[8]], [#text(size: 6.5pt, fill: luma(130))[9]], [#text(size: 6.5pt, fill: luma(130))[10]], [#text(size: 6.5pt, fill: luma(130))[11]],
  text(size: 8pt)[syll.], [dein], [m#strong[ī]l], [#strong[a]l], [te], [ra], [dein], [se], [c#strong[u]n], [da], [c#strong[e]n], [tum],
  text(size: 8pt)[poids], [–], [–], [–], [∪], [∪], [–], [∪], [–], [∪], [–], [–],
  text(size: 8pt)[ictus], [●], [], [●], [], [], [●], [], [●], [], [●], [],
)
#align(right, text(size: 8pt, fill: luma(100))[accent de mot sur un temps fort : 3 / 4])
#v(4pt)]

#block(breakable: false)[#text(size: 8pt, fill: luma(110))[9] #h(0.4em) #text(size: 12pt)[d#strong[ei]n#text(fill: luma(140))[(de)]‿#strong[u]s#text(fill: luma(140))[(que)]‿#strong[a]ltera m#strong[ī]lle d#strong[ei]nde c#strong[e]ntum]
#v(-2pt)
#table(columns: (3.2em,) + (1fr,) * 11, stroke: none, align: center, inset: (x: 1pt, y: 2pt),
  [], [#text(size: 6.5pt, fill: luma(130))[1]], [#text(size: 6.5pt, fill: luma(130))[2]], [#text(size: 6.5pt, fill: luma(130))[3]], [#text(size: 6.5pt, fill: luma(130))[4]], [#text(size: 6.5pt, fill: luma(130))[5]], [#text(size: 6.5pt, fill: luma(130))[6]], [#text(size: 6.5pt, fill: luma(130))[7]], [#text(size: 6.5pt, fill: luma(130))[8]], [#text(size: 6.5pt, fill: luma(130))[9]], [#text(size: 6.5pt, fill: luma(130))[10]], [#text(size: 6.5pt, fill: luma(130))[11]],
  text(size: 8pt)[syll.], [d#strong[ei]n], [#strong[u]s], [#strong[a]l], [te], [ra], [m#strong[ī]l], [le], [d#strong[ei]n], [de], [c#strong[e]n], [tum],
  text(size: 8pt)[poids], [–], [–], [–], [∪], [∪], [–], [∪], [–], [∪], [–], [–],
  text(size: 8pt)[ictus], [●], [], [●], [], [], [●], [], [●], [], [●], [],
)
#align(right, text(size: 8pt, fill: luma(100))[accent de mot sur un temps fort : 5 / 6])
#v(4pt)]

#block(breakable: false)[#text(size: 8pt, fill: luma(110))[10] #h(0.4em) #text(size: 12pt)[dein cum m#strong[ī]lia m#strong[u]lta fēcer#strong[ī]mus]
#v(-2pt)
#table(columns: (3.2em,) + (1fr,) * 11, stroke: none, align: center, inset: (x: 1pt, y: 2pt),
  [], [#text(size: 6.5pt, fill: luma(130))[1]], [#text(size: 6.5pt, fill: luma(130))[2]], [#text(size: 6.5pt, fill: luma(130))[3]], [#text(size: 6.5pt, fill: luma(130))[4]], [#text(size: 6.5pt, fill: luma(130))[5]], [#text(size: 6.5pt, fill: luma(130))[6]], [#text(size: 6.5pt, fill: luma(130))[7]], [#text(size: 6.5pt, fill: luma(130))[8]], [#text(size: 6.5pt, fill: luma(130))[9]], [#text(size: 6.5pt, fill: luma(130))[10]], [#text(size: 6.5pt, fill: luma(130))[11]],
  text(size: 8pt)[syll.], [dein], [cum], [m#strong[ī]], [li], [a], [m#strong[u]l], [ta], [fē], [ce], [r#strong[ī]], [mus],
  text(size: 8pt)[poids], [–], [–], [–], [∪], [∪], [–], [∪], [–], [∪], [–], [–],
  text(size: 8pt)[ictus], [●], [], [●], [], [], [●], [], [●], [], [●], [],
)
#align(right, text(size: 8pt, fill: luma(100))[accent de mot sur un temps fort : 3 / 3])
#v(4pt)]

#block(breakable: false)[#text(size: 8pt, fill: luma(110))[11] #h(0.4em) #text(size: 12pt)[conturb#strong[ā]bimus #strong[i]lla nē sci#strong[ā]mus]
#v(-2pt)
#table(columns: (3.2em,) + (1fr,) * 11, stroke: none, align: center, inset: (x: 1pt, y: 2pt),
  [], [#text(size: 6.5pt, fill: luma(130))[1]], [#text(size: 6.5pt, fill: luma(130))[2]], [#text(size: 6.5pt, fill: luma(130))[3]], [#text(size: 6.5pt, fill: luma(130))[4]], [#text(size: 6.5pt, fill: luma(130))[5]], [#text(size: 6.5pt, fill: luma(130))[6]], [#text(size: 6.5pt, fill: luma(130))[7]], [#text(size: 6.5pt, fill: luma(130))[8]], [#text(size: 6.5pt, fill: luma(130))[9]], [#text(size: 6.5pt, fill: luma(130))[10]], [#text(size: 6.5pt, fill: luma(130))[11]],
  text(size: 8pt)[syll.], [con], [tur], [b#strong[ā]], [bi], [mus], [#strong[i]l], [la], [nē], [sci], [#strong[ā]], [mus],
  text(size: 8pt)[poids], [–], [–], [–], [∪], [∪], [–], [∪], [–], [∪], [–], [–],
  text(size: 8pt)[ictus], [●], [], [●], [], [], [●], [], [●], [], [●], [],
)
#align(right, text(size: 8pt, fill: luma(100))[accent de mot sur un temps fort : 3 / 3])
#v(4pt)]

#block(breakable: false)[#text(size: 8pt, fill: luma(110))[12] #h(0.4em) #text(size: 12pt)[aut nē quis m#strong[a]lus invid#strong[ē]re p#strong[o]ssit]
#v(-2pt)
#table(columns: (3.2em,) + (1fr,) * 11, stroke: none, align: center, inset: (x: 1pt, y: 2pt),
  [], [#text(size: 6.5pt, fill: luma(130))[1]], [#text(size: 6.5pt, fill: luma(130))[2]], [#text(size: 6.5pt, fill: luma(130))[3]], [#text(size: 6.5pt, fill: luma(130))[4]], [#text(size: 6.5pt, fill: luma(130))[5]], [#text(size: 6.5pt, fill: luma(130))[6]], [#text(size: 6.5pt, fill: luma(130))[7]], [#text(size: 6.5pt, fill: luma(130))[8]], [#text(size: 6.5pt, fill: luma(130))[9]], [#text(size: 6.5pt, fill: luma(130))[10]], [#text(size: 6.5pt, fill: luma(130))[11]],
  text(size: 8pt)[syll.], [aut], [nē], [quis], [m#strong[a]], [lus], [in], [vi], [d#strong[ē]], [re], [p#strong[o]s], [sit],
  text(size: 8pt)[poids], [–], [–], [–], [∪], [∪], [–], [∪], [–], [∪], [–], [–],
  text(size: 8pt)[ictus], [●], [], [●], [], [], [●], [], [●], [], [●], [],
)
#align(right, text(size: 8pt, fill: luma(100))[accent de mot sur un temps fort : 2 / 3])
#v(4pt)]

#block(breakable: false)[#text(size: 8pt, fill: luma(110))[13] #h(0.4em) #text(size: 12pt)[cum t#strong[a]ntum sc#strong[i]at #strong[e]sse bāsi#strong[ō]rum]
#v(-2pt)
#table(columns: (3.2em,) + (1fr,) * 11, stroke: none, align: center, inset: (x: 1pt, y: 2pt),
  [], [#text(size: 6.5pt, fill: luma(130))[1]], [#text(size: 6.5pt, fill: luma(130))[2]], [#text(size: 6.5pt, fill: luma(130))[3]], [#text(size: 6.5pt, fill: luma(130))[4]], [#text(size: 6.5pt, fill: luma(130))[5]], [#text(size: 6.5pt, fill: luma(130))[6]], [#text(size: 6.5pt, fill: luma(130))[7]], [#text(size: 6.5pt, fill: luma(130))[8]], [#text(size: 6.5pt, fill: luma(130))[9]], [#text(size: 6.5pt, fill: luma(130))[10]], [#text(size: 6.5pt, fill: luma(130))[11]],
  text(size: 8pt)[syll.], [cum], [t#strong[a]n], [tum], [sc#strong[i]], [at], [#strong[e]s], [se], [bā], [si], [#strong[ō]], [rum],
  text(size: 8pt)[poids], [–], [–], [–], [∪], [∪], [–], [∪], [–], [∪], [–], [–],
  text(size: 8pt)[ictus], [●], [], [●], [], [], [●], [], [●], [], [●], [],
)
#align(right, text(size: 8pt, fill: luma(100))[accent de mot sur un temps fort : 2 / 4])
#v(4pt)]

#text(size: 9pt)[\* _dormienda_ : la dernière syllabe _-da_ est légère, mais la dernière position du vers est indifférente (_anceps_, « brevis in longo ») ; hypotactic.com note la position comme longue.]

== 4. Note de lecture

=== Le mètre : l'hendécasyllabe phalécien
Onze positions : #box[$times$ $times$ | – ∪ ∪ – | ∪ – | ∪ – $times$]. Les deux premières (la « base éolienne ») sont libres en principe ; Catulle préfère – –, et dans ce poème les 13 vers commencent tous par deux syllabes lourdes. Vient ensuite un choriambe (– ∪ ∪ –), puis une fin alternée (∪ – ∪ –) et une dernière position indifférente (_anceps_). Il n'y a ni résolution (une lourde remplacée par deux légères) ni substitution : le vers compte toujours 11 syllabes prononcées.

=== Syllabe lourde/légère ≠ voyelle longue/brève
- La *quantité* concerne la *voyelle* : _ā_ est longue, _a_ brève. C'est ce que notent les macrons.
- Le *poids* concerne la *syllabe* : elle est *lourde* si sa voyelle est longue ou diphtongue, *ou* si elle est fermée par une consonne ; sinon elle est *légère*.
- La métrique ne compte que le poids. Une voyelle brève peut donc occuper une position lourde : _#underline[us]que_ (v. 9) a un _u_ bref, mais la syllabe _us-_ est fermée, donc lourde. On ne dit pas que le _u_ « devient long » : il reste bref, c'est la syllabe qui est lourde.
- Le schéma – ∪ ci-dessus note des *syllabes*, pas des voyelles.

=== Rencontres de mots : élision, prodélision, ecthlipse, hiatus
- *Élision* : une voyelle finale (ou diphtongue) disparaît devant un mot qui commence par une voyelle ou par _h_. Ici : _Lesbi(a) atqu(e) amēmus_ (v. 1), _occider(e) et_ (v. 4), _perpetu(a) ūna_ (v. 6), _mīll(e) altera_ (v. 8), _dein(de) usqu(e) altera_ (v. 9). À lire liées : _Lesbiatquamēmus_.
- *Ecthlipse* : même chose pour une finale en _-m_ (_-am, -em, -um_…) devant voyelle : _multum ille_ → _mult(um) ille_. Aucun cas dans ce poème.
- *Prodélision* (aphérèse) : c'est le _e-_ de _es_ / _est_ qui tombe après une voyelle ou _-m_ : _bona est_ → _bona'st_. Aucun cas ici (_nox est_, v. 6, suit une consonne).
- *Hiatus* : deux voyelles qui se suivent sans élision. C'est rare et toujours signalé ; aucun dans ce poème.
- *Synizèse* : deux voyelles contiguës d'un même mot se prononcent en une syllabe. Ici _dein_ compte *une* syllabe et _deinde_ *deux* (_dein-de_) ; le mètre l'impose (v. 7–10).

=== Resyllabation entre les mots : le poids change, pas l'accent
Dans le vers, la chaîne parlée est continue. Une consonne finale suivie d'une voyelle passe dans la syllabe suivante, et une consonne finale suivie d'une consonne ferme la syllabe :
- _seme#underline[l o]ccidit_ (v. 5) se dit _se-me-loc-ci-dit_. La syllabe _-mel_, fermée si le mot est isolé, devient _-me_, ouverte, donc *légère*.
- _ūniu#underline[s ae]stimēmus_ (v. 3) : _-us_ devient _-u-_ (légère) et _s_ passe sur _aes-_.
- _malu#underline[s i]nvidēre_ (v. 12), _conturbābimu#underline[s i]lla_ (v. 11) : même phénomène.
- À l'inverse, _senu#underline[m s]evēriōrum_ (v. 2), _quis malus_ (v. 12), _cu#underline[m t]antum_ (v. 13) : consonne + consonne, la syllabe finale est fermée, donc *lourde*.
L'*accent de mot*, lui, ne change pas : il se calcule sur le mot isolé. Seul le poids, qui compte pour le mètre, est modifié. Un mot élidé garde son accent sur la syllabe qui reste (_L#strong[e]sbi(a)_, _#strong[a]tqu(e)_). Les enclitiques, comme _-que_, attirent l'accent sur la syllabe qui les précède (_rūmōr#strong[ē]sque_).

=== Accent de mot et ictus : coïncidence ou conflit
- L'*ictus* est le temps fort du schéma métrique ; l'*accent* est celui du mot. Quand ils tombent sur la même syllabe, on parle de coïncidence (ou d'homodynie) ; sinon, de conflit (hétérodynie).
- Dans ce poème, avec la convention des positions 1, 3, 6, 8, 10, l'accent tombe sur un temps fort 38 fois sur 50 mots accentués. La coïncidence est régulière en fin de vers (positions 8 et 10 : _sevēri#strong[ō]rum_, _bāsi#strong[ō]rum_, _sci#strong[ā]mus_). Le conflit est fréquent dans la base et le choriambe : _m#strong[e]a_ (v. 1) porte son accent en position 4, sans ictus.
- *Le débat savant*, présenté honnêtement :
  - La métrique latine est *quantitative* : le vers est fait de syllabes lourdes et légères, pas d'accents.
  - Que l'ictus ait été *prononcé* d'une manière ou d'une autre (renforcement, battement) n'est pas prouvé. W. S. Allen (_Vox Latina_, 2#super[e] éd. 1978 ; _Accent and Rhythm_, 1973) doute d'un ictus accentuel et recommande de laisser l'accent de mot normal et de faire sentir le rythme par les durées.
  - D'autres, dans une tradition ancienne (par ex. W. F. Jackson Knight, _Accentual Symmetry in Vergil_, 1939 ; L. P. Wilkinson, _Golden Latin Artistry_, 1963), pensent que les poètes jouaient consciemment avec la coïncidence et le conflit, au moins dans l'hexamètre.
  - Pour l'hendécasyllabe, la question est encore plus ouverte.
  - La place même de l'ictus dans ce mètre est une *convention moderne* : celle d'Allen & Greenough est utilisée ici, d'autres analyses (par ex. « base + choriambe ») le placent autrement. Il ne faut donc pas prendre ● pour une prononciation attestée.

=== Conseils pratiques pour lire à voix haute (prononciation restituée)
+ Respecte d'abord les *durées* : une voyelle longue dure environ deux fois une brève ; une consonne double se prononce double (_mīl-le_, _as-sis_, _pos-sunt_, _il-la_, _es-se_).
+ Garde l'*accent de mot* normal (une légère montée de voix sur la syllabe en gras). Ne martèle pas l'ictus : c'est le rythme lourd/léger qui doit s'entendre.
+ Fais les *élisions* sans pause : _Lesbiatquamēmus_, _perpetūna_, _deinusqualtera_. Que la voyelle disparaisse entièrement ou qu'elle glisse rapidement sur la suivante reste discuté ; la disparition complète est l'usage le plus courant.
+ _dein_ en une syllabe (diphtongue _ei_), _deinde_ en deux (_dein-de_).
+ Consonnes : _c_ toujours [k] (_centum_ = [kentum]), _v_ = [w] (_vīvāmus_ = [wiːwaːmus]), _s_ toujours sourd, _ae_ = [ai] (_aestimēmus_).
+ Lis d'abord la version « prose » pour l'accent, puis la version poétique pour le rythme ; enfin, superpose les deux.

=== Points remarquables du poème
- *Vocabulaire comptable* : _ūnius … assis_ (« à un as », le sou romain), _aestimēmus_ (« évaluons »), _mīlia … fēcerīmus_ (« totaliser »), _conturbābimus_ (« brouiller les comptes », terme de banqueroute), _sciat … tantum_ (le jaloux qui connaîtrait le total).
- *Lūx / nox* : le v. 5 finit sur le monosyllabe _lūx_, une fin rare et appuyée ; le v. 6 commence par _nox_. La brève lumière et la nuit éternelle se touchent par-dessus la fin de vers.
- *Sōlēs … possunt* (v. 4) : les soleils, eux, peuvent se coucher et revenir ; _occidere_ revient au v. 5 (_occidit_) pour nous, mais sans retour.
- *Litanie des baisers* (v. 7–10) : l'anaphore _deinde / dein_ et l'alternance _mīlle / centum_ font entendre le compte lui-même.
- *Superstition* : _invidēre_ (v. 12), c'est aussi « jeter le mauvais œil ». Celui qui connaît le nombre exact pourrait ensorceler.
- _bāsium_ (« baiser ») est un mot familier ; les commentaires le donnent comme attesté pour la première fois en littérature chez Catulle.

== 5. Traduction (la mienne)
#text(size: 9pt, fill: luma(90))[Traduction personnelle, assez littérale, faite pour ce document.]
#v(4pt)
#poeme((
  [Vivons, ma Lesbie, et aimons-nous,],
  [et les rumeurs des vieillards trop sévères,],
  [estimons-les toutes à un sou !],
  [Les soleils peuvent se coucher et revenir :],
  [nous, une fois qu'est couchée la brève lumière,],
  [il nous faut dormir une seule nuit, sans fin.],
  [Donne-moi mille baisers, puis cent,],
  [puis mille autres, puis une deuxième centaine,],
  [puis encore mille autres, puis cent.],
  [Puis, quand nous en aurons fait des milliers,],
  [nous brouillerons les comptes, pour ne pas savoir,],
  [et pour qu'aucun méchant ne puisse nous jeter le mauvais œil],
  [en sachant qu'il y a tant de baisers.],
), taille: 11pt)

#v(10pt)
#text(size: 8.5pt, fill: luma(90))[*Sources.* Texte et macrons : Dickinson College Commentaries, _Catullus_ 5. Scansion : hypotactic.com, _Catullus, Poem 5_ (vérifiée à la main). Ictus : Allen & Greenough, _New Latin Grammar_ § 625.11. Quantités des mots : Lewis & Short, _A Latin Dictionary_ (Perseus). Accent : même règle et mêmes scripts que la liste des 2000 mots de ce dépôt.]
