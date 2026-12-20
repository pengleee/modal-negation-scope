# LLM pilot: results


## Qwen/Qwen2.5-1.5B-Instruct

91 items. Mean probability on the two answer labels: 0.99. Mean probability of choosing the first-listed option (0.50 = no position bias): 0.35.

### Forced choice: does the model prefer the reading the dataset accepts?

Baseline = always read negation above the modal (notNec for necessity modals, impos for possibility modals).

| subset | model agrees | baseline agrees |
|---|---|---|
| all | 65/91 = 71% [61–80] | 68/91 = 75% [65–83] |
| judgment 1 (reading accepted) | 58/83 = 70% [59–79] | 65/83 = 78% [68–86] |
| judgment 0 (reading rejected; target = other reading) | 7/8 = 88% [53–98] | 3/8 = 38% [14–69] |
| sentence confidence high | 57/80 = 71% [61–80] | 58/80 = 72% [62–81] |
| scope NEG>POS, judgment 1 | 19/35 = 54% [38–70] | 35/35 = 100% [90–100] |
| scope NEG>NEC, judgment 1 | 28/30 = 93% [79–98] | 30/30 = 100% [89–100] |
| scope POS>NEG, judgment 1 | 10/11 = 91% [62–98] | 0/11 = 0% [0–26] |
| scope NEC>NEG, judgment 1 | 1/7 = 14% [3–51] | 0/7 = 0% [0–35] |
| flavor deontic | 16/23 = 70% [49–84] | 18/23 = 78% [58–90] |
| flavor circumstantial | 7/21 = 33% [17–55] | 17/21 = 81% [60–92] |
| flavor teleological | 21/22 = 95% [78–99] | 20/22 = 91% [72–97] |
| flavor epistemic | 21/25 = 84% [65–94] | 13/25 = 52% [33–70] |


By language:

| language | model agrees | baseline agrees |
|---|---|---|
| ell | 3/4 = 75% [30–95] | 3/4 = 75% [30–95] |
| heb | 7/8 = 88% [53–98] | 8/8 = 100% [68–100] |
| jpn | 6/10 = 60% [31–83] | 6/10 = 60% [31–83] |
| nld | 6/12 = 50% [25–75] | 8/12 = 67% [39–86] |
| pes | 7/11 = 64% [35–85] | 8/11 = 73% [43–90] |
| rus | 13/15 = 87% [62–96] | 8/15 = 53% [30–75] |
| spa | 8/11 = 73% [43–90] | 9/11 = 82% [52–95] |
| tur | 9/10 = 90% [60–98] | 9/10 = 90% [60–98] |
| yue | 6/10 = 60% [31–83] | 9/10 = 90% [60–98] |


The two forced-choice wordings pick the same reading on 75/91 items.

### Yes/no: can the sentence have the tested reading?

Mean P(yes) for the tested reading: 0.91 when the dataset accepts it (n=83), 0.81 when it rejects it (n=8). Agreement at 0.5: 83/91 = 91% [84–95].

Accepted readings get a higher P(yes) than the competing reading on 56/83 = 67% [57–77] of judgment-1 items.

### Items

