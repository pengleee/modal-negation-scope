#!/usr/bin/env python3
"""Count H1-H3 under several codings of the negative cells and print a Markdown table.

    python3 -I hypotheses.py data/neg_scope_cells_supplemented.csv [old_cells.csv]

Codings (columns):
  old    the table before the 2026-12-20 fix of recode.py (optional second argument)
  base   inferred_scope after the fix (original annotations only)
  +high  scope_supplemented, using supplement rows of high confidence only
  +med   ... high and medium
  +all   ... high, medium and low
Each is counted over all cells and over the cells whose annotated position does not
conflict with the scope ("clean"; conflict recomputed for each coding by rule 7).

H3 counts forms (language, expression, full form) and only those whose positive weak
necessity is known; forms filled from a gloss alone have it unknown, and their number is
given in brackets.
"""
import csv, sys, collections

RANK = {'high': 1, 'medium': 2, 'low': 3}

def coding(c, level):
    """Return (scope, weakNec, conflict) of cell c under a coding level."""
    if level == 'old' or level == 'base':
        return c['inferred_scope'], c['positive_weak_necessity'], bool(c['conflict'])
    lim = {'high': 1, 'med': 2, 'all': 3}[level]
    if c['inferred_scope'] == 'UNDETERMINED' and RANK.get(c['supplement_confidence'], 9) > lim:
        return 'UNDETERMINED', c['positive_weak_necessity'], False
    return c['scope_supplemented'], c['weak_nec_supplemented'], bool(c['conflict_supplemented'])

def counts(cells, level, clean):
    rows = []
    for c in cells:
        sc, wn, cf = coding(c, level)
        if clean and cf:
            continue
        rows.append((c, sc, wn))
    acc = [(c, sc, wn) for c, sc, wn in rows if c['judgment'] == '1']
    n = lambda s, f=lambda c: True: sum(1 for c, sc, wn in acc if sc == s and f(c))
    epi = lambda c: c['flavor'] == 'epistemic'
    langs = sorted({c['iso'] for c in cells})
    more = less = tie = 0
    for l in langs:
        a = sum(1 for c, sc, wn in acc if c['iso'] == l and sc == 'NEG>POS')
        b = sum(1 for c, sc, wn in acc if c['iso'] == l and sc == 'POS>NEG')
        if a > b: more += 1
        elif a < b: less += 1
        elif a: tie += 1
    def forms(s):
        fs = {}
        for c, sc, wn in acc:
            if sc == s:
                fs[(c['iso'], c['expression'], c['full_form'])] = wn
        known = [v for v in fs.values() if v in ('yes', 'no')]
        unk = len(fs) - len(known)
        return f"{sum(v == 'yes' for v in known)}/{len(known)}" + (f' ({unk})' if unk else '')
    return {
        'determined cells (accepted)': sum(1 for c, sc, wn in acc if sc not in ('UNDETERMINED', 'LEXICAL')),
        'H1 NEG>POS : POS>NEG (cells)': f"{n('NEG>POS')} : {n('POS>NEG')}",
        'H1 languages more / tie / fewer': f'{more} / {tie} / {less}',
        'H2 POS>NEG epistemic': f"{n('POS>NEG', epi)}/{n('POS>NEG')}",
        'H2 NEG>POS epistemic': f"{n('NEG>POS', epi)}/{n('NEG>POS')}",
        'H2 NEC>NEG epistemic': f"{n('NEC>NEG', epi)}/{n('NEC>NEG')}",
        'H2 NEG>NEC epistemic': f"{n('NEG>NEC', epi)}/{n('NEG>NEC')}",
        'H3 NEC>NEG forms with weak nec.': forms('NEC>NEG'),
        'H3 NEG>NEC forms with weak nec.': forms('NEG>NEC'),
        'deontic NEG>NEC : NEC>NEG (cells)': f"{n('NEG>NEC', lambda c: c['flavor'] == 'deontic')} : {n('NEC>NEG', lambda c: c['flavor'] == 'deontic')}",
        'conflict cells removed': sum(1 for c in cells if coding(c, level)[2]) if clean else 0,
    }

cells = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
cols = []
if len(sys.argv) > 2:
    old = list(csv.DictReader(open(sys.argv[2], encoding='utf-8')))
    cols.append(('old', old))
cols += [('base', cells), ('high', cells), ('med', cells), ('all', cells)]
for clean in (False, True):
    res = [(name, counts(cs, name, clean)) for name, cs in cols]
    print(f"\n### {'clean (conflicts removed)' if clean else 'all cells'}\n")
    print('| | ' + ' | '.join({'old': 'old', 'base': 'base', 'high': '+high', 'med': '+med', 'all': '+all'}[n] for n, _ in res) + ' |')
    print('|---' * (len(res) + 1) + '|')
    for k in res[0][1]:
        print(f'| {k} | ' + ' | '.join(str(r[k]) for _, r in res) + ' |')
