# Multilingual Event Extraction and Cross-Lingual Transfer

What if a model could read a sentence and point to the words where something actually happened? This project is a compact NLP lab for that idea: extract events, compare event-pair relations, and test how much of the behavior carries over to Hindi without training on Hindi.

Think of a sentence like:

> The minister resigned after the protests began.

A human quickly spots two events: `resigned` and `protests began`. We also understand that the protests came first. This repo explores how far simple, reproducible baselines can go on that kind of structure.

## What This Project Does

This repo has three main parts.

**1. Event extraction**

The model reads text and marks event-trigger words. For example, in `The earthquake damaged several buildings`, words like `earthquake` and `damaged` may be event triggers.

I used **MAVEN** for this part and fine-tuned `xlm-roberta-base` as a token classifier with BIO labels:

- `O`: not an event trigger
- `B-EVENT`: start of an event trigger
- `I-EVENT`: continuation of a multi-word event trigger

**2. Event-pair relation modeling**

After finding events, the next question is: how are two events related?

For example:

> The talks started before the agreement was signed.

Here, `started` happened before `signed`.

I used **MATRES** for this part. The labels are:

- `BEFORE`
- `AFTER`
- `SIMULTANEOUS`
- `VAGUE`

The hard part is that real text is messy. Some event pairs are obvious. Others are vague even for people.

**3. Cross-lingual transfer probe**

I also added a small Hindi probe with 20 manually curated examples. This is not a full Hindi benchmark. It is a quick check: if an XLM-R model learns event triggers from English-heavy data, does it catch some Hindi event triggers too?

That small test is best described as **zero-shot Hindi transfer**, not few-shot learning.

## Why This Is Interesting

Most NLP demos stop at "the model predicted a label." That is useful, but not enough.

This project also asks:

- Did the model only learn the majority classes?
- Which labels failed?
- Do simple baselines beat a transformer on some parts?
- Can event-pair predictions form a consistent graph?
- What happens when we test on a small Hindi set?

The answer is mixed, which is the honest part of the project. Event extraction worked reasonably well. Event-pair relation modeling was much harder, especially for smaller labels like `SIMULTANEOUS` and `VAGUE`.

## Datasets

| Dataset | Used For | Notes |
|---|---|---|
| MAVEN | Event-trigger extraction | Converted to sentence-level BIO tags |
| MATRES | Event-pair relation classification | Labels: `BEFORE`, `AFTER`, `SIMULTANEOUS`, `VAGUE` |
| Hindi probe | Small cross-lingual transfer check | 20 manually curated examples |

Raw datasets are not stored in this repo. The repo keeps the cleaned reports, metrics, predictions, and figures needed to understand the work.

## Models And Baselines

| Part | Model | What It Does |
|---|---|---|
| Event extraction | `xlm-roberta-base` token classifier | Finds event-trigger tokens |
| Event-pair relations | TF-IDF + Logistic Regression | Classical baseline |
| Event-pair relations | `xlm-roberta-base` sequence classifier | Transformer baseline |
| Event-pair relations | `google/flan-t5-small` | Small zero-shot prompt baseline |
| Hindi probe | MAVEN-trained XLM-R | Zero-shot event trigger transfer |

The project is not trying to claim a new language model. It is a baseline-and-analysis project with saved outputs.

## Results

These are the canonical saved results in this repo.

| Component | Model | Main Metric | Score | Notes |
|---|---|---:|---:|---|
| Event extraction | XLM-R token classifier | F1 | 0.7598 | 5,000 train sentences, 1,200 validation sentences |
| Event-pair relations | TF-IDF + Logistic Regression | Macro-F1 | 0.3430 | Classical baseline |
| Event-pair relations | XLM-R sequence classifier | Macro-F1 | 0.3202 | Better accuracy, weak minority labels |
| Event-pair relations | FLAN-T5-small zero-shot | Macro-F1 | 0.1078 | 120-row sample |
| Hindi event probe | XLM-R zero-shot | F1 | 0.7500 | 20 examples only |

The event extraction result is the strongest one. The relation model is where the project gets more interesting: XLM-R reached higher accuracy, but macro-F1 exposed a problem. It learned `BEFORE` and `AFTER` much better than `SIMULTANEOUS` and `VAGUE`.

