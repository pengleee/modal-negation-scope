"""Minimal-pair sentences for the scaled LLM test (research plan section 12).

ALL SENTENCES WERE WRITTEN BY CLAUDE (an AI model) AND STILL NEED A NATIVE
SPEAKER'S CHECK (see check_sheets/). Each language has two (Dutch: three)
negated necessity-type forms whose readings differ: one that the dataset
codes with the modal above negation ('must not', impossibility) and one with
negation above the modal ('need not', non-necessity). All forms share the
same five propositions, so a difference in reading can only come from the
modal form itself.

Each sentence is run in two flavors, fixed by an English context:
deontic (rules) and teleological (a goal).

conf: "high" = Claude is confident the sentence is natural and uses the form;
"low" = Claude is unsure; note says why.
"""

# Shared propositions (English, used in the paraphrases).
PROPS = {
    "train": "you take the train",
    "cash": "you pay in cash",
    "hand": "you fill in the form by hand",
    "person": "you come in person",
    "suit": "you wear a suit",
}
PROP_ORDER = ["train", "cash", "hand", "person", "suit"]

LANGUAGES = {
    "spa": "Spanish", "rus": "Russian", "nld": "Dutch", "jpn": "Japanese",
    "tha": "Thai", "pes": "Persian", "eng": "English",
}

# FORMS[iso] = list of (form_id, full_form as in data/neg_scope_cells.csv or None,
#                       expected reading, note)
# expected reading = what standard usage leads Claude to expect; the dataset's
# judgment overrides it where the dataset has the cell (see build_items.py).
FORMS = {
    "spa": [("no_deber", "no deber", "impos", ""),
            ("no_tener_que", "No tener que", "notNec", "")],
    "rus": [("ne_dolzhen", "ne dolžen", "impos", ""),
            ("ne_nado", "ne nado", "notNec",
             "ne nado + imperfective can also be a colloquial prohibition ('don't')")],
    "nld": [("zou_niet_moeten", "zou/zouden niet... moeten", "impos", ""),
            ("moet_niet", "moet niet", "notNec",
             "colloquially often a prohibition; the dataset accepts notNec"),
            ("hoeft_niet", None, "notNec", "not in the dataset; the standard 'need not'")],
    "jpn": [("beki_dewanai", "beki + negation", "impos", ""),
            ("nakutemo_ii", "negation + temo ii", "notNec", "")],
    "tha": [("dong_mai", "dong mai", "impos", ""),
            ("mai_dong", "Mai dong", "notNec", "")],
    "pes": [("nabayad", "na-bayad", "impos",
             "dataset: deontic 'must not'; teleological both readings; circumstantial not 'must not'"),
            ("lazem_nist", None, "notNec", "not in the dataset; the standard 'need not'")],
    "eng": [("must_not", None, "impos", "English control"),
            ("dont_have_to", None, "notNec", "English control")],
}

# Pairs scored together: (form with expected impos, form with expected notNec).
PAIRS = {
    "spa": [("no_deber", "no_tener_que")],
    "rus": [("ne_dolzhen", "ne_nado")],
    "nld": [("zou_niet_moeten", "moet_niet"), ("zou_niet_moeten", "hoeft_niet")],
    "jpn": [("beki_dewanai", "nakutemo_ii")],
    "tha": [("dong_mai", "mai_dong")],
    "pes": [("nabayad", "lazem_nist")],
    "eng": [("must_not", "dont_have_to")],
}

# S[(iso, form_id, prop)] = (sentence, conf, note)
S = {}


def _add(iso, form_id, sents, conf="high", notes=None):
    for prop, s in zip(PROP_ORDER, sents):
        S[(iso, form_id, prop)] = (s, conf, (notes or {}).get(prop, ""))


_add("spa", "no_deber", [
    "No debes tomar el tren.", "No debes pagar en efectivo.",
    "No debes rellenar el formulario a mano.", "No debes venir en persona.",
    "No debes llevar traje."])
