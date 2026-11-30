# Vérification manuelle de l'accent (contre-contrôle du script)

Le script `scripts/accent.py` calcule l'accent. Après chaque build, j'ai relu à la main plus de 170 mots,
choisis parmi les cas pièges : x, qu, gu, h, i consonne, muta cum liquida, diphtongues, préfixes, su + voyelle.
Je n'ai trouvé **aucune erreur**. Voici 70 cas représentatifs avec leur découpage :
syllabes séparées par « · », pénultième en dernier avant la finale, L = lourde, l = légère.

Rappel : le poids de la syllabe (lourde/légère) n'est pas la quantité de la voyelle (longue/brève).
Une syllabe est lourde si sa voyelle est longue ou diphtongue, **ou** si elle est fermée par une consonne.

| mot | découpage | pénultième | résultat |
|---|---|---|---|
| exercitus | ec·ser·ci·tus (x = cs) | ci : voyelle brève, ouverte → l | ex**e**rcitus |
| exīstimō | ec·sīs·ti·mō | ti → l | ex**ī**stimō |
| auxilium | auc·si·li·um | li (i devant voyelle) → l | aux**i**lium |
| exiguus | ec·si·gu·us | gu → l | ex**i**guus |
| exaudiō | ec·sau·di·ō | di → l | ex**au**diō |
| exemplum | ec·sem·plum | sem fermée → L | ex**e**mplum |
| aliquis | a·li·quis (qu = 1 consonne) | li → l | **a**liquis |
| reliquus | re·li·quus | li → l | r**e**liquus |
| obsequium | ob·se·qui·um | qui → l | obs**e**quium |
| nēquitia | nē·qui·ti·a | ti → l | nēqu**i**tia |
| aliōquī | a·li·ō·quī | ō longue → L | ali**ō**quī |
| ubīque | u·bī·que | bī longue → L | ub**ī**que |
| utrimque | u·trim·que | trim fermée → L | utr**i**mque |
| ēloquentia | ē·lo·quen·ti·a | ti → l | ēloqu**e**ntia |
| frequēns | fre·quēns | 2 syllabes | fr**e**quēns |
| sanguis | san·guis (ngu + voyelle) | 2 syllabes | s**a**nguis |
| exstinguō | ex·stin·guō | stin fermée → L | exst**i**nguō |
| nihil | ni·hil (h ne compte pas) | 2 syllabes | n**i**hil |
| prohibeō | pro·hi·be·ō | be → l | proh**i**beō |
| vehemēns | ve·he·mēns | he → l | v**e**hemēns |
| nihilōminus | ni·hi·lō·mi·nus | mi → l | nihil**ō**minus |
| dēprehendō | dē·pre·hen·dō | hen fermée → L | dēpreh**e**ndō |
| māiōrēs | māi·iō·rēs (i intervocalique double) | iō : ō longue → L | māi**ō**rēs |
| maiestās | mai·ies·tās | ies fermée → L | mai**e**stās |
| aiō | ai·iō | 2 syllabes | **a**iō |
| quiēs | qui·ēs | 2 syllabes | qu**i**ēs |
| quiēscō | qui·ēs·cō | ēs : ē longue → L | qui**ē**scō |
| trāiciō | trā·i·ci·ō | ci → l | trā**i**ciō |
| coniciō | co·ni·ci·ō | ci → l | con**i**ciō |
| adiuvō | ad·iu·vō (i consonne après préfixe) | iu : u brève, ouverte → l | **a**diuvō |
| iuvenis | iu·ve·nis | ve → l | i**u**venis |
| iuventūs | iu·ven·tūs | ven fermée → L | iuv**e**ntūs |
| suādeō | suā·de·ō (su consonne + ā) | de → l | su**ā**deō |
| persuādeō | per·suā·de·ō | de → l | persu**ā**deō |
| cōnsuētūdō | cōn·suē·tū·dō | tū longue → L | cōnsuēt**ū**dō |
| coërceō | co·ër·ce·ō (tréma : pas de diphtongue) | ce → l | co**ë**rceō |
| praesidium | prae·si·di·um | di → l | praes**i**dium |
| praetereā | prae·te·re·ā | re → l | praet**e**reā |
| praeferō | prae·fe·rō | fe → l | pr**ae**ferō |
| saevitia | sae·vi·ti·a | ti → l | saev**i**tia |
| patria | pa·tri·a | tri → l | p**a**tria |
| arbitrium | ar·bi·tri·um | tri → l | arb**i**trium |
| neglegō | ne·gle·gō | gle : brève, ouverte → l | n**e**glegō |
| simulācrum | si·mu·lā·crum | lā longue → L | simul**ā**crum |
| disciplīna | dis·ci·plī·na | plī longue → L | discipl**ī**na |
| ēgregius | ē·gre·gi·us | gi → l | ēgr**e**gius |
| ēgredior | ē·gre·di·or | di → l | ēgr**e**dior |
| dētrahō | dē·tra·hō | tra → l | d**ē**trahō |
| ācriter | ā·cri·ter | cri → l | **ā**criter |
| sēcrētus | sē·crē·tus | crē longue → L | sēcr**ē**tus |
| oblīvīscor | ob·lī·vīs·cor | vīs → L | oblīv**ī**scor |
| integer | in·te·ger | te → l | **i**nteger |
| fēmina | fē·mi·na | mi → l | f**ē**mina |
| amīcus | a·mī·cus | mī longue → L | am**ī**cus |
| capere | ca·pe·re | pe → l | c**a**pere |
| habēre (pour contrôle) | ha·bē·re | bē longue → L | hab**ē**re |
| incipiō | in·ci·pi·ō | pi → l | inc**i**piō |
| possideō | pos·si·de·ō | de → l | poss**i**deō |
| efferō | ef·fe·rō | fe → l | **e**fferō |
| īnstruō | īn·stru·ō | stru → l | **ī**nstruō |
| prōpōnō | prō·pō·nō | pō longue → L | prōp**ō**nō |
| ēdīcō | ē·dī·cō | dī longue → L | ēd**ī**cō |
| indicō (1re conj.) | in·di·cō | di → l | **i**ndicō |
| expedītus | ex·pe·dī·tus | dī longue → L | exped**ī**tus |
| cotīdiē | co·tī·di·ē | di → l | cot**ī**diē |
| vigilia | vi·gi·li·a | li → l | vig**i**lia |
| quoniam | quo·ni·am | ni → l | qu**o**niam |
| mulier | mu·li·er | li (i devant voyelle) → l | m**u**lier |
| trīgintā | trī·gin·tā | gin fermée → L | trīg**i**ntā |
| anteā | an·te·ā | te → l | **a**nteā |

Mots **retirés du gras** après contrôle (muta cum liquida après une pénultième brève, source qui donne
la voyelle « commune », mot grec, enclitique -que, ei/oi diphtongue ou hiatus) : voir la section
« Accent non vérifié » de `liste.md`.
