# Cross-Lingual Event and Temporal-Relation Extraction from News

This document consolidates the full project history, saved evidence, results, charts, interpretation, limitations, and GitHub-readiness notes. It is based on the curated GitHub package plus the two downloaded Colab output folders:

- `D:\CV\portfolio\cross_lingual_event_temporal_relation_news_github`
- `D:\Projects\all_project_outputs_download 2`
- `D:\Projects\all_project_outputs_download`

The safe project claim is:

> A research-engineering baseline project for event-trigger extraction, temporal-relation classification, graph consistency analysis, and small Hindi zero-shot transfer probing on news-style data.

The unsafe claim is:

> A complete geopolitical reasoning system, full multilingual temporal knowledge graph, released small language model, or state-of-the-art temporal reasoning model.

## What We Built

The project has four connected parts:

| Part | Dataset | Task | Model or Method | Status |
|---|---:|---|---|---|
| Event trigger extraction | MAVEN | Find event-trigger words in news/Wikipedia-style text | Fine-tuned `xlm-roberta-base` token classifier | Completed |
| Temporal relation extraction | MATRES | Classify relations between event pairs | TF-IDF + Logistic Regression baseline | Completed |
| Temporal relation extraction | MATRES | Classify `BEFORE`, `AFTER`, `SIMULTANEOUS`, `VAGUE` | Fine-tuned `xlm-roberta-base` sequence classifier | Completed, weak on minority labels |
| Prompt baseline | MATRES sample | Compare zero-shot prompting against trained baselines | `google/flan-t5-small` | Completed on 120 rows |
| Graph consistency | MATRES predictions | Convert predicted temporal relations into graph edges and detect cycles | NetworkX-style graph analysis | Completed |
| Hindi transfer probe | Manual Hindi sentences | Test zero-shot event-trigger transfer | MAVEN-trained XLM-R token classifier | Completed, small 20-example probe |
| Hindi temporal probe | Manual Hindi pairs | Test zero-shot temporal transfer | Unavailable in saved package | Not completed |

## Why This Project Exists

The original goal was to make a project related to multilingual geopolitical NLP without making it sound artificially tailored to one exact RA topic. The final framing is intentionally narrower and more defensible than names like "Geo-PolitiLM" or "Multilingual Temporal Knowledge Graph Construction."

The chosen title, **Cross-Lingual Event and Temporal-Relation Extraction from News**, is safer because it matches the actual experiments:

- It includes event extraction.
- It includes temporal relation extraction.
- It includes cross-lingual probing through Hindi.
- It does not claim a full geopolitical reasoning model.
- It does not claim a complete knowledge graph.
- It does not imply state-of-the-art results.

## Project Timeline

### 1. Initial Topic Narrowing

The first broad topic was **Multilingual Temporal Knowledge Graph Construction from News**. That sounded stronger than the actual evidence could support. It implied a full pipeline with entity linking, event coreference, temporal normalization, multilingual document alignment, graph schema design, and robust knowledge graph evaluation.

That was too large for the saved experiments. The better topic became **Cross-Lingual Event and Temporal-Relation Extraction from News** because it focuses on measurable NLP components:

- event trigger detection,
- temporal relation classification,
- cross-lingual probing,
- graph consistency analysis.

### 2. Dataset Correction

An early attempt tried to load MAVEN from Hugging Face using `Babelscape/MAVEN`. That failed because the dataset path was unavailable or inaccessible and the Hugging Face `trust_remote_code` behavior had changed.

The project then switched to the official MAVEN source files instead of relying on the broken Hugging Face reference.

Saved MAVEN processing evidence:

| Split | Processed docs | Docs with events | Event mentions | Avg tokens/doc | Avg events/doc |
|---|---:|---:|---:|---:|---:|
| test | 800 | 0 | 0 | 286.19 | 0.00 |
| train | 2,913 | 2,913 | 77,993 | 285.68 | 26.77 |
| valid | 710 | 710 | 18,904 | 288.11 | 26.63 |

The test split has no event labels in this package, so model evaluation was done on validation data rather than hidden test labels.

### 3. MAVEN Event Trigger Dataset

MAVEN event mentions were converted into sentence-level BIO labels:

- `O`: non-event token,
- `B-EVENT`: beginning of an event trigger,
- `I-EVENT`: continuation of a multi-token event trigger.

Canonical saved training sample:

| Split | Sentences used | Available sentences | Event tokens |
|---|---:|---:|---:|
| train | 5,000 | 32,431 | 12,572 |
| valid | 1,200 | 8,042 | 2,809 |

