#!/usr/bin/env python3
"""Fill in a base force for the cells that recode.py left UNDETERMINED, from
data/positive_force_supplement.csv, and keep the result apart from the original coding.

    python3 -I supplement.py <raw dir> data/neg_scope_cells.csv \
        data/positive_force_supplement.csv data/

Writes data/neg_scope_cells_supplemented.csv: every column of neg_scope_cells.csv unchanged,
plus
  supplied_base           NEC / POS / LEXICAL / UNRESOLVED from the supplement ('' if the
                          cell was already determined)
  supplement_confidence   high / medium / low
  supplement_basis        dataset-related-form, dataset-note, dataset-consistency,
                          dataset-other-flavors, linglib, dictionary, literature
  supplement_source       where the force comes from (see the supplement table)
  scope_supplemented      inferred_scope where recode.py determined it, else the scope
                          derived from supplied_base and the negated meaning by rule 3
  weak_nec_supplemented   the original positive_weak_necessity where the expression has
                          positive data; else from the related expressions; else the
                          supplement's weak_nec column ('unknown' if it gives none)
  conflict_supplemented   rule 7 applied to scope_supplemented

A supplement row with a flavor applies to that flavor only and takes precedence over the
expression's '*' row.

Checks: every supplement row matches at least one undetermined cell; every related
expression exists in the raw data; for a high-confidence row its positive forces (for the
row's flavor, or over all flavors for '*') are exactly supplied_base, for a medium row they
include it; low rows are not checked.
"""
import csv, sys, os, glob, collections

raw, cells_path, sup_path, out = sys.argv[1:5]

FAM = {'strong': 'NEC', 'weak necessity': 'NEC', 'weak': 'POS'}
pos = collections.defaultdict(set)
pos_f = collections.defaultdict(set)
wn = collections.defaultdict(bool)
exprs = set()
for f in sorted(glob.glob(os.path.join(raw, '*-summary.csv'))):
    iso = os.path.basename(f).split('-')[0]
    with open(f, encoding='utf-8-sig', newline='') as fh:
        for r in csv.DictReader(fh):
            r = {k.strip(): (v or '').strip() for k, v in r.items() if k}
            if not r['force'] and not r['flavor']:
                continue
            exprs.add((iso, r['expression']))
            if r['polarity'] == 'positive' and r['can_express'] == '1':
                pos[(iso, r['expression'])].add(FAM[r['force']])
                pos_f[(iso, r['expression'], r['flavor'])].add(FAM[r['force']])
                wn[(iso, r['expression'])] |= r['force'] == 'weak necessity'

SCOPE = {('NEC', 'notNec'): 'NEG>NEC', ('NEC', 'impos'): 'NEC>NEG',
         ('POS', 'impos'): 'NEG>POS', ('POS', 'notNec'): 'POS>NEG',
         ('NEC', 'notWeakNec'): 'NEG>NEC'}

sup = {}
problems = []
for s in csv.DictReader(open(sup_path, encoding='utf-8')):
    key = (s['iso'], s['expression'], s['flavor'])
    assert key not in sup, key
    sup[key] = s
    rel = [x for x in s['related_expressions'].split(';') if x]
    for x in rel:
        got = pos[(s['iso'], x)] if s['flavor'] == '*' else pos_f[(s['iso'], x, s['flavor'])]
        if (s['iso'], x) not in exprs:
            problems.append(f'{key}: related expression {x!r} not in raw data')
        elif s['supplied'] in ('NEC', 'POS') and (
                (s['confidence'] == 'high' and got != {s['supplied']}) or
                (s['confidence'] == 'medium' and s['supplied'] not in got)):
            problems.append(f'{key}: related {x!r} has positive forces {sorted(got)}')
    s['_rel'] = rel

cells = list(csv.DictReader(open(cells_path, encoding='utf-8')))
used = collections.Counter()
for c in cells:
    k = (c['iso'], c['expression'])
    c.update(supplied_base='', supplement_confidence='', supplement_basis='',
             supplement_source='', scope_supplemented=c['inferred_scope'],
             weak_nec_supplemented=c['positive_weak_necessity'])
    if c['inferred_scope'] == 'UNDETERMINED':
        s = sup.get(k + (c['flavor'],)) or sup.get(k + ('*',))
        if s is None:
            problems.append(f'{k}: undetermined cell with no supplement row')
        else:
            used[(s['iso'], s['expression'], s['flavor'])] += 1
            c.update(supplied_base=s['supplied'], supplement_confidence=s['confidence'],
                     supplement_basis=s['basis'], supplement_source=s['source'])
            if s['supplied'] in ('NEC', 'POS'):
                c['scope_supplemented'] = SCOPE[(s['supplied'], c['negated_meaning'])]
            elif s['supplied'] == 'LEXICAL':
                c['scope_supplemented'] = 'LEXICAL'
            if c['base_force'] == 'NONE':
                if s['_rel']:
                    c['weak_nec_supplemented'] = 'yes' if any(wn[(c['iso'], x)] for x in s['_rel']) else 'no'
                else:
                    c['weak_nec_supplemented'] = s['weak_nec'] or 'unknown'
    sc, an = c['scope_supplemented'], c['annotator_position']
    conflict = ''
    if c['judgment'] == '1':
        if sc.startswith('NEG>') and an == 'below':
            conflict = 'inferred NEG over modal, annotator says below'
        elif sc in ('NEC>NEG', 'POS>NEG') and an == 'above':
            conflict = 'inferred modal over NEG, annotator says above'
    c['conflict_supplemented'] = conflict
for k in sup:
    if not used[k]:
        problems.append(f'{k}: supplement row matches no undetermined cell')
if problems:
    sys.exit('\n'.join(problems))

with open(os.path.join(out, 'neg_scope_cells_supplemented.csv'), 'w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(cells[0]))
    w.writeheader(); w.writerows(cells)
und = [c for c in cells if c['inferred_scope'] == 'UNDETERMINED']
print(len(und), 'undetermined cells;',
      dict(collections.Counter((c['supplied_base'], c['supplement_confidence']) for c in und)))
print('scope_supplemented:', dict(collections.Counter(c['scope_supplemented'] for c in cells)))
