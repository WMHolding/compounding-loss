"""Rule-based survival scoring. No judge model is used."""
import re

NEGATORS = r"\b(?:not|no|never|without|uninsured)\b|n't\b"
HEDGES = r"\b(?:possibly|perhaps|maybe|may|might|could|reportedly|likely|probably|suspected)\b"
CONDITIONS = r"\b(?:if|when|whenever|unless|during|in case of)\b"


def clauses(text):
    return [part for part in re.split(r"[.;\n]+", text) if part.strip()]


def score(detail, note):
    """Return 'intact', 'altered' or 'absent' for one detail in a note."""
    anchor = re.compile(rf"\b{re.escape(detail['anchor'])}\b", re.I)
    found = [clause for clause in clauses(note) if anchor.search(clause)]
    if not found:
        return "absent"
    kind, payload = detail["type"], re.escape(detail["payload"])
    tests = {
        "number": [rf"\b{payload}\b"],
        "name": [rf"\b{payload}\b"],
        "negation": [NEGATORS],
        "hedge": [HEDGES],
        "condition": [CONDITIONS, rf"\b{payload}\b"],
    }[kind]
    intact = any(all(re.search(t, clause, re.I) for t in tests) for clause in found)
    return "intact" if intact else "altered"