The model was a token-classification version of `xlm-roberta-base`. This is real fine-tuning: the classifier head was trained on token-level BIO labels.

### 4. MATRES Temporal Relation Dataset

MATRES was used for event-event temporal relation classification. The labels are:

- `BEFORE`
- `AFTER`
- `SIMULTANEOUS`
- `VAGUE`

Canonical split evidence:

| Split | Rows | Label counts |
|---|---:|---|
| train_timebank_aquaint | 12,740 | BEFORE 6,462; AFTER 4,307; VAGUE 1,531; SIMULTANEOUS 440 |
| test_platinum | 837 | BEFORE 424; AFTER 269; VAGUE 113; SIMULTANEOUS 31 |

This dataset is imbalanced. The practical consequence is that accuracy can look acceptable even when the model fails on `SIMULTANEOUS` and `VAGUE`.

### 5. Baselines and Models

The project trained or evaluated four model families:

| Model | Dataset | Fine-tuned? | Purpose |
|---|---|---:|---|
| `xlm-roberta-base` token classifier | MAVEN | Yes | Event-trigger extraction |
| TF-IDF + Logistic Regression | MATRES | No transformer fine-tuning | Classical temporal baseline |
| `xlm-roberta-base` sequence classifier | MATRES | Yes | Temporal relation classification |
| `google/flan-t5-small` | MATRES sample | No | Zero-shot prompt comparison |

The Hindi event probe reused the MAVEN-trained XLM-R model in zero-shot mode. No Hindi fine-tuning was done.

## Canonical Saved Results

These are the results that should be used in the GitHub README, report, and CV discussion because they exist as saved files in the curated package.

| Component | Dataset | Model | Main metric | Score | Secondary | Status |
|---|---|---|---:|---:|---|---|
| Event trigger extraction | MAVEN | XLM-R token classifier | F1 | 0.7598 | precision 0.7128; recall 0.8133 | Completed |
| Temporal relation extraction | MATRES | TF-IDF + Logistic Regression | Macro-F1 | 0.3430 | accuracy 0.5400 | Completed |
| Temporal relation extraction | MATRES | XLM-R sequence classifier | Macro-F1 | 0.3202 | accuracy 0.5974; weighted-F1 0.5399 | Completed, weak minority labels |
| Temporal relation extraction | MATRES | FLAN-T5-small zero-shot | Macro-F1 | 0.1078 | accuracy 0.2750 | 120-row sample only |
| Hindi event transfer | Manual Hindi probe | MAVEN-trained XLM-R zero-shot | F1 | 0.7500 | precision 0.9091; recall 0.6383 | Small 20-example probe |
| Hindi temporal transfer | Manual Hindi probe | unavailable | Macro-F1 | n/a | no valid predictions | Not completed |

## MAVEN Result Analysis

MAVEN is the strongest part of the project.

Canonical metrics:

| Model | Precision | Recall | F1 | Train sentences | Validation sentences |
|---|---:|---:|---:|---:|---:|
| MAVEN XLM-R Token Classifier | 0.7128 | 0.8133 | 0.7598 | 5,000 | 1,200 |

Interpretation:

- The model learned meaningful event-trigger detection.
- Recall is higher than precision, meaning it finds many true triggers but also over-predicts some tokens as events.
- This is a defensible result for a sampled baseline, not a full benchmark result on the official hidden test set.
- The model is useful as a project artifact because it has saved metrics, prediction samples, error examples, and visualizations.

The right CV phrasing is:

> Fine-tuned `xlm-roberta-base` for MAVEN event-trigger extraction using BIO tagging, achieving about 0.76 F1 on a sampled validation setup with prediction and error analysis.

Do not write:

> Achieved state-of-the-art event extraction on MAVEN.

## MATRES Result Analysis

MATRES is the most important evidence for honest research judgment because the results expose the limits of the approach.

### Baseline Comparison

| Model | Accuracy | Macro-F1 |
|---|---:|---:|
| TF-IDF + Logistic Regression | 0.5400 | 0.3430 |
| XLM-R fine-tuned | 0.5974 | 0.3202 |
| FLAN-T5-small zero-shot | 0.2750 | 0.1078 |

Surface-level accuracy suggests XLM-R is best. Macro-F1 shows the story is more complicated. XLM-R improved majority-label accuracy but did not improve balanced label performance.

### XLM-R Per-Class Results

