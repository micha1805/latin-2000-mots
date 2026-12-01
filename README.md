# Les 2000 mots latins les plus fréquents, avec macrons et accent tonique

Liste des **2000 lemmes latins les plus fréquents**. Pour chacun : macrons, formes principales, nature et sens en français.
La **voyelle tonique est en gras**.

- [`liste.md`](liste.md) : la liste en Markdown, en sections de 250 mots, suivie de la section « Accent non vérifié ».
- [`liste.pdf`](liste.pdf) : la même liste mise en page avec Typst (source : [`liste.typ`](liste.typ)).
- [`data/liste2000.tsv`](data/liste2000.tsv) : les données brutes, avec le statut de l'accent et la raison du doute.

| | nombre |
|---|---:|
| mots | 2000 |
| accent marqué en gras (vérifié) | 1849 |
| monosyllabes (pas de gras) | 122 |
| **accent non vérifié** (pas de gras, ⚠️) | **29** |

## Sources

1. **Rangs 1 à 997** : *Latin Core Vocabulary* des Dickinson College Commentaries (DCC),
   <https://dcc.dickinson.edu/latin-core-list1>, licence CC BY-SA 3.0.
   La liste annoncée « 1000 mots » compte en fait 997 entrées : le rang 12 manque, et *quisquam* et *vērō* partagent le rang 280.
   L'ordre DCC est conservé tel quel.
   Les sens ont été traduits de l'anglais en français à la main (`data/dcc_fr.txt`).