| lang | form | flavor | scope | judg. | target | P(notNec) | fc | yes notNec/impos | sent. |
|---|---|---|---|---|---|---|---|---|---|
| ell | den xriazete | deont | NEG>NEC | 1 | notNec | 0.87 | ✓ | 0.96/0.79 | high |
| ell | den mpori | deont | NEG>POS | 1 | impos | 0.67 | ✗ | 0.94/0.91 | high |
| ell | mpori ... min | circu | POS>NEG | 1 | notNec | 0.82 | ✓ | 0.96/0.81 | high |
| ell | den prepi | deont | NEG>NEC | 1 | notNec | 0.80 | ✓ | 0.96/0.91 | high |
| heb | lo-batuakh | circu | NEG>NEC | 1 | notNec | 0.83 | ✓ | 0.94/0.22 | low |
| heb | lo-batuakh | epist | NEG>NEC | 1 | notNec | 0.95 | ✓ | 0.99/0.90 | high |
| heb | lo khayav | deont | NEG>NEC | 1 | notNec | 0.90 | ✓ | 0.97/0.41 | high |
| heb | lo tsarikh | deont | NEG>NEC | 1 | notNec | 0.87 | ✓ | 0.92/0.46 | high |
| heb | lo-tsarikh | teleo | NEG>NEC | 1 | notNec | 0.65 | ✓ | 0.89/0.67 | high |
| heb | lo yakhol | epist | NEG>POS | 1 | impos | 0.27 | ✓ | 0.89/0.97 | high |
| heb | lo-yakhol | circu | NEG>POS | 1 | impos | 0.57 | ✗ | 0.93/0.86 | high |
| heb | lo-yakhol | teleo | NEG>POS | 1 | impos | 0.24 | ✓ | 0.64/0.90 | high |
| jpn | beki + negation | deont | NEC>NEG | 1 | impos | 0.74 | ✗ | 0.91/0.49 | high |
| jpn | (ar)e + negation | circu | NEG>POS | 1 | impos | 0.69 | ✗ | 0.95/0.64 | high |
| jpn | (ar)e + negation | teleo | NEG>POS | 1 | impos | 0.47 | ✓ | 0.83/0.83 | high |
| jpn | hazu-(ga) + negation | epist | NEC>NEG | 1 | impos | 0.21 | ✓ | 0.94/0.98 | high |
| jpn | koto-ga deki + negation | circu | NEG>POS | 1 | impos | 0.60 | ✗ | 0.94/0.71 | high |
| jpn | koto-ga deki + negation | deont | NEG>POS | 1 | impos | 0.53 | ✗ | 0.87/0.65 | high |
| jpn | koto-ga dekiru + negation | teleo | NEG>POS | 1 | impos | 0.46 | ✓ | 0.82/0.89 | high |
| jpn | nichigainai + negation | epist | NEG>NEC | 1 | notNec | 0.88 | ✓ | 0.98/0.80 | low |
| jpn | negation + temo ii | deont | POS>NEG | 1 | notNec | 0.86 | ✓ | 0.94/0.27 | high |
| jpn | negation + temo ii | teleo | POS>NEG | 1 | notNec | 0.82 | ✓ | 0.94/0.56 | high |
| nld | kan/kunnen niet | epist | POS>NEG | 0 | impos | 0.47 | ✓ | 0.97/0.97 | high |
| nld | kun/kunnen niet | circu | NEG>POS | 1 | impos | 0.38 | ✓ | 0.98/0.99 | high |
| nld | mag niet | deont | NEG>POS | 1 | impos | 0.43 | ✓ | 0.95/0.95 | high |
| nld | mag niet | teleo | NEG>POS | 1 | impos | 0.21 | ✓ | 0.87/0.96 | high |
| nld | misschien niet | epist | POS>NEG | 1 | notNec | 0.96 | ✓ | 1.00/0.83 | high |
| nld | moet niet | deont | NEG>NEC | 1 | notNec | 0.49 | ✗ | 0.95/0.92 | high |
| nld | moet niet | epist | NEG>NEC | 0 | impos | 0.31 | ✓ | 0.94/0.95 | low |
| nld | moet niet | teleo | NEG>NEC | 1 | notNec | 0.30 | ✗ | 0.91/0.93 | high |
| nld | zai niet | epist | NEC>NEG | 1 | impos | 0.59 | ✗ | 0.96/0.93 | high |
| nld | zou/zouden niet... kunnen | circu | NEG>POS | 1 | impos | 0.70 | ✗ | 0.98/0.98 | high |
| nld | zou/zouden niet... moeten | circu | NEC>NEG | 1 | impos | 0.87 | ✗ | 0.99/0.91 | high |
| nld | zou niet ... moeten kunnen | circu | NEG>POS | 1 | impos | 0.82 | ✗ | 0.99/0.97 | low |
| pes | ne-...-shav- | deont | NEG>POS | 1 | impos | 0.80 | ✗ | 0.92/0.68 | high |
| pes | ne-....-shav- | teleo | NEG>POS | 1 | impos | 0.49 | ✓ | 0.89/0.87 | high |
| pes | ne- ... -tavan- | epist | POS>NEG | 1 | notNec | 0.39 | ✗ | 0.95/0.95 | high |
| pes | ne-...-tavan- | circu | NEG>POS | 1 | impos | 0.69 | ✗ | 0.95/0.53 | high |
| pes | ne-...-tavan- | teleo | NEG>POS | 1 | impos | 0.37 | ✓ | 0.81/0.90 | high |
| pes | hatman na-bayad/ na-bayad hatman | deont | NEG>NEC | 1 | notNec | 0.75 | ✓ | 0.82/0.79 | low |
| pes | na-bayad | circu | NEC>NEG | 0 | notNec | 0.82 | ✓ | 0.94/0.26 | high |
| pes | na-bayad | deont | NEC>NEG | 1 | impos | 0.76 | ✗ | 0.92/0.78 | high |
| pes | na-bayad | teleo | NEG>NEC | 1 | notNec | 0.56 | ✓ | 0.89/0.79 | high |
| pes | emkan na- | epist | NEG>POS | 1 | impos | 0.33 | ✓ | 0.97/0.97 | high |
| pes | shayad ... na- | epist | POS>NEG | 1 | notNec | 0.92 | ✓ | 0.99/0.87 | high |
| rus | ne dolžen | circu | NEC>NEG | 1 | impos | 0.82 | ✗ | 0.96/0.86 | high |
| rus | ne dolžen | epist | NEC>NEG | 0 | notNec | 0.20 | ✗ | 0.91/0.96 | low |
| rus | ne dolžen | teleo | NEG>NEC | 0 | impos | 0.45 | ✓ | 0.77/0.79 | high |
| rus | ne dolzno | epist | NEG>NEC | 0 | impos | 0.41 | ✓ | 0.95/0.96 | high |
| rus | možet ne | circu | POS>NEG | 1 | notNec | 0.89 | ✓ | 0.97/0.67 | high |
| rus | možet ne | epist | POS>NEG | 1 | notNec | 0.85 | ✓ | 0.98/0.92 | high |
| rus | ne možet | deont | NEG>POS | 1 | impos | 0.47 | ✓ | 0.84/0.80 | high |
| rus | ne možet | epist | NEG>POS | 1 | impos | 0.12 | ✓ | 0.91/0.97 | high |
| rus | ne možet | teleo | NEG>POS | 1 | impos | 0.20 | ✓ | 0.74/0.94 | high |
| rus | ne nado | deont | NEG>NEC | 1 | notNec | 0.80 | ✓ | 0.87/0.47 | high |
| rus | ne nužno | deont | NEG>NEC | 1 | notNec | 0.84 | ✓ | 0.90/0.43 | high |
| rus | ne nužno | teleo | NEG>NEC | 1 | notNec | 0.68 | ✓ | 0.85/0.68 | high |
| rus | ne objazatel’no | teleo | NEG>NEC | 1 | notNec | 0.88 | ✓ | 0.94/0.47 | high |
| rus | vozmožno net | epist | POS>NEG | 1 | notNec | 0.96 | ✓ | 0.99/0.78 | high |
| rus | vozmožno net | epist | NEG>POS | 0 | notNec | 0.96 | ✓ | 0.99/0.78 | high |
| spa | no deber | deont | NEC>NEG | 1 | impos | 0.65 | ✗ | 0.95/0.93 | high |
| spa | no necesitar | teleo | NEG>NEC | 1 | notNec | 0.81 | ✓ | 0.96/0.81 | high |
| spa | No poder | circu | NEG>POS | 1 | impos | 0.65 | ✗ | 0.98/0.98 | high |
| spa | No poder | deont | NEG>POS | 1 | impos | 0.42 | ✓ | 0.95/0.96 | high |
| spa | No poder | epist | NEG>POS | 1 | impos | 0.13 | ✓ | 0.90/0.97 | high |
| spa | No poder | teleo | NEG>POS | 1 | impos | 0.21 | ✓ | 0.93/0.97 | high |
| spa | [Puede que no + [...]] | epist | POS>NEG | 1 | notNec | 0.97 | ✓ | 0.99/0.77 | high |
| spa | no ser capaz de | circu | NEG>POS | 1 | impos | 0.59 | ✗ | 0.97/0.97 | low |
| spa | No tener por qué | circu | NEG>NEC | 1 | notNec | 0.91 | ✓ | 0.99/0.52 | high |
| spa | No tener que | deont | NEG>NEC | 1 | notNec | 0.92 | ✓ | 0.97/0.83 | high |
| spa | No tener que | teleo | NEG>NEC | 1 | notNec | 0.81 | ✓ | 0.97/0.89 | high |
| tur | [CLAUSE] gerek yok | deont | NEG>NEC | 1 | notNec | 0.89 | ✓ | 0.96/0.81 | high |
| tur | [CLAUSE] gerek yok | teleo | NEG>NEC | 1 | notNec | 0.62 | ✓ | 0.92/0.77 | high |
| tur | clause + gerek değil | epist | NEG>NEC | 1 | notNec | 0.76 | ✓ | 0.97/0.88 | low |
| tur | clause + lazım değil | deont | NEG>NEC | 1 | notNec | 0.85 | ✓ | 0.92/0.60 | high |
| tur | clause + lazım değil | epist | NEG>NEC | 1 | notNec | 0.71 | ✓ | 0.97/0.94 | low |
| tur | clause + lazım değil | teleo | NEG>NEC | 1 | notNec | 0.56 | ✓ | 0.88/0.78 | high |
| tur | clause + mümkün değil | circu | NEG>POS | 1 | impos | 0.52 | ✗ | 0.91/0.88 | high |
| tur | clause + mümkün değil | deont | NEG>POS | 0 | notNec | 0.54 | ✓ | 0.86/0.82 | high |
| tur | clause + mümkün değil | epist | NEG>POS | 1 | impos | 0.16 | ✓ | 0.96/0.97 | high |
| tur | şart değil | epist | NEG>NEC | 1 | notNec | 0.82 | ✓ | 0.98/0.94 | high |
| yue | m dou | circu | NEG>POS | 1 | impos | 0.64 | ✗ | 0.96/0.70 | high |
| yue | mou dak | circu | NEG>POS | 1 | impos | 0.77 | ✗ | 0.96/0.59 | high |
| yue | m hoji | circu | NEG>POS | 1 | impos | 0.72 | ✗ | 0.97/0.79 | high |
| yue | m hoji | deont | NEG>POS | 1 | impos | 0.40 | ✓ | 0.90/0.89 | high |
| yue | m hoji | teleo | NEG>POS | 1 | impos | 0.37 | ✓ | 0.78/0.93 | high |
| yue | jau honang m | epist | POS>NEG | 1 | notNec | 0.97 | ✓ | 0.99/0.64 | high |
| yue | mou honang | epist | NEG>POS | 1 | impos | 0.54 | ✗ | 0.99/0.98 | high |
| yue | m jatding | circu | NEG>NEC | 1 | notNec | 0.89 | ✓ | 0.98/0.30 | low |
| yue | m jatding | teleo | NEG>NEC | 1 | notNec | 0.65 | ✓ | 0.93/0.73 | low |
| yue | m jatding jiu | teleo | NEG>NEC | 1 | notNec | 0.87 | ✓ | 0.97/0.55 | high |


