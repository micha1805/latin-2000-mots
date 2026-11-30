"""Construit data/liste2000.tsv à partir de :
 - sources/dcc_core.tsv (DCC Latin Core, rangs 1-997)
 - sources/lasla_matched.tsv + data/decisions.txt (LASLA 1981, mots suivants)
 - sources/kaikki-slim.jsonl (Wiktionnaire, via kaikki.org) : macrons, formes, nature
 - sources/ls-orth.json (Lewis & Short, Perseus) : 2e source de quantités
 - data/dcc_fr.txt : sens français des mots DCC
et calcule l'accent (scripts/accent.py)."""
import json, csv, sys, os, re, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
from common import norm, variants
from accent import stress, render, decompose, strip
H = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TARGET = 2000
log = open(f'{H}/data/build_log.txt', 'w')
def L(*a):
    print(*a, file=log)

# ---------- sources ----------
K = {}
for line in open(f'{H}/sources/kaikki-slim.jsonl'):
    d = json.loads(line)
    k = norm(d['word'])
    if k: K.setdefault(k, []).append(d)
EXCL = ('suffix', 'prefix', 'character', 'name', 'symbol', 'abbrev', 'phrase', 'proverb', 'romanization', 'affix', 'infix', 'interfix', 'circumfix')
def kcands(k):
    c = [d for d in K.get(k, []) if d['pos'] not in EXCL]
    return [d for d in c if not d.get('pfo')] + [d for d in c if d.get('pfo')]  # participes « form-of » en dernier
def headword(d):
    h = d['head'][0] if d['head'] else d['word']
    h = re.split(r' \(| m\b| f\b| n\b| c\b', h)[0].strip()
    h = h.split(' ')[0] if d['pos'] != 'adv' or ' ' not in h else h
    return unicodedata.normalize('NFC', h)

LS = {}
for e in json.load(open(f'{H}/sources/ls-orth.json')):
    o = e['orth'].strip().rstrip(',').strip()
    o = re.sub(r'([āēīōūȳ])\^', lambda m: m.group(1) + '\u0306', o)  # « ā^ » = quantité commune chez L&S
    if not o: continue
    for k in {norm(o), norm(re.sub(r'\d', '', e['key']))}:
        LS.setdefault(k, []).append(o)

def is_greek(d):
    for t in d.get('ety', [])[:2]:
        a = t.get('args') or {}
        n = t.get('name')
        if n in ('bor', 'bor+', 'lbor', 'der', 'der+', 'slbor') and a.get('2') == 'grc': return True
        if n in ('ety', 'etymon') and a.get('2', '') in (':bor', ':der', ':lbor', ':bor+', ':slbor') and str(a.get('3', '')).startswith('grc'): return True
    return 'from Ancient Greek' in d.get('etytext', '')[:120] and 'cognate' not in d.get('etytext', '')[:60].lower()

# ---------- quantité d'une voyelle dans une autre source ----------
def letters(word):
    w, Ls = decompose(word)
    out = []
    for i, (b, lg, br, di, s, e) in enumerate(Ls):
        if b.isalpha():
            nb = 'i' if b == 'j' else ('u' if b == 'v' else b)
            out.append((i, nb, lg, br))
    return out
def qty_at(word, pos_norm, ref_norm):
    """quantité de la voyelle à la position pos_norm (index dans la forme normalisée) ; None si inconnue / non alignable"""
    ls = letters(word)
    s = ''.join(x[1] for x in ls)
    if s != ref_norm:
        return 'nomatch'
    i, b, lg, br = ls[pos_norm]
    if lg and br: return 'anceps'
    if lg: return 'long'
    if br: return 'short'
    return 'unmarked'
def our_pos_norm(word, letter_idx):
    ls = letters(word)
    for k, x in enumerate(ls):
        if x[0] == letter_idx: return k, ''.join(y[1] for y in ls)
    return None, None