2. **Rangs 998 à 2000** : L. Delatte, É. Evrard, S. Govaerts, J. Denooz,
   *Dictionnaire fréquentiel et index inverse de la langue latine*, LASLA, Liège, 1981
   (PDF publié par le LASLA : <https://www.lasla.uliege.be/upload/docs/application/pdf/2022-05/dictionnairefrequentiel.pdf>).
   C'est la liste de fréquence sur laquelle la DCC s'appuie elle-même.
   - Le PDF a été ré-OCRisé (tesseract, 400 dpi, colonne par colonne) à partir de la page 126 : `scripts/parse_lasla.py` → `sources/lasla_ocr.tsv`.
   - Chaque lemme a ensuite été rapproché d'une entrée du Wiktionnaire (`scripts/match_lasla.py` → `sources/lasla_matched.tsv`).
   - Les lignes douteuses ont été relues sur l'image du PDF (`scripts/crop_lines.py`).
   - Les choix finaux, ligne par ligne, sont dans `data/decisions.txt` : K = gardé, S = écarté, avec la raison. Le sens français y est rédigé à la main.
   - La colonne « source » de la liste donne le rang d'origine (`DCC n` ou `LASLA n`). Le n° de la liste est séquentiel de 1 à 2000.
3. **Macrons, formes principales, nature** : Wiktionnaire anglais (dump JSON de <https://kaikki.org>), licence CC BY-SA.
4. **Deuxième source pour la quantité des voyelles** : Lewis & Short, *A Latin Dictionary* (1879),
   version XML du Perseus Project (<https://github.com/PerseusDL/lexica>), licence CC BY-SA.

Aucun rang n'a été inventé. Les ex aequo LASLA (même fréquence) sont dans l'ordre alphabétique du dictionnaire.

### Règles de sélection pour la partie LASLA

On parcourt la liste LASLA dans l'ordre de fréquence et on **saute** :

- les mots déjà dans la DCC, sous forme de lemme ou de forme : *rēs pūblica*, adjectif substantivé, adverbe ou participe déjà couvert (*līberī*, *multō*, *parātus*…) ;
- les mots cités dans une glose DCC comme sens d'un autre mot (11 cas) ;
- les noms propres ;
- les doublons et les variantes orthographiques.

L'orthographe est normalisée sur la forme assimilée du Wiktionnaire (LASLA *inpotens* → *impotēns*).
Au total 95 lignes LASLA ont été écartées, chacune avec sa raison dans `data/decisions.txt`. La liste s'arrête au rang LASLA 2112.

## Comment l'accent est marqué

- Seule la **voyelle** tonique est en gras, jamais la consonne. Pour une diphtongue, les deux lettres : *c**ae**lum*, *g**au**deō*.
- Les **monosyllabes** ne portent pas de gras.
- Seul le **lemme** est accentué, pas les formes principales.
- Un mot dont l'accent n'a pas pu être vérifié est laissé **sans gras** et suivi de ⚠️.
  La section « Accent non vérifié » à la fin de `liste.md` et de `liste.pdf` donne la raison et l'accent probable, à titre indicatif seulement.

## La règle de l'accent (latin classique restitué)

Attention : **poids de la syllabe** et **quantité de la voyelle** sont deux choses différentes.

- La **quantité** est une propriété de la **voyelle** : elle est **longue** (ā) ou **brève** (a).
- Le **poids** est une propriété de la **syllabe** : elle est **lourde** ou **légère**.
- Une syllabe est **lourde** si sa voyelle est longue ou diphtongue, **ou** si elle est **fermée** (terminée par une consonne), même avec une voyelle brève.
  - *ex**e**rcitus* : la syllabe *ser* est lourde parce qu'elle est fermée, alors que son *e* est bref.
- Une syllabe est **légère** si elle est ouverte **et** si sa voyelle est brève.

La règle :

1. Un mot de deux syllabes est accentué sur la première : *r**o**sa*, *m**ā**ter*.
2. Un mot de trois syllabes ou plus est accentué sur la **pénultième** si elle est **lourde**, sinon sur l'**antépénultième** :
   - *am**ī**cus* : *mī* est lourde, car sa voyelle est longue ;
   - *mag**i**ster* : *gis* est lourde, car elle est fermée ;
   - *f**ē**mina* : *mi* est légère, l'accent recule.

Découpage syllabique utilisé par le script (`scripts/accent.py`) :

- une consonne seule entre deux voyelles va avec la syllabe suivante ; deux consonnes se partagent ;
- **muta cum liquida** (p b t d c g f + l r, sauf *dl*, *tl*) reste groupée avec la syllabe suivante ;
- **x** et **z** comptent pour deux consonnes ; **qu** (et *gu* après *n* devant voyelle) compte pour une seule ; **h** ne compte pas ;
- **i** entre deux voyelles est consonne et se prononce double (*māiōrēs* = *māi·iō·rēs*) ;
- **i** à l'initiale devant voyelle est consonne (*iuvenis*), de même après préfixe (*ad·iuvō*, *con·iungō*) ;
- **u** est consonne dans *su-* devant *ā/ē* (*suādeō*, *cōnsuētūdō*) ;
- **ae**, **au**, **oe** sont diphtongues ; **eu** seulement dans quelques mots (*neu*, *seu*, *heu*…) ; **ui** seulement dans *cui*, *huic* ;
- le tréma bloque la diphtongue (*coërceō*).

Le seul cas où la quantité décide est celui d'une **pénultième ouverte**, c'est-à-dire non fermée par une consonne.
Pour ces mots, la quantité de la voyelle de la pénultième a été **vérifiée explicitement** :

- pour les mots DCC : accord du Wiktionnaire et/ou de Lewis & Short (qui marque aussi les brèves) ;
- pour les mots LASLA : Lewis & Short.
- Bilan de la vérification :
  - 309 mots ont été confirmés par les deux sources, 502 par Lewis & Short seul et 4 par le Wiktionnaire seul.
  - 6 mots sont confirmés par la règle *vocalis ante vocalem corripitur* : une voyelle devant une autre voyelle est brève, et aucune source ne dit le contraire (*urgeō*, *arduus*…).
  - 1 mot a été confirmé à la main dans Lewis & Short (*māiōrēs*).
- Le détail est dans `data/build_log.txt`.

## Politique pour les mots incertains

**Dans le doute, pas de gras.** Un mot est mis dans « Accent non vérifié » si :

- **muta cum liquida après une pénultième brève**, comme *tenebrae* ou *arbitror* : la syllabe peut compter légère (prose) ou lourde (poésie). Dans ces mots, Lewis & Short note d'ailleurs souvent la voyelle comme « commune ». C'est en réalité le **poids de la syllabe** qui varie, pas la quantité de la voyelle.
- **mot d'origine grecque** dont la pénultième est décisive (*philosophia*, *poēta*, *ōceanus*…) : la quantité latine peut différer du grec et les sources divergent.
- **enclitique -que** lexicalisé (*itaque*, *dēnique*, *undique*, *utique*) : l'accent diffère selon qu'on applique la règle normale ou la règle de l'enclitique.
- **ei / oi diphtongue ou hiatus** (*deinde*, *proinde*).
- **sources en désaccord**, ou quantité de la pénultième **confirmée par aucune** des deux sources.

## Vérification manuelle

En plus du calcul automatique, plus de 170 mots pièges ont été contrôlés à la main : x, qu, h, i consonne, muta cum liquida, préfixes, diphtongues.
Aucune erreur n'a été trouvée. Un échantillon de 70 cas avec leur découpage est dans [`data/verification_manuelle.md`](data/verification_manuelle.md).

## Limites connues

- L'OCR du PDF LASLA a perdu quelques lignes, autour des rangs 456 à 519 (page 129) et sur la page 147. Ces zones sont couvertes par la DCC ou se trouvent hors de la plage utilisée.
- Les sens français sont des gloses courtes, pas des articles de dictionnaire.
- Les formes principales viennent du Wiktionnaire. Quand il donne deux formes, elles sont séparées par « / » (*disposuī / disposīvī*).
- Accent restitué de la prose classique (époque de Cicéron). Ce n'est ni la prononciation ecclésiastique ni la scansion poétique.

## Reconstruire

```sh
python3 scripts/build.py    # → data/liste2000.tsv (+ data/build_log.txt)
python3 scripts/render.py   # → liste.md, liste.typ
typst compile liste.typ liste.pdf
```

`build.py` a besoin de deux extraits qui ne sont **pas versionnés** parce qu'ils sont trop gros :

- `sources/kaikki-slim.jsonl` : entrées latines du dump kaikki.org, avec les champs word, pos, head, forms, glosses, ety ;
- `sources/ls-orth.json` : clés et vedettes `orth` de Lewis & Short, tirées du XML Perseus.

Polices : Libertinus Serif.

## Autres textes

- **Catulle, poème 5** (_Vīvāmus, mea Lesbia_) : [`textes/catulle-5/catulle5.pdf`](textes/catulle-5/catulle5.pdf), source [`catulle5.typ`](textes/catulle-5/catulle5.typ).
  Le PDF contient le texte avec macrons, une version « prose » où l'accent de mot est en gras, et une version poétique en hendécasyllabes phaléciens (élisions, scansion lourde/légère, ictus).
  Il comprend aussi une note de lecture et une traduction personnelle.
  - Texte : Dickinson College Commentaries.
  - Scansion : hypotactic.com, vérifiée à la main.
  - Régénération : `cd textes/catulle-5 && python3 gen.py && typst compile catulle5.typ`. La compilation du PDF est faite par l'Action `.github/workflows/catulle5.yml`.