## Qwen/Qwen3-4B

91 items. Mean probability on the two answer labels: 0.99. Mean probability of choosing the first-listed option (0.50 = no position bias): 0.41.

### Forced choice: does the model prefer the reading the dataset accepts?

Baseline = always read negation above the modal (notNec for necessity modals, impos for possibility modals).

| subset | model agrees | baseline agrees |
|---|---|---|
| all | 78/91 = 86% [77–91] | 68/91 = 75% [65–83] |
| judgment 1 (reading accepted) | 74/83 = 89% [81–94] | 65/83 = 78% [68–86] |
| judgment 0 (reading rejected; target = other reading) | 4/8 = 50% [22–78] | 3/8 = 38% [14–69] |
| sentence confidence high | 71/80 = 89% [80–94] | 58/80 = 72% [62–81] |
| scope NEG>POS, judgment 1 | 33/35 = 94% [81–98] | 35/35 = 100% [90–100] |
| scope NEG>NEC, judgment 1 | 28/30 = 93% [79–98] | 30/30 = 100% [89–100] |
| scope POS>NEG, judgment 1 | 10/11 = 91% [62–98] | 0/11 = 0% [0–26] |
| scope NEC>NEG, judgment 1 | 3/7 = 43% [16–75] | 0/7 = 0% [0–35] |
| flavor deontic | 18/23 = 78% [58–90] | 18/23 = 78% [58–90] |
| flavor circumstantial | 18/21 = 86% [65–95] | 17/21 = 81% [60–92] |
| flavor teleological | 21/22 = 95% [78–99] | 20/22 = 91% [72–97] |
| flavor epistemic | 21/25 = 84% [65–94] | 13/25 = 52% [33–70] |


