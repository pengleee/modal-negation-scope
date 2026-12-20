#!/usr/bin/env python3
"""Recode the negative-context cells of the force-flavor dataset (release 1.1.0) into a
form-level scope table.

    python3 -I recode.py <path to Linglib/Data/ForceFlavor/raw> <output dir>

Unit: one negative cell (language, expression, full_form, flavor, negated meaning) with a
judgment 1 or 0. Cells marked '?' are dropped.

Coding rules
1. Negated meaning: force 'strong' in a negative context = non-necessity (notNec, ~[]p);
   'weak' = impossibility (impos, ~<>p); 'weak necessity' kept as notWeakNec.
2. Base force of the modal: the forces the same expression is accepted with in POSITIVE
   contexts, first for the same flavor; if none there, over all flavors.
   strong / weak necessity -> NEC; weak -> POS. A set with both -> MIXED; empty -> NONE.
   base_source says which (flavor / any-flavor / none).
   (Until 2026-12-20 this step read the force set with set.pop(), which emptied it, so a
   later cell of the same expression could fall back to any-flavor or to NONE; 16 cells were
   wrongly UNDETERMINED and 12 had the wrong base_source. No determined scope was affected.)
3. Inferred scope (semantic): NEC+notNec -> NEG>NEC; NEC+impos -> NEC>NEG;
   POS+impos -> NEG>POS; POS+notNec -> POS>NEG.
4. Lexical negation: syntactically_negated == 'no' -> scope LEXICAL (negation not a
   separate word; not decomposed), whatever the base force.
5. Otherwise MIXED or NONE base -> scope UNDETERMINED (reason recorded).
6. Annotator position (raw syntactically_negated) normalized: high -> above,
   low/below -> below, yes -> overt (position not given), no -> none, low/high -> both,
   blank -> missing.
7. Conflict flag (accepted cells only): inferred scope NEG>X but annotator says below, or
   X>NEG but annotator says above. A rejected cell (judgment 0) says the form cannot carry
   that scope, so the annotator's position for the form is not compared with it.
   The hand review of every flagged cell is in data/conflict_review.csv; it shows that the
   annotator column records surface position under language-specific conventions, so the
   flag marks a surface/semantics difference, not an error in either column.
"""
import csv, sys, os, glob, collections

raw, out = sys.argv[1], sys.argv[2]
rows = []
for f in sorted(glob.glob(os.path.join(raw, '*-summary.csv'))):
    iso = os.path.basename(f).split('-')[0]
    with open(f, encoding='utf-8-sig', newline='') as fh:
        for r in csv.DictReader(fh):
            r = {k.strip(): (v or '').strip().replace('？', '?') for k, v in r.items() if k}
            if not r['force'] and not r['flavor']:
                continue
            r['iso'] = iso
            rows.append(r)

FAM = {'strong': 'NEC', 'weak necessity': 'NEC', 'weak': 'POS'}
pos_by_flavor = collections.defaultdict(set)
pos_any = collections.defaultdict(set)
pos_wn = collections.defaultdict(bool)
for r in rows:
    if r['polarity'] == 'positive' and r['can_express'] == '1':
        k = (r['iso'], r['expression'])
        pos_by_flavor[k + (r['flavor'],)].add(FAM[r['force']])
        pos_any[k].add(FAM[r['force']])
        if r['force'] == 'weak necessity':
            pos_wn[k] = True

NORM = {'high': 'above', 'low': 'below', 'below': 'below', 'yes': 'overt', 'no': 'none',
        'low/high': 'both', '': 'missing'}
MEANING = {'strong': 'notNec', 'weak': 'impos', 'weak necessity': 'notWeakNec'}
SCOPE = {('NEC', 'notNec'): 'NEG>NEC', ('NEC', 'impos'): 'NEC>NEG',
         ('POS', 'impos'): 'NEG>POS', ('POS', 'notNec'): 'POS>NEG',
         ('NEC', 'notWeakNec'): 'NEG>NEC'}