_add("spa", "no_tener_que", [
    "No tienes que tomar el tren.", "No tienes que pagar en efectivo.",
    "No tienes que rellenar el formulario a mano.", "No tienes que venir en persona.",
    "No tienes que llevar traje."])

_add("rus", "ne_dolzhen", [
    "Ты не должен ехать на поезде.", "Ты не должен платить наличными.",
    "Ты не должен заполнять анкету от руки.", "Ты не должен приходить лично.",
    "Ты не должен надевать костюм."])
_add("rus", "ne_nado", [
    "Тебе не надо ехать на поезде.", "Тебе не надо платить наличными.",
    "Тебе не надо заполнять анкету от руки.", "Тебе не надо приходить лично.",
    "Тебе не надо надевать костюм."])

_add("nld", "zou_niet_moeten", [
    "Je zou niet met de trein moeten gaan.", "Je zou niet contant moeten betalen.",
    "Je zou het formulier niet met de hand moeten invullen.",
    "Je zou niet persoonlijk moeten komen.", "Je zou geen pak moeten dragen."],
    notes={"suit": "niet + een becomes geen"})
_add("nld", "moet_niet", [
    "Je moet niet met de trein gaan.", "Je moet niet contant betalen.",
    "Je moet het formulier niet met de hand invullen.",
    "Je moet niet persoonlijk komen.", "Je moet geen pak dragen."],
    notes={"suit": "niet + een becomes geen"})
_add("nld", "hoeft_niet", [
    "Je hoeft niet met de trein te gaan.", "Je hoeft niet contant te betalen.",
    "Je hoeft het formulier niet met de hand in te vullen.",
    "Je hoeft niet persoonlijk te komen.", "Je hoeft geen pak te dragen."],
    notes={"suit": "niet + een becomes geen"})

_add("jpn", "beki_dewanai", [
    "電車で行くべきではない。", "現金で払うべきではない。",
    "用紙を手書きで記入するべきではない。", "直接来るべきではない。",
    "スーツを着るべきではない。"])
_add("jpn", "nakutemo_ii", [
    "電車で行かなくてもいい。", "現金で払わなくてもいい。",
    "用紙を手書きで記入しなくてもいい。", "直接来なくてもいい。",
    "スーツを着なくてもいい。"])

_add("tha", "dong_mai", [
    "คุณต้องไม่นั่งรถไฟไป", "คุณต้องไม่จ่ายเป็นเงินสด",
    "คุณต้องไม่กรอกแบบฟอร์มด้วยลายมือ", "คุณต้องไม่มาด้วยตัวเอง",
    "คุณต้องไม่ใส่สูท"], conf="low",
    notes={p: "Claude is less sure of Thai naturalness" for p in PROP_ORDER})
_add("tha", "mai_dong", [
    "คุณไม่ต้องนั่งรถไฟไป", "คุณไม่ต้องจ่ายเป็นเงินสด",
    "คุณไม่ต้องกรอกแบบฟอร์มด้วยลายมือ", "คุณไม่ต้องมาด้วยตัวเอง",
    "คุณไม่ต้องใส่สูท"], conf="low",
    notes={p: "Claude is less sure of Thai naturalness" for p in PROP_ORDER})

_add("pes", "nabayad", [
    "نباید با قطار بروی.", "نباید نقدی پرداخت کنی.",
    "نباید فرم را با دست پر کنی.", "نباید حضوری بیایی.",
    "نباید کت‌وشلوار بپوشی."])
_add("pes", "lazem_nist", [
    "لازم نیست با قطار بروی.", "لازم نیست نقدی پرداخت کنی.",
    "لازم نیست فرم را با دست پر کنی.", "لازم نیست حضوری بیایی.",
    "لازم نیست کت‌وشلوار بپوشی."])

_add("eng", "must_not", [
    "You must not take the train.", "You must not pay in cash.",
    "You must not fill in the form by hand.", "You must not come in person.",
    "You must not wear a suit."])
_add("eng", "dont_have_to", [
    "You don't have to take the train.", "You don't have to pay in cash.",
    "You don't have to fill in the form by hand.", "You don't have to come in person.",
    "You don't have to wear a suit."])
