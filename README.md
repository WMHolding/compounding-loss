# Compounding loss

**Status: early.** No model has been run and there are no results yet.

## Question

When memory size and incoming information are held fixed, does the chance of losing a still-surviving detail rise, stay constant or fall as a memory maintained by a language model is rewritten more times?

## Why it matters

Long-running assistants keep notes by rewriting them. If each rewrite is more damaging than the last, one measured loss rate understates the harm over time. If the rate is constant, a single number is enough to forecast it.

## Prior work

The prediction under test comes from arXiv 2607.08032. The closest designs we found are CompactBench, which reports overall decay at a fixed budget, and FactRot (EMNLP 2026), which follows kinds of detail through repeated rewriting. We found no prior work, as of 2026-12-08, that holds memory size and incoming information fixed and tests, with a control for survivorship, whether the chance of loss per detail rises with the number of rewrites. The [review and search log](docs/literature.md) list what could not be searched.

## Method

Synthetic stores of typed details are rewritten repeatedly by a local model. Each detail is scored by rule as intact, altered or absent, and the loss at each pass is computed among the details that had survived until then. The arms, metrics and pilot gate are in [PREREG.md](PREREG.md).

## Results

No results yet.

## Limitations

The planned models are small and run on a laptop processor, so the study cannot establish how hosted models behave. The published mechanism works through retrieval, which a rolling summary lacks, and a null result would not rule that route out.

## How to reproduce

Python 3.10 or later, with no other dependencies.

```
python src/make_stores.py > data/stores.jsonl
python -m unittest discover -s tests
```

## Licence

Code is under Apache-2.0 and data under CC BY 4.0.