def base(k, flavor):
    s = pos_by_flavor.get(k + (flavor,))
    if s:
        src = 'flavor'
    else:
        s, src = pos_any.get(k, set()), 'any-flavor'
        if not s:
            return 'NONE', 'none'
    return (next(iter(s)) if len(s) == 1 else 'MIXED'), src

out_rows = []
for r in rows:
    if r['polarity'] != 'negative' or r['can_express'] not in ('0', '1'):
        continue
    k = (r['iso'], r['expression'])
    b, src = base(k, r['flavor'])
    m = MEANING[r['force']]
    annot = NORM.get(r['syntactically_negated'], r['syntactically_negated'])
    if r['syntactically_negated'] == 'no':
        scope, reason = 'LEXICAL', 'negation not a separate word (annotator: no)'
    elif (b, m) in SCOPE:
        scope, reason = SCOPE[(b, m)], ''
    else:
        scope = 'UNDETERMINED'
        reason = {'MIXED': 'modal has both necessity and possibility readings in positive contexts',
                  'NONE': 'no positive-context judgment for this expression'}[b]
    conflict = ''
    if r['can_express'] != '1':
        pass
    elif scope.startswith('NEG>') and annot == 'below':
        conflict = 'inferred NEG over modal, annotator says below'
    elif scope in ('NEC>NEG', 'POS>NEG') and annot == 'above':
        conflict = 'inferred modal over NEG, annotator says above'
    out_rows.append({
        'iso': r['iso'], 'expression': r['expression'],
        'full_form': ' '.join(r['full_form'].split()) or '(none given)',
        'flavor': r['flavor'], 'negated_meaning': m, 'judgment': r['can_express'],
        'base_force': b, 'base_source': src,
        'positive_weak_necessity': 'yes' if pos_wn[k] else 'no',
        'inferred_scope': scope, 'undetermined_reason': reason,
        'annotator_raw': r['syntactically_negated'], 'annotator_position': annot,
        'conflict': conflict, 'notes': ' '.join(r['notes'].split())})

out_rows.sort(key=lambda x: (x['iso'], x['expression'], x['full_form'], x['flavor']))
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, 'neg_scope_cells.csv'), 'w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(out_rows[0]))
    w.writeheader(); w.writerows(out_rows)

# form-level table: one row per (iso, expression, full_form)
forms = collections.OrderedDict()
for x in out_rows:
    key = (x['iso'], x['expression'], x['full_form'])
    f = forms.setdefault(key, {'iso': x['iso'], 'expression': x['expression'],
                               'full_form': x['full_form'], 'base_force': set(),
                               'accepted': [], 'rejected': [], 'scopes': set(),
                               'annotator_position': set(), 'conflicts': 0, 'cells': 0})
    f['cells'] += 1
    f['base_force'].add(x['base_force'])
    cell = f"{x['negated_meaning']}/{x['flavor']}"
    (f['accepted'] if x['judgment'] == '1' else f['rejected']).append(cell)
    if x['judgment'] == '1':
        f['scopes'].add(x['inferred_scope'])
    f['annotator_position'].add(x['annotator_position'])
    f['conflicts'] += bool(x['conflict'])
with open(os.path.join(out, 'neg_scope_forms.csv'), 'w', encoding='utf-8', newline='') as fh:
    cols = ['iso', 'expression', 'full_form', 'cells', 'base_force', 'scopes', 'accepted',
            'rejected', 'annotator_position', 'conflicts']
    w = csv.DictWriter(fh, fieldnames=cols); w.writeheader()
    for f in forms.values():
        w.writerow({c: ('; '.join(sorted(f[c])) if isinstance(f[c], set) else
                        '; '.join(f[c]) if isinstance(f[c], list) else f[c]) for c in cols})
print(len(out_rows), 'cells;', len(forms), 'forms')
