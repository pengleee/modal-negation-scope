#!/usr/bin/env python3
"""Hand review of the 53 cells where the inferred semantic scope and the annotator's
high/low position disagree (old rule, judgment 0 included).

    python3 -I conflict_review.py <neg_scope_cells.csv> <out dir>
    python3 -I conflict_review.py <neg_scope_cells_supplemented.csv> <out dir> scope_supplemented

The second form reviews the conflicts under the supplemented scopes and writes
conflict_review_supplemented.csv. Entries added on 2026-12-20 cover the forms that became
determined when the recode bug was fixed (ell den prepi, nld kan/kunnen niet, rus ne možet)
or that the supplement filled in.

Categories (assigned by hand, per form; reasons in REVIEW below):
  A rule      rejected cell; comparing it with the form's position was a coding-rule error
  B linear    annotator recorded linear/morphological order, not hierarchy
              (head-final suffix negation, postverbal 'niet', negation inside the
              embedded verb before the modal)
  C inverted  one language's labels are inverted against both surface order and meaning
  D mismatch  negation surfaces above the modal but scopes below it (or a possibility
              modal reads over a surface-high negation): the phenomenon under study
  E ambiguous the form has both readings; the annotator gave the default one
  F unsure    the annotator's note says the scope could not be told and contradicts
              the accepted judgment
"""
import csv, sys, os, collections

REVIEW = {
 ('aka','ɛnsɛsɛ'): ('F', 'note: "hard to tell ... seems like the negation scopes lower", but the accepted reading is non-necessity (negation over the modal)'),
 ('hin','nahi ... sakte/sakti/sakta hai'): ('D', 'nahi precedes the verb + sakta (surface high); the accepted reading is "may not" (modal over negation); the same form also gives "cannot" in another flavor'),
 ('jpn','(ar)e + negation'): ('B', 'negation suffix follows the potential suffix: last in linear order, labelled low, but in a head-final word it is the higher head'),
 ('jpn','koto-ga deki + negation'): ('B', 'negation follows dekiru; same head-final pattern'),
 ('jpn','koto-ga dekiru + negation'): ('B', 'negation follows dekiru; same head-final pattern'),
 ('jpn','nichigainai + negation'): ('B', 'negation follows nichigainai; head-final; note: "slightly odd"'),
 ('jpn','negation + temo ii'): ('B', 'negation is on the embedded verb before -temo ii (first in linear order, labelled high) but sits inside the modal\'s complement'),
 ('khm','mən treuh'): ('D', 'negation precedes the necessity modal but the reading is "must not" (modal over negation)'),
 ('kor','(none given)'): ('B', 'negation is on the embedded verb before -to toy- (labelled high) but sits inside the modal\'s complement'),
 ('kor','NEG-to toyn-ta'): ('B', 'negation is on the embedded verb before -to toy- (labelled high) but sits inside the modal\'s complement'),
 ('nld','kun/kunnen niet'): ('B', 'V2: niet follows the finite modal in linear order (labelled low) but scopes over it'),
 ('nld','mag niet'): ('B', 'V2: niet follows the finite modal in linear order (labelled low) but scopes over it'),
 ('nld','moet niet'): ('E', 'note: with stress on moet, negation can scope over the modal; the low label is the unstressed reading "must not"'),
 ('ell','den prepi'): ('D', 'den precedes prepi (surface high) with the reading "must not" (modal over negation)'),
 ('jpn','tashika + negation'): ('B', 'negation follows tashika; same head-final pattern'),
 ('jpn','wake-(ga) + negation'): ('B', 'negation (nai) follows wake-ga; same head-final pattern'),
 ('nld','kan/kunnen niet'): ('B', 'V2: niet follows the finite modal in linear order (labelled low) but scopes over it'),
 ('nld','kun geen/niet'): ('B', 'V2: niet/geen follows the finite modal in linear order (labelled low) but scopes over it'),
 ('nld','mogen niet'): ('B', 'niet follows the modal in linear order (labelled low) but scopes over it'),
 ('pes','momken ... hatmi nist'): ('B', 'the negative copula nist follows hatmi: last in linear order, labelled low, but the higher head'),
 ('pes','momken n-ist'): ('B', 'the negative copula n-ist follows momken: last in linear order, labelled low, but the higher head'),
 ('rus','ne možet'): ('D', 'ne precedes možet (surface high) with the reading "may not" (modal over negation)'),
 ('pes','ne- ... -tavan-'): ('D', 'negation prefix on the modal (surface high) with the reading "might not" (modal over negation)'),
 ('pes','na-bayad'): ('D', 'negation prefix on bayad (surface high) with the reading "must not"; the note itself says "bayad embedding a negation"'),
 ('pes','emkan na-'): ('B', 'negation is on the light verb after emkan: last in linear order, labelled low, but scopes over the modal'),
 ('rus','ne dolžen'): ('D', 'ne precedes dolžen (surface high) with the reading "must not / should not"'),
 ('rus','ne mozno'): ('A', 'rejected cell'),
 ('rus','vozmožno net'): ('A', 'rejected cell'),
 ('spa','no deber'): ('D', 'no precedes deber (surface high) with the reading "must not"'),
 ('tgl','NEG dapat + V'): ('D', 'hindi precedes dapat (surface high) with the reading "must not"'),
 ('tur','clause + gerek değil'): ('B', 'değil follows the modal predicate: last in linear order, labelled low, but the higher head'),
 ('tur','clause + lazım değil'): ('B', 'değil follows the modal predicate; same head-final pattern'),
 ('tur','clause + mümkün değil'): ('B', 'değil follows the modal predicate; same head-final pattern'),
 ('tur','şart değil'): ('B', 'değil (neg.cop) follows şart; same head-final pattern'),
}
INVERTED = {'yue'}

cells = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
scope_col = sys.argv[3] if len(sys.argv) > 3 else 'inferred_scope'
extra = ('supplement_confidence',) if scope_col != 'inferred_scope' else ()
out = []
for r in cells:
    sc, an = r[scope_col], r['annotator_position']
    old = (sc.startswith('NEG>') and an == 'below') or (sc in ('NEC>NEG', 'POS>NEG') and an == 'above')
    if not old:
        continue
    k = (r['iso'], r['full_form'])
    if r['judgment'] != '1':
        cat, why = 'A', 'rejected cell: the form cannot carry this scope, so its annotated position is not evidence against it'
    elif r['iso'] in INVERTED:
        cat, why = 'C', 'Cantonese labels run opposite to both order and meaning: m hoji (neg first, "cannot") is low, jau honang m (neg after the modal, "may not") is high'
    else:
        cat, why = REVIEW[k]
    out.append({c: r[c] for c in ('iso', 'expression', 'full_form', 'flavor', 'negated_meaning',
                                  'judgment')} | {scope_col: sc, 'annotator_raw': r['annotator_raw']}
               | {c: r[c] for c in extra} | {'category': cat, 'reason': why})
cols = list(out[0])
os.makedirs(sys.argv[2], exist_ok=True)
name = 'conflict_review.csv' if scope_col == 'inferred_scope' else 'conflict_review_supplemented.csv'
with open(os.path.join(sys.argv[2], name), 'w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(out)
print(len(out), collections.Counter(o['category'] for o in out))
print({c: sorted({o['iso'] for o in out if o['category'] == c}) for c in 'ABCDEF'})
