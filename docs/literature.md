# Does loss compound? Literature stage

Date: 2026-12-08. Figures marked "our arithmetic" or "our reanalysis" are ours, not the cited authors'.

## Decision

**Narrow.** The wide question ("does loss compound in real memory systems, and which details go?") is too close to existing work in two of its three parts. One part remains open.

**Refined question.** When memory size and incoming information are held fixed, does the chance of losing a still-surviving detail rise, stay constant or fall as a language-model-maintained memory is rewritten more times?

## The prediction under test

Source: Colaco and Lahjouji, "What to Keep, What to Forget", https://arxiv.org/abs/2607.08032 (v1, 9 July 2026).

- **Statement (p. 4, Section 2, prediction 4).** Under repeated irreversible summarisation, "end-task error grows super-linearly in the number of compaction events"; a reversible, retrieval-backed memory stays flat.
- **Mechanism (p. 10, Section 7).** Errors accumulate and also reinforce themselves, because a stored mistake biases the retrieval that feeds the next summary.
- **Status given to it (p. 16, Section 13.2).** The authors treat it as the sharpest test in their proposed protocol and say no existing suite can draw the contrast.

Three observations on its standing:

1. **It is not derived from the bound.** Equation 2 (p. 2) is a one-shot Fano lower bound with no term for the number of passes, and the theory section (p. 15) adds none. Data processing gives only that loss cannot decrease. This is our reading.
2. **The authors' own test does not show it.** Section 14.2 (p. 17) uses Qwen2.5-1.5B-Instruct, twelve key-value facts and one document. We read the values below from the vector coordinates of Figure 6 (p. 18). All fit a denominator of 36, presumably 3 trials of 12 facts.

   | Compaction events | 2 | 3 | 4 | 6 | 8 | 12 | 24 |
   |---|---|---|---|---|---|---|---|
   | Irreversible recall (%) | 36.1 | 47.2 | 55.6 | 38.9 | 36.1 | 41.7 | 33.3 |
   | Reversible recall (%) | 97.2 | 97.2 | 94.4 | 97.2 | 94.4 | 94.4 | 94.4 |

   Error is 63.9% at 2 events and 66.7% at 24. The logistic slope of error on events is 0.021 (SE 0.019, z = 1.14), treating facts as independent. The gap between arms is clear; growth with events is not. The design also splits one document into more pieces, so the load per event falls as events rise.