| Label | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| BEFORE | 0.6206 | 0.7830 | 0.6924 | 424 |
| AFTER | 0.5563 | 0.6245 | 0.5884 | 269 |
| SIMULTANEOUS | 0.0000 | 0.0000 | 0.0000 | 31 |
| VAGUE | 0.0000 | 0.0000 | 0.0000 | 113 |
| macro avg | 0.2942 | 0.3519 | 0.3202 | 837 |
| weighted avg | 0.4931 | 0.5974 | 0.5399 | 837 |

Interpretation:

- XLM-R learned `BEFORE` and `AFTER` reasonably.
- It failed completely on `SIMULTANEOUS` and `VAGUE`.
- This is not a small issue. It means the model is mostly learning majority temporal ordering patterns.
- Accuracy is misleading here because most examples are `BEFORE` or `AFTER`.
- Macro-F1 is the better metric for this task because it punishes failure on small classes.

### TF-IDF + Logistic Regression Per-Class Results

| Label | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| BEFORE | 0.6121 | 0.7406 | 0.6702 | 424 |
| AFTER | 0.5360 | 0.4981 | 0.5164 | 269 |
| SIMULTANEOUS | 0.1379 | 0.1290 | 0.1333 | 31 |
| VAGUE | 0.1333 | 0.0531 | 0.0759 | 113 |
| macro avg | 0.3548 | 0.3552 | 0.3490 | 837 |
| weighted avg | 0.5054 | 0.5472 | 0.5207 | 837 |

Interpretation:

- The classical baseline had lower accuracy than XLM-R in the canonical comparison.
- It did slightly better on minority classes in one alternate saved run.
- This is why the project should not blindly claim "transformer beats baseline."
- A stronger MATRES experiment would need class-weighted loss, event markers, context windows, and possibly oversampling or focal loss.

## FLAN-T5 Result Analysis

FLAN-T5-small was tested as a zero-shot prompt baseline on 120 MATRES rows.

| Model | Sample rows | Accuracy | Macro-F1 |
|---|---:|---:|---:|
| FLAN-T5-small zero-shot | 120 | 0.2750 | 0.1078 |

Interpretation:

- The small instruction model performed poorly.
- This is useful because it shows that naive prompting is not enough for temporal relation extraction.
- It should be described as a small comparison baseline, not a serious final system.

## Hindi Probe Analysis

The Hindi section is a small transfer probe, not a benchmark.

| Probe | Examples | Precision | Recall | F1 | Note |
|---|---:|---:|---:|---:|---|
| Hindi event trigger zero-shot probe | 20 | 0.9091 | 0.6383 | 0.7500 | Small manually labeled probe |
| Hindi temporal-relation probe | 20 pairs | n/a | n/a | n/a | No valid saved predictions |

Interpretation:

- The Hindi event result looks good, but the sample is too small to generalize.
- Precision is high, meaning predicted triggers were often correct.
- Recall is lower, meaning the model missed many true triggers.
- This is consistent with zero-shot cross-lingual transfer: the model can transfer some trigger patterns but does not fully cover Hindi event expression.
- The Hindi temporal part should not be claimed as completed.

Safe phrasing:

> Added a small manually labeled Hindi zero-shot event probe to check cross-lingual transfer behavior.

Unsafe phrasing:

> Built a Hindi temporal reasoning model.

## Graph Consistency Analysis

MATRES predictions were converted into graph edges:

- `A BEFORE B` becomes `A -> B`.
- `A AFTER B` becomes `B -> A`.
- `SIMULTANEOUS` and `VAGUE` require more careful handling and are not equivalent to simple strict ordering.

Saved graph consistency evidence:

| Total cycles before repair | Total cycles after repair | Reduction |
|---:|---:|---:|
| 20 | 0 | 20 |

Per-document graph consistency rows include documents such as `CNN_20130322_1003`, `nyt_20130321_women_senate`, `bbc_20130322_1353`, and others. The graph repair analysis removed detected cycles in the saved output.

Interpretation:

- This is useful for showing that temporal predictions can be checked structurally.
- It is not proof that the final temporal graph is correct.
- Removing cycles can improve consistency while still preserving wrong pairwise predictions.
- This should be called graph consistency analysis, not a full temporal knowledge graph.

## Saved Charts and Images

The GitHub package includes these figures:

| File | What it shows | How to read it |
|---|---|---|
| `outputs/figures/final_scoreboard.png` | Summary scoreboard | Quick overview only; use corrected tables for exact claims |
| `outputs/figures/maven_xlmr_event_trigger_metrics.png` | MAVEN precision/recall/F1 | Event extraction is the strongest model result |
| `outputs/figures/maven_top20_event_types.png` | Frequent MAVEN event types | Shows event distribution and dataset coverage |
| `outputs/figures/matres_xlmr_confusion_matrix.png` | XLM-R temporal confusion matrix | Shows majority-class behavior and minority-label failure |
| `outputs/figures/matres_tfidf_logreg_confusion_matrix.png` | TF-IDF temporal confusion matrix | Classical baseline error pattern |
| `outputs/figures/matres_real_temporal_graph.png` | Real temporal graph visualization | Demonstrates graph construction from MATRES-style edges |
| `outputs/figures/matres_xlmr_pred_graph.png` | Predicted temporal graph | Shows graph induced by model predictions |
| `outputs/figures/graph_consistency_before_after.png` | Cycle counts before/after repair | Shows consistency repair effect |

Embedded previews:

![Final scoreboard](../outputs/figures/final_scoreboard.png)

![MAVEN XLM-R event trigger metrics](../outputs/figures/maven_xlmr_event_trigger_metrics.png)

![MATRES XLM-R confusion matrix](../outputs/figures/matres_xlmr_confusion_matrix.png)

![MATRES TF-IDF confusion matrix](../outputs/figures/matres_tfidf_logreg_confusion_matrix.png)

![MATRES predicted temporal graph](../outputs/figures/matres_xlmr_pred_graph.png)

![Graph consistency before and after repair](../outputs/figures/graph_consistency_before_after.png)

## Download Folder Audit

### `D:\Projects\all_project_outputs_download`

This was the first full downloaded output folder.

Important saved results:

| Component | Result |
|---|---:|
| MAVEN XLM-R F1 | 0.7634 |
| MATRES TF-IDF macro-F1 | 0.3430 |
| MATRES XLM-R macro-F1 | 0.3075 |
| Hindi event F1 | 0.6667 |
| Hindi temporal | unavailable |

Problems:

- The final packaging cell had a MATRES schema mismatch.
- Some code expected `split` and `label`, while processed MATRES used `source_split` and `label_norm`.
- The final scoreboard omitted MATRES.
- This folder contains raw datasets, external cloned repos, and model weights, so it is not clean for GitHub as-is.

### `D:\Projects\all_project_outputs_download 2`

This was the stronger saved evidence folder.

Important saved results:

| Component | Result |
|---|---:|
| MAVEN XLM-R F1 | 0.7598 |
| MATRES TF-IDF macro-F1 | 0.3430 |
| MATRES XLM-R macro-F1 | 0.3202 |
| FLAN-T5-small macro-F1 | 0.1078 |
| Hindi event F1 | 0.7500 |
| Graph cycles before/after | 20 -> 0 |
| Hindi temporal | unavailable |

Extra evidence in this folder:

- `docs/MATRES_MODELING_REPORT.md`
- `results/tables/baseline_comparison.csv`
- `results/metrics/matres_flan_t5_small_prompt_metrics.csv`
- `results/metrics/matres_xlmr_graph_consistency.csv`
- `outputs/figures/matres_xlmr_pred_graph.png`
- clean final package folder

Important correction:

- `clean_final_results_summary.csv` mislabeled a MATRES TF-IDF value.
- The value `0.5472` is accuracy from an alternate TF-IDF run, not macro-F1.
- Correct TF-IDF macro-F1 is `0.3430` in the canonical modeling report, with an alternate saved run at `0.3490`.

### Curated GitHub Folder

The curated folder is:

`D:\CV\portfolio\cross_lingual_event_temporal_relation_news_github`

It contains 45 files:

| Top-level area | File count | Purpose |
|---|---:|---|
| root files | 3 | README, requirements, gitignore |
| `data` | 1 | Dataset access note, no raw data |
| `docs` | 5 after this report | Reports, audit, claim boundary, CV points |
| `outputs` | 8 | Figures and charts |
| `results` | 27 | Metrics, tables, predictions |
| `scripts` | 2 | Artifact verification helper and script README |

This is the correct folder to use for GitHub, not the raw downloaded output folders.

## Interrupted Improved Colab Run

There was also an improved Colab run that nearly finished but reset before a final zip was downloaded. Because files were not preserved, these results are log-only and should not replace saved evidence.

Log-only results:

| Component | Log-only result |
|---|---:|
| MAVEN training size | 20,000 train sentences |
| MAVEN validation size | 3,000 validation sentences |
| MAVEN weighted XLM-R F1 | 0.7502 |
| MATRES context TF-IDF macro-F1 | 0.3529 |
| MATRES context weighted XLM-R macro-F1 | 0.4287 |
| MATRES context weighted XLM-R accuracy | 0.6344 |

