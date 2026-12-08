# Datasheet: stores.jsonl

- **Contents.** 20 stores of 20 details, with four numbers, names, negations, hedges and conditions in each.
- **Origin.** Fully synthetic, written by `src/make_stores.py` with seeds 0 to 19. Place-like anchor names are assembled from syllables, and any match with a real place is accidental.
- **Fields.** store, then for each detail its type, anchor, payload and text.
- **Intended use.** Measuring which details survive repeated rewriting.
- **Limits.** English only, with one sentence pattern per type. All negations share one wording, as do all hedges. The rule-based scorer may count an unusual paraphrase as a loss, and its error rate has not yet been measured by hand.
- **Licence.** CC BY 4.0.
