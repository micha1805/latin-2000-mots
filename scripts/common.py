import unicodedata, re
def strip_marks(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return unicodedata.normalize('NFC', s)
def norm(s):
    s = strip_marks(s).lower().replace('j', 'i').replace('v', 'u')
    return re.sub(r'[^a-z]', '', s)
ASSIM = [('inp','imp'),('inb','imb'),('inm','imm'),('inl','ill'),('inr','irr'),('adf','aff'),('adc','acc'),('adg','agg'),
         ('adl','all'),('adp','app'),('adr','arr'),('ads','ass'),('adt','att'),('conl','coll'),('conr','corr'),('conm','comm'),
         ('conp','comp'),('conb','comb'),('obf','off'),('obp','opp'),('obc','occ'),('subc','succ'),('subf','suff'),('subg','sugg'),
         ('subp','supp'),('subm','summ'),('exf','eff'),('adq','acq'),('ecf','eff'),('inc','inc'),('conq','conq')]
def variants(k):
    out = {k}
    for a, b in ASSIM:
        for x in list(out):
            if x.startswith(a): out.add(b + x[len(a):])
            if x.startswith(b): out.add(a + x[len(b):])
            # préfixe après re-/de-/...
    # quom/cum, uolt/uult, -os/-us vieilles graphies
    for x in list(out):
        out.add(x.replace('uo', 'ue') if x.startswith('uort') else x)
        if 'ii' in x: out.add(x.replace('ii', 'i'))
    return out
