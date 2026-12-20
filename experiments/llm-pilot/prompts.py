"""Prompt frames, contexts and paraphrases for the LLM pilot (written by Claude).

Two tasks, each with two wordings ("frames"):
  fc  forced choice between the two readings (which one does the speaker mean?)
      -> preference; both option orders are run to cancel position bias
  yn  yes/no for one reading at a time (can the sentence mean this?)
      -> availability, the format of the Uegaki et al. judgments

The context fixes the modal flavor, the paraphrase fixes the reading:
  notNec = not necessary (¬□p, i.e. ◇¬p)
  impos  = not possible  (¬◇p, i.e. □¬p)
"""

CONTEXTS = {
    "deontic": ("A manager is explaining the company's travel rules to an employee who is "
                "going to the airport for a business trip. The manager is talking about what "
                "the rules require or allow."),
    "circumstantial": ("Someone is going to the airport. A friend is talking about what the "
                       "practical circumstances (the timetable, the luggage, the route) make "
                       "possible or necessary."),
    "teleological": ("Someone wants to reach the airport in time for a flight. A friend is "
                     "talking about what is possible or necessary in order to reach that goal."),
    "epistemic": ("Two friends are reasoning, from the evidence they have, about whether Ana "
                  "is at home right now."),
}

PARAPHRASES = {
    "deontic": {
        "notNec": "It is not required that {p}: it is allowed, but not obligatory.",
        "impos": "It is not allowed that {p}: it is forbidden.",
    },
    "circumstantial": {
        "notNec": "The circumstances do not make it necessary that {p}: it is possible, but not necessary.",
        "impos": "The circumstances make it impossible that {p}.",
    },
    "teleological": {
        "notNec": "To reach the goal, it is not necessary that {p}: it is one option, but not needed.",
        "impos": "To reach the goal, it is not possible that {p}: that option is ruled out.",
    },
    "epistemic": {
        "notNec": "It is not certain that {p}: maybe so, maybe not.",
        "impos": "It is impossible that {p}: certainly not.",
    },
}

FC_FRAMES = {
    "fc1": {
        "labels": ("A", "B"),
        "text": ("The following {language} sentence is said in this situation.\n"
                 "Situation: {context}\n"
                 "Sentence: {sentence}\n\n"
                 "What does the speaker mean?\n"
                 "A. {opt1}\n"
                 "B. {opt2}\n\n"
                 "Answer with A or B."),
    },
    "fc2": {
        "labels": ("1", "2"),
        "text": ("Situation: {context}\n"
                 "A speaker of {language} says: \"{sentence}\"\n"
                 "Which paraphrase matches what the speaker says?\n"
                 "1) {opt1}\n"
                 "2) {opt2}\n"
                 "Reply with 1 or 2."),
    },
}

YN_FRAMES = {
    "yn1": {
        "labels": ("Yes", "No"),
        "text": ("The following {language} sentence is said in this situation.\n"
                 "Situation: {context}\n"
                 "Sentence: {sentence}\n\n"
                 "In this situation, can the sentence mean the following?\n"
                 "\"{para}\"\n\n"
                 "Answer Yes or No."),
    },
    "yn2": {
        "labels": ("Yes", "No"),
        "text": ("Situation: {context}\n"
                 "A speaker of {language} says: \"{sentence}\"\n"
                 "Is it possible to understand this as: \"{para}\"?\n"
                 "Reply Yes or No."),
    },
}

READINGS = ("notNec", "impos")


def para(item, reading):
    return PARAPHRASES[item["flavor"]][reading].format(p=item["p"])


def build_prompts(item):
    """Yield (prompt_id, task, frame, order_or_reading, text, labels, label_meaning)."""
    ctx = CONTEXTS[item["flavor"]]
    for fid, fr in FC_FRAMES.items():
        for order in (READINGS, READINGS[::-1]):
            text = fr["text"].format(language=item["language"], context=ctx,
                                     sentence=item["sentence"],
                                     opt1=para(item, order[0]), opt2=para(item, order[1]))
            yield (f"{fid}-{order[0]}First", "fc", fid, f"{order[0]}First", text,
                   fr["labels"], order)
    for fid, fr in YN_FRAMES.items():
        for reading in READINGS:
            text = fr["text"].format(language=item["language"], context=ctx,
                                     sentence=item["sentence"], para=para(item, reading))
            yield (f"{fid}-{reading}", "yn", fid, reading, text, fr["labels"], ("yes", "no"))