def verify(word, res, others_full, ls_forms):
    """others_full : formes macronisées d'autres sources « complètes » (absence de macron = brève).
    ls_forms : formes Lewis & Short (macron = longue, brève = brève, rien = inconnu)."""
    if res['decisive'] is None:
        return True, ''
    k, ref = our_pos_norm(word, res['decisive'])
    ours = qty_at(word, k, ref)
    if ours == 'anceps':
        return False, 'quantité ancipite dans la source'
    ours = 'long' if ours == 'long' else 'short'
    agree = []; disagree = []
    for src, forms in others_full:
        vals = set()
        for f in forms:
            q = qty_at(f, k, ref)
            if q == 'nomatch': continue
            vals.add('long' if q == 'long' else ('anceps' if q == 'anceps' else 'short'))
        if not vals: continue
        if ours in vals: agree.append(src)
        else: disagree.append(f"{src} : {'longue' if 'long' in vals else 'brève'}")
    lsv = set()
    for f in ls_forms:
        q = qty_at(f, k, ref)
        if q in ('long', 'short', 'anceps'): lsv.add(q)
    if lsv:
        if ours in lsv: agree.append('Lewis & Short')
        else: disagree.append(f"Lewis & Short : {'longue' if 'long' in lsv else ('brève' if 'short' in lsv else 'ancipite')}")
    vowel = ref[k]
    if disagree:
        return False, f"quantité du {vowel} de la pénultième contestée ({'; '.join(disagree)})"
    if not agree and ours == 'short' and k + 1 < len(ref) and ref[k + 1] in 'aeiouy':
        return True, 'règle « vocalis ante vocalem » (voyelle devant voyelle = brève), sans source contraire'
    if not agree:
        return False, f"quantité du {vowel} de la pénultième non confirmée par une 2e source"
    return True, 'confirmé : ' + ', '.join(agree)

# ---------- nature / formes ----------
DCC_POS = {
 'Noun: 1st Declension': 'nom (1re décl.)', 'Noun: 2nd Declension': 'nom (2e décl.)', 'Noun: 3rd Declension': 'nom (3e décl.)',
 'Noun: 4th Declension': 'nom (4e décl.)', 'Noun: 5th Declension': 'nom (5e décl.)', 'Noun: Indeclinable': 'nom indéclinable',
 'Verb: 1st Conjugation': 'verbe (1re conj.)', 'Verb: 2nd Conjugation': 'verbe (2e conj.)', 'Verb: 3rd Conjugation -ō': 'verbe (3e conj.)',
 'Verb: 3rd Conjugation -iō': 'verbe (3e conj. en -iō)', 'Verb: 4th Conjugation': 'verbe (4e conj.)', 'Verb: Irregular': 'verbe irrégulier',
 'Verb: Deponent': 'verbe déponent', 'Verb: Impersonal': 'verbe impersonnel',
 'Adjective: 1st and 2nd Declension': 'adjectif (1re/2e décl.)', 'Adjective: 3rd Declension': 'adjectif (3e décl.)',
 'Adjective: Numeral': 'adjectif numéral', 'Adjective: Indeclinable': 'adjectif indéclinable',
 'Adverb': 'adverbe', 'Conjunction': 'conjonction', 'Preposition': 'préposition', 'Pronoun': 'pronom'}
ORD = {'first': '1re', 'second': '2e', 'third': '3e', 'fourth': '4e', 'fifth': '5e'}
def fr_pos(d):
    h = d['head'][0] if d['head'] else ''
    p = d['pos']
    m = re.search(r'(first|second|third|fourth|fifth)[ -]declension', h)
    if p == 'noun':
        if 'indeclinable' in h: return 'nom indéclinable'
        return f"nom ({ORD[m.group(1)]} décl.)" if m else 'nom'
    if p == 'verb':
        if 'participle' in h:
            return 'participe-adjectif (1re/2e décl.)' if 'first/second' in h else 'participe-adjectif'
        c = re.search(r'(first|second|third|fourth) conjugation', h)
        dep = 'deponent' in h or re.search(r'perfect active \S+ sum', h) or (headword(d).endswith('or') and re.search(r'infinitive \S+ī\b', h))
        base = 'verbe déponent' if dep else 'verbe'
        if 'irregular' in h and not c: return base + ' irrégulier'
        if 'impersonal' in h: base = 'verbe impersonnel'
        if c:
            io = ' en -iō' if c.group(1) == 'third' and headword(d).endswith('iō') or (c.group(1) == 'third' and headword(d).endswith('ior')) else ''
            return f"{base} ({ORD[c.group(1)]} conj.{io})"
        return base
    if p == 'adj':
        if 'first/second' in h: return 'adjectif (1re/2e décl.)'
        if 'third-declension' in h or 'third declension' in h: return 'adjectif (3e décl.)'
        if 'indeclinable' in h: return 'adjectif indéclinable'
        return 'adjectif'
    return {'adv': 'adverbe', 'prep': 'préposition', 'conj': 'conjonction', 'intj': 'interjection', 'num': 'numéral',
            'pron': 'pronom', 'det': 'déterminant', 'particle': 'particule', 'postp': 'postposition'}.get(p, p)