3. **A rival account predicts a different shape.** SSGM (https://arxiv.org/abs/2603.11768) has drift of order T times the per-step error (Theorem 1, p. 9) and hypothesises roughly linear accumulation (H1, p. 10). It reports no experiments. A constant chance of loss gives a third, concave, shape.

**Why the raw curve is the wrong test.** Error is bounded at 100%. With a constant chance of loss h per pass, error is 1 - (1 - h)^n, which is always concave. Plain accumulation can therefore never look super-linear. The claim is testable only as a rising chance of loss per pass (the hazard).

## Closest prior work

| Work | What it did | How it differs from the refined question |
|---|---|---|
| **CompactBench** (software and dataset, no paper; v0.3.0, 16 Nov 2026), https://github.com/compactbench/compactbench | **Closest design.** 48 synthetic sessions, five compactions each (about 32k tokens, then about 8k each time), fixed 1,024-token budget, same questions re-asked each time, scored without a judge. Reports overall decay. | Reports no hazard by pass and no test of growth shape. One entry cohort is large, later ones are small. New material always arrives, so rewriting and displacement are mixed. See the reanalysis below. |
| **FactRot** (EMNLP 2026), https://aclanthology.org/2026.emnlp-main.2472/ | **Closest on kinds of detail.** 1,113 facts, 25 Wikipedia passages, 4 hosted models, 4 rewrite operations, up to 12 hops. Numbers, dates, entities, causes, conditions, negations. Odds ratio 0.743 per hop. Type rankings do not agree across models (Kendall W 0.082 at hop 5). | No memory system, size budget, arriving content or reversible arm. Assumes log-odds linear in hop and does not test for a rising hazard. Logical types use a model judge (kappa 0.516 against humans). |
| **Useful Memories Become Faulty**, https://arxiv.org/abs/2605.12978 | **Closest on cause.** Same trajectories consolidated in one pass or streamed. One pass stays at ceiling; streaming falls to 52.6% by round 10 on 19 ARC-AGI problems. | Outcome is task accuracy from procedural lessons. No survival of individual details and no growth-shape test. |
| **Context Compaction Theory**, https://arxiv.org/abs/2608.01326 | Formal model of a single compaction. | Lists growth of error with the number of compactions as an open problem, which is direct evidence of the gap. |
| **The Compaction Cliff** (CIKM 2026), https://arxiv.org/abs/2608.22752 | Safety-rule recall 0.53 after one round and 0.10 after five. | Each round halves the text, so passes and compression cannot be separated. Loss is 47% in round 1, then about 34% per round (our arithmetic). |
| **Benchmarks Are Surprisingly Compaction-Friendly**, https://arxiv.org/abs/2610.31778 | Of three rule categories, 0.92 dropped by compaction 1, 1.93 by 10, 2.41 by 15, 2.65 by 30. | Concave, but observational; the mix of runs changes with the index. |
| **Zahn and Chana**, https://arxiv.org/abs/2603.17781 | 20 constraints, 5 seeds: 91%, 62% and 46% kept after rounds 1 to 3. | Three points, with compression rising from 9x to 31x. Per-round loss 9%, 32%, 26% (our arithmetic). |
| **Compact-Bench, coding agents**, https://arxiv.org/abs/2610.31710 | Production chains: retention 15.7%, 19.9%, 4.9%, 1.8% at boundaries 1 to 4. | Sample falls from 106 to 1. Observational. |
| **Governance Decay**, https://arxiv.org/abs/2606.22528 | Violations rise from 0% to 78% over 0 to 4 rounds. | Only the end points were available to us. Behavioural outcome. |
| **Execution Instability**, https://arxiv.org/abs/2608.06503 | Recurrent compaction on 147 AppWorld tasks; pass rate falls as the budget shrinks, more so for long tasks. | Varies the budget, not the number of passes. Task outcome. |

### The other named papers

| Work | What it did | Why it does not answer the question |
|---|---|---|
| **AgingBench** (NeurIPS 2026), https://arxiv.org/abs/2605.26302 | Ten memory systems, six models, 50 to 200 sessions, rule-scored. Facts missing by session 50: 0.88 (Summarize, gpt-4o-mini), 0.00 (naive retrieval), 0.10 (Mem0 1.0.11). | Budget is 2% of history within 50 to 4,000 words, so it grows with passes. Facts all enter in sessions 1 to 8. We found no hazard or growth-curve test. |
| **MemProbe**, https://arxiv.org/abs/2609.30558 | 56 episodes, 224 probes, six systems including Mem0 and Graphiti. Loss of provenance is the sharpest failure. | "Consolidation strength" means repeating a fact, not rewriting the store. |
| **Memora**, https://arxiv.org/abs/2604.20006 | Weekly to quarterly conversations. Mem0 remembering falls from 40.42 to 19.90. | Duration mixes sessions, updates and store size. Uses model judges. |
| **Harness the Memory** (NeurIPS 2026), https://arxiv.org/abs/2608.15008 | Eleven memory substrates, 26 metrics, four benchmarks. | Compression ratio and context length, not repeated passes. |

### Background

- **Hedges.** https://arxiv.org/abs/2606.07951 follows certainty over five paraphrases: a plateau after one call in science text, but a rise from 20% to 40% for one model in medical text. In https://arxiv.org/abs/2606.29279, Mem0 and LangMem turn a hedged remark into a confident fact in all 10 trials, on a single write. https://arxiv.org/abs/2602.17674 (abstract read) reports that hedges and attributions are stripped in relay chains.
- **Fixed points.** https://arxiv.org/abs/2603.11228 finds that greedy rephrasing usually settles into a fixed text or short cycle, so the hazard can fall to zero mechanically.
- **Method precedent.** https://github.com/rajfirke/survival-llm-reasoning (README read) reports Weibull shape above 1 in 34 of 35 cells for reasoning errors, hidden in raw rates by survivorship.
- **Small models.** https://joshua8.ai/research/semantic-drift-iterated-paraphrase-chains/ (self-published, summary read) reports that Qwen3.5 models below about 4B were unreliable in 30-step chains.
- **Telephone-game studies (abstracts read).** https://arxiv.org/abs/2502.20258 and https://arxiv.org/abs/2407.04503. Incremental against hierarchical book summaries: https://arxiv.org/abs/2310.00785.

## What existing public data already suggest

CompactBench publishes per-question results (Claude Haiku 5.5 as compactor and reader). We kept questions whose answer was set in the opening conversation and never changed, and scored only fully correct answers as kept. "Loss" is the share of answers correct at one compaction and wrong at the next. Intervals resample sessions.

| Method | Questions | Correct after compactions 1 to 5 (%) | Loss at compactions 2, 3, 4, 5 (%) | Late minus early loss, points [95% interval] |
|---|---|---|---|---|
| naive-summary | 274 | 61.7, 48.2, 39.1, 33.9, 28.8 | 23.1, 19.7, 13.1, 18.3 | -5.7 [-13.4, +1.5] |
| sectioned-summary | 279 | 72.0, 58.1, 51.6, 44.1, 38.4 | 20.4, 14.8, 16.0, 13.8 | -2.7 [-9.0, +3.5] |
| hierarchical-summary | 282 | 29.1, 27.0, 24.8, 21.6, 19.1 | 13.4, 11.8, 14.3, 13.1 | +1.1 [-7.0, +8.6] |
| hybrid-ledger | 261 | 42.9, 23.4, 15.7, 13.8, 12.3 | 48.2, 36.1, 14.6, 13.9 | -27.9 [-40.3, -16.4] |
| structured-state | 274 | 62.0, 47.1, 41.2, 38.3, 38.0 | 27.1, 14.7, 9.7, 2.9 | -14.6 [-19.9, -9.5] |

**Reading.** No method shows a rising hazard; two show a clear fall. This leans against the prediction at a fixed budget, on a hosted model.

**Why it does not settle the question.** Fragile details die early, so the survivors are tougher and the average hazard falls even if each detail's own hazard rises (frailty). The clean check is loss of newly entered details against store age. Here only 31 to 45 such answers exist per later compaction, many of them revisions of earlier decisions, and the slopes (adjusted for question family) disagree: -9.1 points per compaction for sectioned-summary [-14.7, -3.8], +8.2 for hybrid-ledger [+1.8, +14.1], and intervals spanning zero for the other three.

This was exploratory and was seen before the design was fixed. It must be reported as such. We omitted the two controls and the server-side compaction row, whose artefact grew from about 2,000 to 4,200 tokens.

## Exact gap

We found no prior work, as of 2026-12-08, that holds memory size and incoming information fixed and tests, with a control for survivorship, whether the per-detail chance of loss rises with the number of irreversible rewrites.

## Reasons for the decision

**Against keeping the wide version**
- FactRot largely covers which details go, and finds rankings unstable across models. A small study would add little.
- CompactBench already provides repeated, judge-free, fixed-budget measurement.
- Current Mem0 and Graphiti do not repeatedly overwrite facts, so they do not test the prediction.
- The flat reversible arm is true nearly by construction. It is a control, not a finding.

**Against replacing it**
- A published prediction, described by its authors as general, is unsupported by their own figure and contradicted in shape by another account.
- A theory paper lists the question as open.
- Each outcome is informative. Rising: repeated rewriting is worse than its per-pass rate suggests. Constant: one per-pass number is enough to forecast loss. Falling: the early passes do most of the damage.

**Our expectation.** A rising hazard looks unlikely given the reanalysis. The study is best framed as a controlled test of a stated claim, not as a search for compounding.

## Does a 1B to 4B model say anything about the prediction?

Yes, within limits.

- The authors tested a 1.5B model, so this is a like-for-like check of their evidence and of the claim as a general one.
- Small models copy less reliably. That should help any self-reinforcement to show, so a null is more informative than a positive.
- It cannot establish behaviour in hosted models. The 4B replication gives direction with size only. The CompactBench reanalysis is the only hosted-model evidence, and it is exploratory.

## Which systems run locally

Checked from documentation and source on 2026-12-08. **Nothing was installed or run.**

| System | Version, licence | Structured output needed | Verdict |
|---|---|---|---|
| **LangMem** running summary | 0.0.30, MIT | None; plain text | **Use.** A true rewrite of the previous summary. |
| **Letta V1** summariser prompt | 0.16.8 (server retired, `archive` branch), Apache-2.0 | None for the summariser | **Use the prompt only**, labelled "Letta prompt". Letta as a whole keeps searchable history. |
| **Mem0 1.x** | 1.0.11, Apache-2.0 | JSON, two calls per write | Optional. Still updates and deletes. |
| **Mem0 2.x** | 2.2.1, Apache-2.0 | JSON, no schema sent through Ollama | **Drop.** Add-only. Prompt is about 8,400 tokens, and a parse failure silently loses the write. |
| **Letta Code** | 0.34.x, Apache-2.0 | Tool calling | **Drop.** Documentation warns about weaker models. |
| **Graphiti** | 0.32.1, Apache-2.0 | JSON schema, several calls per episode, graph database | **Drop.** Keeps raw episodes and marks old facts invalid, so it is reversible in the paper's own terms. Documentation warns against small models. |

**Runtime.** llama.cpp (MIT) ships a macOS x64 build; Ollama (MIT) supports Intel Macs on CPU. Neither is installed.

**Models (all Apache-2.0).** Qwen3-1.7B as main and Qwen3-4B as replication. Qwen2.5-1.5B-Instruct is the paper's own model and an alternative main choice.

## Design sketch

**Details.** Five types in equal numbers: numbers with units, names, negations, hedges, conditions. Each is tied to a unique invented entity (the anchor). Type is secondary and descriptive.

**Arms**

| Arm | What happens | What it isolates |
|---|---|---|
| **A. Closed** | A note of 20 details already within budget is rewritten 12 times. New messages are fact-free filler of constant length. | Rewriting alone |
| **B. Streaming** | The store starts full. Four new details arrive per pass, for 12 passes. Entry pass is randomised. | Store age, free of frailty |
| **C. Young store** | The same new details enter a freshly written store of equal size, for one pass. | Baseline for arm B |
| **D. Reversible** | Verbatim archive with BM25 retrieval. | Control only |

**Pressure.** A cap of about 300 tokens. In arm A the starting note fills about 60% (slack) or 100% (tight) of the cap. Starting within the cap avoids a large one-off squeeze at pass 1. Starting arm B full keeps pressure constant, since a filling store would imitate a rising hazard.

**Survival measure, no judge model.** Find the anchor, then check its payload by rule.

| Type | Counts as intact |
|---|---|
| Number | Exact value and unit |
| Name | Exact string |
| Negation | Negator in the same clause as the anchor |
| Hedge | Any term from a closed, pre-registered list |
| Condition | Condition marker plus its unique trigger word |

- Code each detail as intact, altered or absent. Report separately the loss of a qualifier when its anchor survives.
- Hand-label about 200 items, stratified by type and pass, to estimate scorer error.
- The prediction concerns end-task error, so add a secondary measure: closed-form questions at passes 1, 4, 8 and 12, marked by exact match, with a full-text reader as the ceiling.

**Pilot gate.** Per-pass loss must lie between roughly 3% and 25%. Otherwise adjust the cap before freezing the design. Pilot stores are not reused.

## Growth-curve comparison

1. **Main model.** Discrete-time survival with a complementary log-log link, so that cumulative hazard is (rate x passes)^k. k > 1 is a rising hazard, k = 1 constant, k < 1 falling.
2. **Model comparison.** Constant, Weibull and free per-pass hazards, scored on held-out stores.
3. **Frailty-free test.** Arm B: loss of new details on their opening pass against store age, relative to arm C.
4. **Uncertainty.** Resample whole stores, not details. Add a frailty term as a sensitivity check.
5. **For comparison with the paper.** Plot raw error with linear and power fits, stating the ceiling problem.

| Result | Reading |
|---|---|
| k above 1 in arm A (95% interval), and a positive store-age slope in arm B | Supports the prediction |
| **k at or below 1, and a store-age slope inside the equivalence margin** | **Counts against the prediction** |
| k below 1, with a positive store-age slope | Rising hazard masked by frailty; not a refutation |
| k above 1, with a flat store-age slope | Damage builds within a detail, not across the store; partial support |
| Intervals too wide | Inconclusive; report as such |

**Rough precision (our arithmetic, design effect of 1.5 assumed).**
- **Arm A:** about 400 details per pressure level should detect k of roughly 1.2.
- **Arm B:** 960 new details should detect a rise of about 1.5 points per pass, or 16 points over the run. Smaller effects would be missed, so the equivalence margin cannot be tighter than this.
- A power simulation is needed before freezing the design.

## Feasibility

Machine: i5-1038NG7, 16 GB, CPU only. **Speeds are estimates; nothing has been measured.** A short `llama-bench` run should come before anything else.

| Model (Q4_K_M) | Generation, tokens/s | Prompt, tokens/s | One pass (700 in, 300 out) | Passes in 12 h |
|---|---|---|---|---|
| 1.5B to 1.7B | 12 to 20 | 60 to 150 | about 30 s | about 1,440 |
| 4B | 5 to 8 | 25 to 50 | about 70 s | about 615 |

| Component | Passes | Hours |
|---|---|---|
| Arm A, 1.7B: 20 stores x 12 passes x 2 pressures | 480 | 4.0 |
| Arm B, 1.7B: 20 stores x 12 passes | 240 | 2.0 |
| Arm C, 1.7B | 40 | 0.3 |
| Arm A, 4B: 12 stores x 12 passes, one pressure | 144 | 2.8 |
| Arm B, 4B: 8 stores x 12 passes | 96 | 1.9 |
| **Core total** | **1,000** | **11.0** |
| Optional: Letta prompt, arm A, one pressure | 240 | 2.0 |
| Optional: end-task questions | n/a | about 1.3 |

With both options the total is about 14.3 h. If measured speed is half the estimate, drop the options and the 4B streaming arm, then cut arm A to one pressure level; that leaves about 14 h.

For scale, one uncached Mem0 2.x call needs about 105 s of prompt processing on the 1.7B model and about 240 s on the 4B.

## Main threats to validity

1. **Small-model copying failure (largest risk).** Early loss may be so high that few details remain to show any later change. The pilot gate is the safeguard; if no cap passes it, stop.
2. **Frailty.** Biases k downwards. Arm B is the safeguard.
3. **Fixed points.** Greedy decoding can freeze the text. Use sampling as main and greedy as a check, and report the share of unchanged rewrites.
4. **Length drift.** Notes may shrink or hit the cap part-way. Record length at every pass and adjust for it.
5. **Mechanism mismatch.** The stated mechanism runs through retrieval, which a rolling summary lacks. A null would not rule out compounding through biased retrieval.
6. **Lexical scoring.** Paraphrased hedges and conditions may be marked lost. A style that drifts with passes would bias k.
7. **Position.** AgingBench saw facts drift towards the truncated end. Randomise order and record position.
8. **Clustering.** Details within a store are not independent; 20 stores is a small number of clusters.
9. **Synthetic notes, one language, one model family.** Limits generality.
10. **Thinking mode.** Must be disabled, or it dominates the compute.

## Search log

All searches were run on 2026-12-08.

| Query or source | Where | Opened |
|---|---|---|
| Six named papers | Local PDFs | See coverage below |
| Repeated summarisation error growth; super-linear replication | Web | 2608.01326, 2608.22752, 2610.31778 |
| Broken telephone; semantic drift and fixed points | Web | 2502.20258, 2407.04503, 2602.17674, 2603.11228, joshua8.ai |
| Recursive summarisation half-life; typed fact survival and hazard | Web, ACL Anthology | FactRot (v2), 2605.17775 |
| Consolidation rewriting and hedges; hedge loss, ACL 2026 | Web | 2605.12978, 2606.07951, 2606.29279 |
| Per-compaction survival against compression ratio | Web | 2603.17781, 2606.22528, 2610.31710, 2611.25673 |
| Survival analysis or Weibull in rewriting chains | Web | rajfirke/survival-llm-reasoning |
| One-shot against multi-step summaries at equal length | Web | 2310.00785 (abstract); nothing on point |
| Fixed budget, facts entering at different times | Web | 2607.17545, 2611.05636, 2606.05894, 2611.15729 (abstract or keyword scan); none varies passes |
| Iterative summarisation, `site:openreview.net` | Web | Nothing on point |
| Graph memory update errors and summary drift | Web | Nothing on point |
| Papers citing 2607.08032 | Semantic Scholar | 2611.30500, 2609.32687, 2608.16370, 2608.14528, 2608.00303; no test of the prediction found by keyword scan |
| Papers citing 2605.12978 | Semantic Scholar | 2611.33184, 2611.14320; no test found |
| "compaction memory benchmark", "iterated summarization fact", "memory decay LLM summarization telephone" | GitHub | No results |
| "COMPACT-Bench" | GitHub | READMEs of six repositories, including MufakirAnsari/CompactBench (a different project: 40 cases, two compactions, small local models) |
| "compaction", "iterated summarization", "memory consolidation facts", "factrot", "compactbench" | Hugging Face datasets | compactbench/compactbench, then its repository and baseline results |
| Two phrase queries on repeated compaction and fact survival | Hugging Face papers | 2608.06503 |
| Phrase queries ("repeated compaction" and similar) | arXiv API | **Failed** (HTTP 429, then an empty reply). Not evidence of absence. |
| Mem0, Graphiti, Letta, LangMem, llama.cpp, Ollama | Documentation, source, package indexes | See systems table |

## Coverage and unverified points

- **2607.08032:** agent-memory, theory, protocol and experiment sections read. The cache, prompt, architecture and multimodal sections were not read in full.
- **SSGM** was read throughout. **AgingBench:** main text and most appendices. **MemProbe:** main text and about two thirds of the file. **Memora** and **Harness the Memory:** most of the main text, the rest by keyword scan.
- OpenReview was searched only through a web search engine.
- "Epistemic Erosion" (2026.aacl-long.223) was seen only as a search snippet. It should be read before submission.
- The Governance Decay supplement, with intermediate rounds, was not seen.
- All speeds, and whether any memory system works with these models, are untested.
- The CompactBench reanalysis used commit 6ab2d5e and a throwaway script. It should be redone properly if cited.
