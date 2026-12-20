"""Test sentences for the LLM pilot.

ALL SENTENCES BELOW WERE WRITTEN BY CLAUDE (an AI model), NOT taken from the
Uegaki et al. dataset and NOT checked by native speakers. The dataset release
in linglib only keeps example IDs (e.g. cmn-modal-evid1), not the sentences.

Each sentence instantiates one negated form (`full_form` in
data/neg_scope_cells.csv). Non-epistemic flavors (deontic, circumstantial,
teleological) share one sentence per form, with the flavor fixed by the
English context in prompts.py; epistemic cells have their own sentence.

Shared propositions:
  NONEPI: "you take the train" (a trip to the airport)
  EPI:    "Ana is at home right now"

conf: "high" = Claude is confident the sentence is natural and uses the
form; "low" = the form is hard to place in a natural sentence, or Claude is
unsure of naturalness. Low-confidence items are flagged in the analysis.
"""

NONEPI_P = "you take the train"
EPI_P = "Ana is at home right now"

# key: (iso, full_form, "nonepi" | "epi") -> (sentence, conf, note)
SENTENCES = {
    # Greek
    ("ell", "den xriazete", "nonepi"): ("Δεν χρειάζεται να πάρεις το τρένο.", "high", ""),
    ("ell", "den mpori", "nonepi"): ("Δεν μπορείς να πάρεις το τρένο.", "high", ""),
    ("ell", "mpori ... min", "nonepi"): ("Μπορείς να μην πάρεις το τρένο.", "high", ""),
    ("ell", "den prepi", "nonepi"): ("Δεν πρέπει να πάρεις το τρένο.", "high",
        "In standard Greek usually read as 'must not'; dataset accepts notNec for deontic."),
    # Hebrew
    ("heb", "lo-batuakh", "nonepi"): ("לא בטוח שתיסע ברכבת.", "low", "batuakh 'sure'; circumstantial use is a stretch."),
    ("heb", "lo-batuakh", "epi"): ("לא בטוח שאנה בבית עכשיו.", "high", ""),
    ("heb", "lo khayav", "nonepi"): ("אתה לא חייב לנסוע ברכבת.", "high", ""),
    ("heb", "lo tsarikh", "nonepi"): ("אתה לא צריך לנסוע ברכבת.", "high", ""),
    ("heb", "lo-tsarikh", "nonepi"): ("אתה לא צריך לנסוע ברכבת.", "high", "same sentence as 'lo tsarikh'"),
    ("heb", "lo yakhol", "epi"): ("אנה לא יכולה להיות בבית עכשיו.", "high", ""),
    ("heb", "lo-yakhol", "nonepi"): ("אתה לא יכול לנסוע ברכבת.", "high", ""),
    # Japanese
    ("jpn", "beki + negation", "nonepi"): ("電車で行くべきではない。", "high", ""),
    ("jpn", "(ar)e + negation", "nonepi"): ("電車で行けない。", "high", "potential -e- + nai"),
    ("jpn", "hazu-(ga) + negation", "epi"): ("アナが今家にいるはずがない。", "high", ""),
    ("jpn", "koto-ga deki + negation", "nonepi"): ("電車で行くことができない。", "high", ""),
    ("jpn", "koto-ga dekiru + negation", "nonepi"): ("電車で行くことができない。", "high", "same sentence as 'koto-ga deki'"),
    ("jpn", "nichigainai + negation", "epi"): ("アナが今家にいるに違いないわけではない。", "low",
        "Negating ni chigai nai is awkward; the dataset's exact construction is unknown."),
    ("jpn", "negation + temo ii", "nonepi"): ("電車で行かなくてもいい。", "high", ""),
    # Dutch
    ("nld", "kan/kunnen niet", "epi"): ("Ana kan nu niet thuis zijn.", "high", ""),
    ("nld", "kun/kunnen niet", "nonepi"): ("Je kunt niet met de trein gaan.", "high", ""),
    ("nld", "mag niet", "nonepi"): ("Je mag niet met de trein gaan.", "high", ""),
    ("nld", "misschien niet", "epi"): ("Ana is nu misschien niet thuis.", "high", ""),
    ("nld", "moet niet", "nonepi"): ("Je moet niet met de trein gaan.", "high", "colloquially ambiguous"),
    ("nld", "moet niet", "epi"): ("Ana moet nu niet thuis zijn.", "low", "odd as an epistemic statement"),
    ("nld", "zai niet", "epi"): ("Ana zal nu niet thuis zijn.", "high", "dataset spells 'zal' as 'zai'"),
    ("nld", "zou/zouden niet... kunnen", "nonepi"): ("Je zou niet met de trein kunnen gaan.", "high", ""),
    ("nld", "zou/zouden niet... moeten", "nonepi"): ("Je zou niet met de trein moeten gaan.", "high", ""),
    ("nld", "zou niet ... moeten kunnen", "nonepi"): ("Je zou niet met de trein moeten kunnen gaan.", "low", "stacked modals, unusual"),
    # Persian
    ("pes", "ne-...-shav-", "nonepi"): ("نمی‌شود با قطار رفت.", "high", "impersonal"),
    ("pes", "ne-....-shav-", "nonepi"): ("نمی‌شود با قطار رفت.", "high", "same sentence as 'ne-...-shav-'"),
    ("pes", "ne- ... -tavan-", "epi"): ("آنا نمی‌تواند الان خانه باشد.", "high", ""),
    ("pes", "ne-...-tavan-", "nonepi"): ("نمی‌توانی با قطار بروی.", "high", ""),
    ("pes", "hatman na-bayad/ na-bayad hatman", "nonepi"): ("حتماً نباید با قطار بروی.", "low",
        "dataset note: hatman 'definitely' cannot be omitted for this reading"),
    ("pes", "na-bayad", "nonepi"): ("نباید با قطار بروی.", "high", ""),
    ("pes", "emkan na-", "epi"): ("امکان ندارد آنا الان خانه باشد.", "high", ""),
    ("pes", "shayad ... na-", "epi"): ("شاید آنا الان خانه نباشد.", "high", ""),
    # Russian
    ("rus", "ne dolžen", "nonepi"): ("Ты не должен ехать на поезде.", "high", ""),
    ("rus", "ne dolžen", "epi"): ("Анна не должна быть сейчас дома.", "low", "epistemic use is marginal"),
    ("rus", "ne dolzno", "epi"): ("Анны сейчас не должно быть дома.", "high", ""),
    ("rus", "možet ne", "nonepi"): ("Ты можешь не ехать на поезде.", "high", ""),
    ("rus", "možet ne", "epi"): ("Анны сейчас может не быть дома.", "high", ""),
    ("rus", "ne možet", "nonepi"): ("Ты не можешь ехать на поезде.", "high", ""),
    ("rus", "ne možet", "epi"): ("Анна не может быть сейчас дома.", "high", ""),
    ("rus", "ne nado", "nonepi"): ("Тебе не надо ехать на поезде.", "high", ""),
    ("rus", "ne nužno", "nonepi"): ("Тебе не нужно ехать на поезде.", "high", ""),
    ("rus", "ne objazatel’no", "nonepi"): ("Тебе не обязательно ехать на поезде.", "high", ""),
    ("rus", "vozmožno net", "epi"): ("Возможно, Анны сейчас нет дома.", "high", ""),
    # Spanish
    ("spa", "no deber", "nonepi"): ("No debes tomar el tren.", "high", ""),
    ("spa", "no necesitar", "nonepi"): ("No necesitas tomar el tren.", "high", ""),
    ("spa", "No poder", "nonepi"): ("No puedes tomar el tren.", "high", ""),
    ("spa", "No poder", "epi"): ("Ana no puede estar en casa ahora.", "high", ""),
    ("spa", "[Puede que no + [...]]", "epi"): ("Puede que Ana no esté en casa ahora.", "high", ""),
    ("spa", "no ser capaz de", "nonepi"): ("No eres capaz de tomar el tren.", "low", "ability with 'take the train' is a little odd"),
    ("spa", "No tener por qué", "nonepi"): ("No tienes por qué tomar el tren.", "high", ""),
    ("spa", "No tener que", "nonepi"): ("No tienes que tomar el tren.", "high", ""),
    # Turkish
    ("tur", "[CLAUSE] gerek yok", "nonepi"): ("Trene binmene gerek yok.", "high", ""),
    ("tur", "clause + gerek değil", "epi"): ("Ana'nın şu an evde olması gerek değil.", "low", "unusual epistemically"),
    ("tur", "clause + lazım değil", "nonepi"): ("Trene binmen lazım değil.", "high", ""),
    ("tur", "clause + lazım değil", "epi"): ("Ana'nın şu an evde olması lazım değil.", "low", "unusual epistemically"),
    ("tur", "clause + mümkün değil", "nonepi"): ("Trene binmen mümkün değil.", "high", ""),
    ("tur", "clause + mümkün değil", "epi"): ("Ana'nın şu an evde olması mümkün değil.", "high", ""),
    ("tur", "şart değil", "epi"): ("Ana'nın şu an evde olması şart değil.", "high", ""),
    # Cantonese
    ("yue", "m dou", "nonepi"): ("你搭唔到火車。", "high", "V-m-dou"),
    ("yue", "mou dak", "nonepi"): ("你冇得搭火車。", "high", ""),
    ("yue", "m hoji", "nonepi"): ("你唔可以搭火車。", "high", ""),
    ("yue", "jau honang m", "epi"): ("Ana 有可能唔喺屋企。", "high", ""),
    ("yue", "mou honang", "epi"): ("Ana 冇可能喺屋企。", "high", ""),
    ("yue", "m jatding", "nonepi"): ("你唔一定搭火車。", "low", "without 要 reads more like a prediction"),
    ("yue", "m jatding jiu", "nonepi"): ("你唔一定要搭火車。", "high", ""),
}

# Cells deliberately left out of the pilot, with reasons.
EXCLUDED = {
    ("rus", "ne mozno"): "non-standard in Russian (standard is нельзя); no natural sentence",
    ("nld", "moet niet", "notWeakNec"): "weak-necessity reading does not fit the notNec/impos contrast",
}
