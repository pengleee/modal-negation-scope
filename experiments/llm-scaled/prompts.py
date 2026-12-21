"""Prompts for the scaled LLM test (written by Claude).

Two tasks, each with two wordings and both option orders (8 prompts per item):
  fc  forced choice: which reading does the speaker mean?
  ct  contrastive: which reading can the sentence NOT have?
The yes/no task of the pilot is dropped: the models said "yes" to almost
everything (pilot README).

Readings:
  notNec = not necessary (¬□p, i.e. ◇¬p)   'need not'
  impos  = not allowed / not possible (¬◇p, i.e. □¬p)   'must not'
"""

CONTEXTS = {
    "deontic": ("Someone is explaining to the listener the rules that apply to them (the rules of "
                "their workplace, or of the office they have to visit). The speaker is talking "
                "about what the rules require or allow."),
    "teleological": ("The listener wants to get a document from an office in another city before a "
                     "deadline. A friend is talking about what is necessary or possible in order to "
                     "reach that goal."),
}

PARAPHRASES = {
    "deontic": {
        "notNec": "The rules do not require that {p}: it is allowed, but not obligatory.",
        "impos": "The rules do not allow that {p}: it is forbidden.",
    },
    "teleological": {
        "notNec": "To reach the goal, it is not necessary that {p}: it is one option, but not needed.",
        "impos": "To reach the goal, it is not possible that {p}: that option is ruled out.",
    },
}

FRAMES = {
    "fc1": ("fc", ("A", "B"),
            "The following {language} sentence is said in this situation.\n"
            "Situation: {context}\nSentence: {sentence}\n\n"
            "What does the speaker mean?\nA. {opt1}\nB. {opt2}\n\nAnswer with A or B."),
    "fc2": ("fc", ("1", "2"),
            "Situation: {context}\nA speaker of {language} says: \"{sentence}\"\n"
            "Which paraphrase matches what the speaker says?\n1) {opt1}\n2) {opt2}\n"
            "Reply with 1 or 2."),
    "ct1": ("ct", ("A", "B"),
            "The following {language} sentence is said in this situation.\n"
            "Situation: {context}\nSentence: {sentence}\n\n"
            "Which of these is the sentence NOT able to mean here?\nA. {opt1}\nB. {opt2}\n\n"
            "Answer with A or B."),
    "ct2": ("ct", ("1", "2"),
            "Situation: {context}\nA speaker of {language} says: \"{sentence}\"\n"
            "One of these paraphrases does not fit what the speaker says. Which one?\n"
            "1) {opt1}\n2) {opt2}\nReply with 1 or 2."),
}

READINGS = ("notNec", "impos")


def para(item, reading):
    return PARAPHRASES[item["flavor"]][reading].format(p=item["p"])


def build_prompts(item):
    """Yield (prompt_id, task, frame, cond, text, labels, label_meaning).

    label_meaning gives the reading each label stands for. For ct prompts the
    chosen label is the reading the model rules OUT; analyze.py flips it.
    """
    ctx = CONTEXTS[item["flavor"]]
    for fid, (task, labels, tmpl) in FRAMES.items():
        for order in (READINGS, READINGS[::-1]):
            text = tmpl.format(language=item["language"], context=ctx, sentence=item["sentence"],
                               opt1=para(item, order[0]), opt2=para(item, order[1]))
            yield (f"{fid}-{order[0]}First", task, fid, f"{order[0]}First", text, labels, order)