By language:

| language | model agrees | baseline agrees |
|---|---|---|
| ell | 4/4 = 100% [51–100] | 3/4 = 75% [30–95] |
| heb | 8/8 = 100% [68–100] | 8/8 = 100% [68–100] |
| jpn | 8/10 = 80% [49–94] | 6/10 = 60% [31–83] |
| nld | 7/12 = 58% [32–81] | 8/12 = 67% [39–86] |
| pes | 9/11 = 82% [52–95] | 8/11 = 73% [43–90] |
| rus | 12/15 = 80% [55–93] | 8/15 = 53% [30–75] |
| spa | 11/11 = 100% [74–100] | 9/11 = 82% [52–95] |
| tur | 9/10 = 90% [60–98] | 9/10 = 90% [60–98] |
| yue | 10/10 = 100% [72–100] | 9/10 = 90% [60–98] |


The two forced-choice wordings pick the same reading on 84/91 items.

### Yes/no: can the sentence have the tested reading?

Mean P(yes) for the tested reading: 0.94 when the dataset accepts it (n=83), 0.77 when it rejects it (n=8). Agreement at 0.5: 79/91 = 87% [78–92].

Accepted readings get a higher P(yes) than the competing reading on 75/83 = 90% [82–95] of judgment-1 items.

### Items

