"""Calcul de l'accent tonique latin (prononciation restituée) à partir d'un lemme macronisé.

Principes (voir README) :
- poids de la syllabe ≠ quantité de la voyelle. Une syllabe est LOURDE si sa voyelle est longue
  (macron) ou diphtongue, OU si elle est fermée (se termine par une consonne).
- 2 syllabes : accent sur la 1re. 3 syllabes ou plus : pénultième si lourde, sinon antépénultième.
- La fonction renvoie aussi les « points de doute » (muta cum liquida, enclitique -que, etc.).
"""
import unicodedata, re

MACRON = '\u0304'; BREVE = '\u0306'; DIAER = '\u0308'
VOWELS = set('aeiouy')
STOPS = set('bcdgptf')  # f traité comme muette devant l/r
DIPH = {'ae', 'au', 'oe'}
EU_DIPH_WORDS = {'neu', 'seu', 'ceu', 'heu', 'eheu', 'neuter', 'neutiquam', 'euge', 'euhoe', 'neutro'}
EI_AMBIG_WORDS = {'deinde', 'dein', 'proinde', 'deinceps', 'proin'}
UI_DIPH_WORDS = {'cui', 'huic', 'cuicuimodi'}
SU_CONS = ('suad', 'suas', 'suav', 'suesc', 'suet', 'suev')
PREFIXES = ('circum', 'trans', 'super', 'inter', 'ad', 'con', 'com', 'in', 'sub', 'ob', 'dis', 'ab', 'per', 'se', 'de', 'pro', 're', 'tra', 'e', 'ex')
I_CONS_ROOTS = ('iu', 'iū', 'iac', 'iec', 'iēc', 'iect', 'iug')

def decompose(word):
    """-> liste de (base, long, breve, diaer, idx_debut, idx_fin) par lettre, en NFC d'origine."""
    w = unicodedata.normalize('NFC', word)
    out = []
    for i, ch in enumerate(w):
        d = unicodedata.normalize('NFD', ch)
        base = d[0]
        marks = d[1:]
        if out and unicodedata.combining(ch):  # marque combinante isolée -> s'applique à la lettre précédente
            b, l, br, di, s, e = out[-1]
            out[-1] = (b, l or MACRON in d, br or BREVE in d, di or DIAER in d, s, i + 1)
            continue
        out.append((base.lower(), MACRON in marks, BREVE in marks, DIAER in marks, i, i + 1))
    return w, out

def units(word):
    """Découpe en unités phonologiques : ('V', idxs, long, diph, anceps) / ('C', idxs, n) (n = nb de consonnes)."""
    w, L = decompose(word)
    plain = ''.join(x[0] for x in L)
    key = re.sub(r'[^a-z]', '', plain)
    U = []
    i = 0
    n = len(L)
    def isv(j):
        return 0 <= j < n and L[j][0] in VOWELS
    while i < n:
        b, lg, br, di, s, e = L[i]
        nxt = L[i + 1][0] if i + 1 < n else ''
        if not b.isalpha():
            i += 1; continue
        if b == 'h':
            i += 1; continue  # h ne compte pas
        if b in 'cpt' and nxt == 'h':
            U.append(['C', [i, i + 1], 1, b + 'h']); i += 2; continue
        if b == 'r' and nxt == 'h':
            U.append(['C', [i, i + 1], 1, 'r']); i += 2; continue
        if b == 'q' and nxt == 'u':
            U.append(['C', [i, i + 1], 1, 'qu']); i += 2; continue
        if b == 'g' and nxt == 'u' and i > 0 and L[i - 1][0] == 'n' and isv(i + 2) and not L[i + 1][1]:
            U.append(['C', [i, i + 1], 1, 'gu']); i += 2; continue
        if b == 's' and nxt == 'u' and any(plain[i:].startswith(x) or strip(plain[i:]).startswith(x) for x in SU_CONS):
            U.append(['C', [i, i + 1], 1, 'sv']); i += 2; continue
        if b in 'xz':
            U.append(['C', [i], 2, b]); i += 1; continue
        if b in VOWELS:
            # i consonne ?
            if b == 'i' and not lg and isv(i + 1):
                if i == 0 or (isv(i - 1) and not (L[i - 1][0] == 'u' and i >= 2 and L[i - 2][0] == 'q')):
                    # initiale devant voyelle, ou intervocalique (= [jj])
                    U.append(['C', [i], 1 if i == 0 else 2, 'j']); i += 1; continue
                pre = strip(plain[:i])
                rest = plain[i:]
                if pre in PREFIXES and any(strip(rest).startswith(strip(r)) for r in I_CONS_ROOTS):
                    U.append(['C', [i], 1, 'j']); i += 1; continue
            # diphtongues
            if i + 1 < n and not lg and not L[i + 1][1] and not L[i + 1][3] and not br:
                pair = b + L[i + 1][0]
                if pair in DIPH or (pair == 'eu' and key in EU_DIPH_WORDS) or (pair == 'ui' and key in UI_DIPH_WORDS):
                    U.append(['V', [i, i + 1], True, True, False]); i += 2; continue
            U.append(['V', [i], lg, False, (lg and br)])
            i += 1; continue
        U.append(['C', [i], 1, b]); i += 1
    return w, L, U, key

