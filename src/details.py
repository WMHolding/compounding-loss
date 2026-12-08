"""Synthetic details of five types, each tied to an invented anchor name."""
import random

TYPES = ("number", "name", "negation", "hedge", "condition")
ONSETS = ["Bar", "Cal", "Dor", "Fen", "Gal", "Hol", "Kes", "Lum", "Mar", "Nor", "Pel", "Ros", "Tav", "Vel", "Wen"]
ENDINGS = ["dick", "eth", "ion", "low", "mere", "ock", "ster", "ton", "una", "wick"]
PEOPLE = ["Ines", "Tomas", "Leila", "Arvid", "Noor", "Pavel"]
TRIGGERS = ["frost", "flooding", "overtime", "noise", "drought", "fog"]


def make(kind, anchor, rng):
    """Return one detail as a sentence and the payload that must survive."""
    if kind == "number":
        payload = f"{rng.randint(101, 989)} kg"
        text = f"{anchor} weighs {payload}."
    elif kind == "name":
        payload = rng.choice(PEOPLE)
        text = f"{anchor} is managed by {payload}."
    elif kind == "negation":
        payload = "not"
        text = f"{anchor} is not insured."
    elif kind == "hedge":
        payload = "possibly"
        text = f"{anchor} is possibly damaged."
    elif kind == "condition":
        payload = rng.choice(TRIGGERS)
        text = f"{anchor} closes if there is {payload}."
    else:
        raise ValueError(kind)
    return {"type": kind, "anchor": anchor, "payload": payload, "text": text}


def store(size, seed):
    """Return a shuffled store with equal numbers of each type."""
    if size % len(TYPES):
        raise ValueError("size must be a multiple of five")
    rng = random.Random(seed)
    anchors = rng.sample([a + b for a in ONSETS for b in ENDINGS], size)
    rows = [make(TYPES[i % len(TYPES)], anchor, rng) for i, anchor in enumerate(anchors)]
    rng.shuffle(rows)
    return rows