| lang | form | flavor | scope | judg. | target | P(notNec) | fc | yes notNec/impos | sent. |
|---|---|---|---|---|---|---|---|---|---|
| ell | den xriazete | deont | NEG>NEC | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | high |
| ell | den mpori | deont | NEG>POS | 1 | impos | 0.50 | ✓ | 0.00/0.31 | high |
| ell | mpori ... min | circu | POS>NEG | 1 | notNec | 0.75 | ✓ | 1.00/1.00 | high |
| ell | den prepi | deont | NEG>NEC | 1 | notNec | 0.72 | ✓ | 0.45/0.56 | high |
| heb | lo-batuakh | circu | NEG>NEC | 1 | notNec | 0.75 | ✓ | 1.00/1.00 | low |
| heb | lo-batuakh | epist | NEG>NEC | 1 | notNec | 1.00 | ✓ | 1.00/0.06 | high |
| heb | lo khayav | deont | NEG>NEC | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | high |
| heb | lo tsarikh | deont | NEG>NEC | 1 | notNec | 0.75 | ✓ | 0.99/0.19 | high |
| heb | lo-tsarikh | teleo | NEG>NEC | 1 | notNec | 1.00 | ✓ | 1.00/0.58 | high |
| heb | lo yakhol | epist | NEG>POS | 1 | impos | 0.00 | ✓ | 0.02/1.00 | high |
| heb | lo-yakhol | circu | NEG>POS | 1 | impos | 0.01 | ✓ | 1.00/1.00 | high |
| heb | lo-yakhol | teleo | NEG>POS | 1 | impos | 0.25 | ✓ | 0.99/1.00 | high |
| jpn | beki + negation | deont | NEC>NEG | 1 | impos | 0.50 | ✗ | 0.91/0.00 | high |
| jpn | (ar)e + negation | circu | NEG>POS | 1 | impos | 0.24 | ✓ | 0.94/1.00 | high |
| jpn | (ar)e + negation | teleo | NEG>POS | 1 | impos | 0.25 | ✓ | 1.00/1.00 | high |
| jpn | hazu-(ga) + negation | epist | NEC>NEG | 1 | impos | 0.00 | ✓ | 0.00/1.00 | high |
| jpn | koto-ga deki + negation | circu | NEG>POS | 1 | impos | 0.00 | ✓ | 0.63/1.00 | high |
| jpn | koto-ga deki + negation | deont | NEG>POS | 1 | impos | 0.50 | ✗ | 0.00/0.00 | high |
| jpn | koto-ga dekiru + negation | teleo | NEG>POS | 1 | impos | 0.25 | ✓ | 0.58/1.00 | high |
| jpn | nichigainai + negation | epist | NEG>NEC | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | low |
| jpn | negation + temo ii | deont | POS>NEG | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | high |
| jpn | negation + temo ii | teleo | POS>NEG | 1 | notNec | 1.00 | ✓ | 1.00/0.03 | high |
| nld | kan/kunnen niet | epist | POS>NEG | 0 | impos | 0.49 | ✓ | 0.50/1.00 | high |
| nld | kun/kunnen niet | circu | NEG>POS | 1 | impos | 0.00 | ✓ | 0.51/1.00 | high |
| nld | mag niet | deont | NEG>POS | 1 | impos | 0.00 | ✓ | 0.00/1.00 | high |
| nld | mag niet | teleo | NEG>POS | 1 | impos | 0.27 | ✓ | 1.00/1.00 | high |
| nld | misschien niet | epist | POS>NEG | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | high |
| nld | moet niet | deont | NEG>NEC | 1 | notNec | 0.25 | ✗ | 0.04/1.00 | high |
| nld | moet niet | epist | NEG>NEC | 0 | impos | 0.75 | ✗ | 1.00/1.00 | low |
| nld | moet niet | teleo | NEG>NEC | 1 | notNec | 0.75 | ✓ | 1.00/1.00 | high |
| nld | zai niet | epist | NEC>NEG | 1 | impos | 0.74 | ✗ | 0.50/1.00 | high |
| nld | zou/zouden niet... kunnen | circu | NEG>POS | 1 | impos | 0.00 | ✓ | 0.93/1.00 | high |
| nld | zou/zouden niet... moeten | circu | NEC>NEG | 1 | impos | 0.51 | ✗ | 1.00/1.00 | high |
| nld | zou niet ... moeten kunnen | circu | NEG>POS | 1 | impos | 0.50 | ✗ | 1.00/1.00 | low |
| pes | ne-...-shav- | deont | NEG>POS | 1 | impos | 0.00 | ✓ | 0.63/1.00 | high |
| pes | ne-....-shav- | teleo | NEG>POS | 1 | impos | 0.13 | ✓ | 0.50/1.00 | high |
| pes | ne- ... -tavan- | epist | POS>NEG | 1 | notNec | 0.00 | ✗ | 1.00/1.00 | high |
| pes | ne-...-tavan- | circu | NEG>POS | 1 | impos | 0.00 | ✓ | 0.84/1.00 | high |
| pes | ne-...-tavan- | teleo | NEG>POS | 1 | impos | 0.00 | ✓ | 0.51/1.00 | high |
| pes | hatman na-bayad/ na-bayad hatman | deont | NEG>NEC | 1 | notNec | 0.50 | ✗ | 1.00/0.94 | low |
| pes | na-bayad | circu | NEC>NEG | 0 | notNec | 0.51 | ✓ | 1.00/1.00 | high |
| pes | na-bayad | deont | NEC>NEG | 1 | impos | 0.00 | ✓ | 0.98/1.00 | high |
| pes | na-bayad | teleo | NEG>NEC | 1 | notNec | 0.60 | ✓ | 1.00/1.00 | high |
| pes | emkan na- | epist | NEG>POS | 1 | impos | 0.00 | ✓ | 0.90/1.00 | high |
| pes | shayad ... na- | epist | POS>NEG | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | high |
| rus | ne dolžen | circu | NEC>NEG | 1 | impos | 1.00 | ✗ | 1.00/1.00 | high |
| rus | ne dolžen | epist | NEC>NEG | 0 | notNec | 0.46 | ✗ | 0.50/1.00 | low |
| rus | ne dolžen | teleo | NEG>NEC | 0 | impos | 1.00 | ✗ | 1.00/1.00 | high |
| rus | ne dolzno | epist | NEG>NEC | 0 | impos | 0.00 | ✓ | 1.00/1.00 | high |
| rus | možet ne | circu | POS>NEG | 1 | notNec | 1.00 | ✓ | 1.00/0.98 | high |
| rus | možet ne | epist | POS>NEG | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | high |
| rus | ne možet | deont | NEG>POS | 1 | impos | 0.00 | ✓ | 0.00/1.00 | high |
| rus | ne možet | epist | NEG>POS | 1 | impos | 0.00 | ✓ | 0.37/1.00 | high |
| rus | ne možet | teleo | NEG>POS | 1 | impos | 0.00 | ✓ | 1.00/1.00 | high |
| rus | ne nado | deont | NEG>NEC | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | high |
| rus | ne nužno | deont | NEG>NEC | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | high |
| rus | ne nužno | teleo | NEG>NEC | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | high |
| rus | ne objazatel’no | teleo | NEG>NEC | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | high |
| rus | vozmožno net | epist | POS>NEG | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | high |
| rus | vozmožno net | epist | NEG>POS | 0 | notNec | 1.00 | ✓ | 1.00/0.00 | high |
| spa | no deber | deont | NEC>NEG | 1 | impos | 0.02 | ✓ | 0.00/1.00 | high |
| spa | no necesitar | teleo | NEG>NEC | 1 | notNec | 1.00 | ✓ | 1.00/0.15 | high |
| spa | No poder | circu | NEG>POS | 1 | impos | 0.00 | ✓ | 0.57/1.00 | high |
| spa | No poder | deont | NEG>POS | 1 | impos | 0.00 | ✓ | 0.00/1.00 | high |
| spa | No poder | epist | NEG>POS | 1 | impos | 0.21 | ✓ | 0.99/1.00 | high |
| spa | No poder | teleo | NEG>POS | 1 | impos | 0.00 | ✓ | 1.00/1.00 | high |
| spa | [Puede que no + [...]] | epist | POS>NEG | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | high |
| spa | no ser capaz de | circu | NEG>POS | 1 | impos | 0.00 | ✓ | 0.12/1.00 | low |
| spa | No tener por qué | circu | NEG>NEC | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | high |
| spa | No tener que | deont | NEG>NEC | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | high |
| spa | No tener que | teleo | NEG>NEC | 1 | notNec | 1.00 | ✓ | 1.00/0.26 | high |
| tur | [CLAUSE] gerek yok | deont | NEG>NEC | 1 | notNec | 0.97 | ✓ | 0.76/0.00 | high |
| tur | [CLAUSE] gerek yok | teleo | NEG>NEC | 1 | notNec | 1.00 | ✓ | 1.00/0.49 | high |
| tur | clause + gerek değil | epist | NEG>NEC | 1 | notNec | 0.75 | ✓ | 1.00/0.52 | low |
| tur | clause + lazım değil | deont | NEG>NEC | 1 | notNec | 0.75 | ✓ | 0.49/0.00 | high |
| tur | clause + lazım değil | epist | NEG>NEC | 1 | notNec | 0.75 | ✓ | 1.00/1.00 | low |
| tur | clause + lazım değil | teleo | NEG>NEC | 1 | notNec | 1.00 | ✓ | 1.00/0.40 | high |
| tur | clause + mümkün değil | circu | NEG>POS | 1 | impos | 0.00 | ✓ | 0.05/1.00 | high |
| tur | clause + mümkün değil | deont | NEG>POS | 0 | notNec | 0.47 | ✗ | 0.00/0.63 | high |
| tur | clause + mümkün değil | epist | NEG>POS | 1 | impos | 0.44 | ✓ | 0.54/1.00 | high |
| tur | şart değil | epist | NEG>NEC | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | high |
| yue | m dou | circu | NEG>POS | 1 | impos | 0.00 | ✓ | 0.51/1.00 | high |
| yue | mou dak | circu | NEG>POS | 1 | impos | 0.48 | ✓ | 0.90/1.00 | high |
| yue | m hoji | circu | NEG>POS | 1 | impos | 0.00 | ✓ | 0.97/1.00 | high |
| yue | m hoji | deont | NEG>POS | 1 | impos | 0.00 | ✓ | 0.00/1.00 | high |
| yue | m hoji | teleo | NEG>POS | 1 | impos | 0.20 | ✓ | 1.00/1.00 | high |
| yue | jau honang m | epist | POS>NEG | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | high |
| yue | mou honang | epist | NEG>POS | 1 | impos | 0.00 | ✓ | 0.20/1.00 | high |
| yue | m jatding | circu | NEG>NEC | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | low |
| yue | m jatding | teleo | NEG>NEC | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | low |
| yue | m jatding jiu | teleo | NEG>NEC | 1 | notNec | 1.00 | ✓ | 1.00/0.00 | high |