def fr_forms(d):
    h = d['head'][0] if d['head'] else ''
    hw = headword(d)
    par = re.search(r'\((.*?)\)', h)
    inside = par.group(1) if par else ''
    def get(lbl):
        m = re.search(lbl + r' ([^,;)]+)', inside)
        return m.group(1).strip() if m else None
    p = d['pos']
    if p == 'noun':
        g = re.match(r'^\S+ ((?:m|f|n|c)(?: or (?:m|f|n))?(?: pl)?)\b', h)
        gen = get('genitive')
        gtxt = ''
        if g:
            gtxt = g.group(1).replace(' or ', '/').replace(' pl', '. pl')
            gtxt = re.sub(r'\b([mfnc])\b(?!\.)', r'\1.', gtxt)
        return ' '.join(x for x in (hw, gen, gtxt) if x)
    if p == 'verb':
        if 'participle' in h:
            f, n = get('feminine'), get('neuter')
            return f'{hw} -a -um' if f and n else hw
        parts = [hw] + [x for x in (get('present infinitive'), get('perfect active'), get('supine'), get('future active participle')) if x]
        if len(parts) == 1:
            parts += [x for x in (get('infinitive'), get('perfect')) if x]
        return ' '.join(parts)
    if p in ('adj', 'det', 'num'):
        f, n, gen = get('feminine'), get('neuter'), get('genitive')
        if f and n:
            if strip(f) == strip(hw)[:-2] + 'a' and strip(n) == strip(hw)[:-2] + 'um' and hw.endswith('us'):
                return f'{hw} -a -um'
            return f'{hw} {f} {n}'
        if n and not f:
            if strip(n) == strip(hw)[:-2] + 'e' and strip(hw).endswith('is'):
                return f'{hw} -e'
            return f'{hw} {n}'
        if gen: return f'{hw} {gen}'
        return hw
    return hw

# ---------- DCC ----------
dcc = list(csv.DictReader(open(f'{H}/sources/dcc_core.tsv'), delimiter='\t'))
dfr = {}
for l in open(f'{H}/data/dcc_fr.txt'):
    if l.startswith('#') or not l.strip(): continue
    n, g = l.rstrip('\n').split('|', 1); dfr[int(n)] = g
assert len(dfr) == len(dcc) == 997, (len(dfr), len(dcc))
dkeys = set()
for d in dcc:
    for part in d['lemma'].replace('/', ' ').split():
        dkeys |= variants(norm(part))
    for part in re.split(r'[ ,/]+', d['forms']):
        if part and not part.startswith('-'): dkeys |= variants(norm(part))
# mots latins cités dans les gloses DCC (ex. « multō, by far ») : liste pour contrôle
dmention = {}
for d in dcc:
    for tok in re.findall(r"[A-Za-zāēīōūȳĀĒĪŌŪ]+", d['meaning']):
        dmention.setdefault(norm(tok), set()).add(d['lemma'])

rows = []
# confirmations faites à la main (source citée) quand l'appariement automatique échoue
MANUEL = {'māiōrēs': "Lewis & Short, entrée « mājōres » (ō long, cf. mājor, mājōris)"}
def add_row(lemma, forms, pos, sens, source, greek, others_full, ls_forms):
    forms = forms.replace(' or ', ' / ')
    parts = lemma.split('/')
    mds, typs, statuses, reasons, probables = [], [], [], [], []
    for part in parts:
        res = stress(part)
        doutes = list(res['doutes'])
        ok, why = verify(part, res, others_full, ls_forms) if res['idx'] else (True, '')
        if res['idx'] and not ok and part in MANUEL: ok, why = True, 'confirmé à la main : ' + MANUEL[part]
        if res['idx'] and not ok: doutes.append(why)
        if res['idx'] and greek and res['decisive'] is not None:
            doutes.append("mot d'origine grecque (quantité de la pénultième à confirmer)")
        if res['nsyl'] <= 1:
            mds.append(part); typs.append(part); statuses.append('monosyllabe'); continue
        if doutes:
            mds.append(part); typs.append(part); statuses.append('incertain'); reasons.append('; '.join(doutes))
            probables.append(render(part, res['idx'], 'md'))
        else:
            mds.append(render(part, res['idx'], 'md')); typs.append(render(part, res['idx'], 'typ')); statuses.append('ok')
            if why: L(f'  {part}: {why}')
    st = 'incertain' if 'incertain' in statuses else ('ok' if 'ok' in statuses else 'monosyllabe')
    rows.append({'n': len(rows) + 1, 'lemme': lemma, 'lemme_md': '/'.join(mds), 'lemme_typ': '/'.join(typs), 'formes': forms,
                 'nature': pos, 'sens': sens, 'source': source, 'accent': st, 'raison': ' | '.join(reasons),
                 'accent_probable': '/'.join(probables)})