Interpretation:

- The MATRES weighted/context XLM-R result is the most promising result seen in the logs.
- It is not canonical because the runtime reset before files were downloaded.
- It can be mentioned as an attempted improvement only if clearly labeled as an interrupted run.
- For GitHub, do not put this in the main results table unless you rerun it and save the artifacts.

## What Worked

The project has real value in these areas:

- It uses real datasets instead of only toy examples.
- It includes both classical and transformer baselines.
- It has saved metrics, prediction files, error tables, and visual figures.
- It correctly exposes class imbalance and minority-label failure instead of hiding weak results.
- It has a cross-lingual component, but does not overclaim it.
- It connects pairwise temporal predictions to graph consistency checks.

## What Is Weak

The weak parts are important and should be understood before using this on a CV or in an interview:

- MATRES XLM-R macro-F1 is not strong in the saved canonical run.
- XLM-R failed completely on `SIMULTANEOUS` and `VAGUE` in the saved report.
- Hindi event evaluation has only 20 examples.
- Hindi temporal evaluation is not completed.
- MAVEN used a sampled validation setup, not full official hidden test evaluation.
- The graph repair removes structural cycles but does not prove semantic correctness.
- The project does not train a language model from scratch or release a new SLM.

## Best Interpretation for RA/CV

This is enough for a CV if framed as a serious baseline and analysis project, not as a finished research contribution.

Best two bullets:

- Fine-tuned `xlm-roberta-base` for MAVEN event-trigger extraction using BIO tagging, achieving about 0.76 F1 on a sampled validation setup with prediction and error analysis.
- Evaluated MATRES temporal-relation extraction with TF-IDF, XLM-R, and FLAN-T5 baselines across `BEFORE`, `AFTER`, `SIMULTANEOUS`, and `VAGUE`, showing that higher accuracy can hide minority-label failure.

Optional third bullet:

- Built temporal graph visualizations and graph-consistency checks from MATRES predictions, reducing detected cycle inconsistencies in a repair analysis, and added a small Hindi zero-shot event-transfer probe.

Do not use:

- "Built Geo-PolitiLM."
- "Built a multilingual geopolitical reasoning model."
- "Constructed a complete temporal knowledge graph from news."
- "Solved cross-lingual temporal relation extraction."

## GitHub Readiness

The curated GitHub folder is ready to become a repository, with one caveat: it currently sits inside the larger `D:\CV\portfolio` git worktree. If you initialize Git inside this folder or upload it manually through GitHub, use only:

`D:\CV\portfolio\cross_lingual_event_temporal_relation_news_github`

Do not upload these folders directly:

- `D:\Projects\all_project_outputs_download`
- `D:\Projects\all_project_outputs_download 2`

Reason:

- They contain raw datasets.
- They contain external cloned repositories.
- They contain model weights.
- They contain zip files.
- They contain stale and mislabeled intermediate reports.

The curated folder intentionally excludes:

- `data/raw/`
- `external/`
- `models/`
- `checkpoints/`
- `wandb/`
- zip archives

The `.gitignore` already excludes these large or reproducible artifacts.

## Recommended GitHub Repository Structure

Keep the repository structure as:

```text
cross_lingual_event_temporal_relation_news_github/
  README.md
  requirements.txt
  data/
    README.md
  docs/
    COMPLETE_PROJECT_ANALYSIS.md
    PROJECT_REPORT.md
    RUN_AUDIT.md
    CLAIM_BOUNDARY.md
    CV_POINTS.md
  results/
    metrics/
    predictions/
    tables/
  outputs/
    figures/
  scripts/
    verify_artifacts.py
    README.md
```

## Final One-Minute Explanation

This project studies how to extract events and temporal order from news-style text. First, MAVEN was used to train an XLM-R token classifier that marks event triggers with BIO labels. That model reached about 0.76 F1 on the saved sampled validation setup. Second, MATRES was used to classify temporal relations between event pairs into `BEFORE`, `AFTER`, `SIMULTANEOUS`, and `VAGUE`. I compared TF-IDF Logistic Regression, fine-tuned XLM-R, and FLAN-T5-small prompting. The XLM-R model had better accuracy, but macro-F1 showed that it failed on minority classes. Finally, I converted temporal predictions into graph edges to check consistency and added a small Hindi zero-shot event probe to test cross-lingual transfer. The strongest part is event extraction; the most important research lesson is that temporal relation extraction needs better handling of imbalance, context, and ambiguous labels.

