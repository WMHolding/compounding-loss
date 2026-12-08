"""Loss per pass among details that were still intact at the previous pass."""


def hazards(histories):
    """histories: one list of booleans per detail, True while it is intact.

    Entry 0 is the state before any rewrite. A detail leaves the risk set the
    first time it is lost, even if a later rewrite appears to restore it.
    """
    passes = max(len(h) for h in histories) - 1
    table = []
    for n in range(1, passes + 1):
        at_risk = [h for h in histories if len(h) > n and all(h[:n])]
        lost = sum(not h[n] for h in at_risk)
        rate = lost / len(at_risk) if at_risk else None
        table.append({"pass": n, "at_risk": len(at_risk), "lost": lost, "hazard": rate})
    return table