That matters because accuracy can hide failure. If most examples are `BEFORE` or `AFTER`, a model can look decent while still missing the rare labels.

## Graph Consistency Check

Event-pair predictions can be turned into graph edges.

Example:

- `A BEFORE B` becomes `A -> B`
- `A AFTER B` becomes `B -> A`

Once you have a graph, you can check whether it contradicts itself. A cycle can mean the predictions are inconsistent, like saying:

> A happened before B, B happened before C, and C happened before A.

That loop makes no sense as a strict time order.

Saved graph check:

| Cycles Before Repair | Cycles After Repair |
|---:|---:|
| 20 | 0 |

This does not prove the graph is correct. It only shows that structural checks can catch and clean up obvious inconsistencies.

## Figures

The repo includes saved charts from the run:

- `outputs/figures/final_scoreboard.png`
- `outputs/figures/maven_xlmr_event_trigger_metrics.png`
- `outputs/figures/maven_top20_event_types.png`
- `outputs/figures/matres_xlmr_confusion_matrix.png`
- `outputs/figures/matres_tfidf_logreg_confusion_matrix.png`
- `outputs/figures/matres_xlmr_pred_graph.png`
- `outputs/figures/graph_consistency_before_after.png`

Quick previews:

![Final scoreboard](outputs/figures/final_scoreboard.png)

![MAVEN event trigger metrics](outputs/figures/maven_xlmr_event_trigger_metrics.png)

![XLM-R relation confusion matrix](outputs/figures/matres_xlmr_confusion_matrix.png)

![Graph consistency before and after repair](outputs/figures/graph_consistency_before_after.png)

## Repository Map

```text
docs/
  COMPLETE_PROJECT_ANALYSIS.md   # full audit and interpretation
  PROJECT_REPORT.md              # shorter technical report
  RUN_AUDIT.md                   # what came from each run
  CLAIM_BOUNDARY.md              # safe vs unsafe claims
  CV_POINTS.md                   # resume-safe bullets

results/
  metrics/                       # model scores and reports
  predictions/                   # saved prediction samples
  tables/                        # summaries and comparison tables

outputs/
  figures/                       # charts and graph images

scripts/
  verify_artifacts.py            # simple artifact checker

data/
  README.md                      # dataset notes; raw data not included
```

## How To Read This Repo

If you only have 5 minutes:

1. Start with this README.
2. Open `results/tables/canonical_results.csv`.
3. Look at `outputs/figures/matres_xlmr_confusion_matrix.png`.
4. Read `docs/CLAIM_BOUNDARY.md`.

If you want the full story:

1. Read `docs/COMPLETE_PROJECT_ANALYSIS.md`.
2. Check the prediction samples in `results/predictions/`.
3. Compare the model reports in `results/metrics/`.
4. Look at the graph figures in `outputs/figures/`.

## What I Would Improve Next

The obvious next step is not "use a bigger model." The first fix should be better supervision and better inputs.

I would improve this by:

- adding event markers around the two target events
- using more sentence context for event-pair classification
- adding class-weighted loss or focal loss for rare labels
- expanding the Hindi probe beyond 20 examples
- saving a clean rerun of the stronger MATRES experiment
- adding a simple notebook that recreates the main tables and figures

## What This Is Not

This repo is not:

- a full multilingual event database
- a deployed event intelligence system
- a new small language model
- a state-of-the-art benchmark result
- a full Hindi event extraction benchmark

It is a small, honest research-engineering project with real datasets, real baselines, saved artifacts, and clear failure cases.

## Why I Built This

I wanted a project that goes a bit deeper than "fine-tune a transformer and print accuracy." Event extraction is useful on its own, but event relations make the problem more realistic: text is full of things that happen before, after, during, or vaguely around other things.

The project also forced a useful lesson. A model can look fine on accuracy and still fail where the task is hardest. That is why the repo keeps the confusion matrices, per-label reports, graph checks, and claim boundaries alongside the headline scores.

That is the part I care about most: not just getting a number, but understanding what the number is hiding.