def kfind(word, pos_hint=None):
    c = kcands(norm(word))
    if pos_hint:
        c2 = [d for d in c if d['pos'] == pos_hint]
        if c2: return c2
    return c
POSMAP = {'Noun': 'noun', 'Verb': 'verb', 'Adjective': 'adj', 'Adverb': 'adv', 'Conjunction': 'conj', 'Preposition': 'prep', 'Pronoun': 'pron'}
for i, d in enumerate(dcc, 1):
    lemma = unicodedata.normalize('NFC', d['lemma'])
    others = []
    for part in lemma.split('/'):
        p = part.rstrip('-')
        kp = POSMAP.get(d['pos'].split(':')[0])
        c = kfind(p, kp)
        others.append(('Wiktionnaire', [headword(x) for x in c]))
    greek = any(is_greek(x) for x in kfind(lemma.split('/')[0].rstrip('-'), POSMAP.get(d['pos'].split(':')[0]))[:1])
    lsf = LS.get(norm(lemma.split('/')[0]), [])
    add_row(lemma, d['forms'], DCC_POS.get(d['pos'], d['pos']), dfr[i], f"DCC {d['rank']}", greek, others[:1], lsf)

# ---------- LASLA ----------
lm = {r['ordre']: r for r in csv.DictReader(open(f'{H}/sources/lasla_matched.tsv'), delimiter='\t')}
seen = set(); n_new = 0
dropped = []
for l in open(f'{H}/data/decisions.txt'):
    if l.startswith('#') or not l.strip(): continue
    o, act, lem, sens = l.rstrip('\n').split('|', 3)
    if act != 'K': continue
    r = lm[o]
    if lem == '' or re.fullmatch(r'c\d+', lem):
        c = kcands(r['cle'])
        idx = int(lem[1:]) - 1 if lem else 0
        if idx >= len(c):
            dropped.append((o, lem, 'candidat absent')); continue
        d = c[idx]
    else:
        w, _, ph = lem.partition('#')
        c = kfind(w, ph or None)
        if not c:
            dropped.append((o, lem, 'introuvable dans le Wiktionnaire')); continue
        d = c[0]
        if ph and d['pos'] != ph:
            L(f'{o} {lem}: nature {ph} absente, pris {d["pos"]}')
    hw = headword(d)
    k = norm(hw)
    if k in dkeys:
        dropped.append((o, hw, 'déjà dans la DCC')); continue
    sig = (hw, d['pos'], sens)
    if (hw, sens) in seen:
        dropped.append((o, hw, 'doublon')); continue
    seen.add((hw, sens))
    if len(rows) >= TARGET: break
    others = [('DCC', [])]  # pas de DCC pour ces mots
    lsf = LS.get(k, [])
    add_row(hw, fr_forms(d), fr_pos(d), sens, f"LASLA {o}", is_greek(d), [], lsf)
    rows[-1]['_mention'] = sorted(dmention.get(k, []))
    n_new += 1

L('écartés :'); [L('  ', *x) for x in dropped]
with open(f'{H}/data/liste2000.tsv', 'w') as f:
    cols = ['n', 'lemme', 'lemme_md', 'lemme_typ', 'formes', 'nature', 'sens', 'source', 'accent', 'raison', 'accent_probable']
    f.write('\t'.join(cols) + '\n')
    for r in rows:
        f.write('\t'.join(str(r[c]) for c in cols) + '\n')
print('total', len(rows), 'nouveaux', n_new, 'incertains', sum(r['accent'] == 'incertain' for r in rows),
      'mono', sum(r['accent'] == 'monosyllabe' for r in rows), 'écartés', len(dropped))
with open(f'{H}/data/mentions_dcc.txt', 'w') as f:
    for r in rows:
        if r.get('_mention'): f.write(f"{r['n']} {r['lemme']} cité dans la glose DCC de : {', '.join(r['_mention'])}\n")