def strip(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))

def syllables(word):
    """-> (w, syls) ; syl = dict(v=unit voyelle, closed=bool, mcl=bool (pénultième ouverte par muta cum liquida))"""
    w, L, U, key = units(word)
    vidx = [k for k, u in enumerate(U) if u[0] == 'V']
    syls = []
    for a, k in enumerate(vidx):
        nxtk = vidx[a + 1] if a + 1 < len(vidx) else None
        cons = U[k + 1:nxtk] if nxtk is not None else U[k + 1:]
        ncons = sum(c[2] for c in cons)
        closed = False; mcl = False
        if nxtk is None:
            closed = ncons > 0
        else:
            if ncons >= 2:
                if len(cons) == 2 and cons[0][2] == 1 and cons[1][2] == 1 and \
                   (cons[0][3] in STOPS or cons[0][3] in ('ch', 'ph', 'th')) and cons[1][3] in ('l', 'r') and \
                   not (cons[0][3] in 'dt' and cons[1][3] == 'l'):
                    mcl = True  # groupe muta cum liquida : reste en général avec la syllabe suivante
                else:
                    closed = True
        syls.append({'v': U[k], 'closed': closed, 'mcl': mcl})
    return w, L, syls, key

def stress(word):
    """-> dict(w, nsyl, idx (indices de lettres à mettre en gras) ou None, doutes=[...], decisive=(pos lettre) ou None)"""
    w, L, syls, key = syllables(word)
    res = {'w': w, 'nsyl': len(syls), 'idx': None, 'doutes': [], 'decisive': None, 'syls': syls, 'L': L}
    n = len(syls)
    if n == 0 or n == 1:
        return res
    def heavy(s):
        return s['v'][2] or s['v'][3] or s['closed']
    if n == 2:
        t = 0
    else:
        p = syls[-2]
        if p['v'][3] or p['closed']:
            t = n - 2  # lourde par diphtongue ou fermeture : quantité de la voyelle sans importance
        else:
            res['decisive'] = p['v'][1][0]  # voyelle de pénultième en syllabe ouverte : sa quantité décide
            if p['v'][4]:
                res['doutes'].append('quantité de la pénultième ancipite (longue ou brève selon les sources)')
            if p['mcl'] and not p['v'][2]:
                res['doutes'].append('muta cum liquida après la pénultième brève (la syllabe peut compter lourde)')
            t = n - 2 if p['v'][2] else n - 3
    # enclitique -que (lemmes finissant par -que)
    if n >= 3 and key.endswith('que') and key not in ('que',):
        te = n - 2  # syllabe devant -que
        if te != t:
            res['doutes'].append("mot en -que : l'accent change selon qu'on le traite comme enclitique ou non")
    if key in EI_AMBIG_WORDS:
        res['doutes'].append('ei diphtongue ou en hiatus selon les grammairiens')
    res['idx'] = syls[t]['v'][1]
    return res

def render(word, idx, fmt='md'):
    """Met en gras les lettres d'indices idx (indices dans la décomposition NFC)."""
    w, L = decompose(word)
    if not idx:
        return w
    out = []
    starts = {L[i][4]: L[i][5] for i in idx}
    a = L[idx[0]][4]; b = L[idx[-1]][5]
    seg = w[a:b]
    if fmt == 'md':
        return w[:a] + '**' + seg + '**' + w[b:]
    if fmt == 'typ':
        return w[:a] + '#strong[' + seg + ']' + w[b:]
    return w
