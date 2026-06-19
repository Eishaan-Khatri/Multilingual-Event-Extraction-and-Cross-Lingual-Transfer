# Project Report

## Objective

The project studies event and temporal-relation extraction from news text. It is positioned as a research-engineering baseline project rather than a complete geopolitical reasoning system.

## Dataset Evidence

### MAVEN

MAVEN was used for event-trigger extraction. The official data was downloaded from the MAVEN source rather than the unavailable Hugging Face reference used earlier.

Evidence from the processed run:

- Train docs: 2,913
- Train event mentions: 77,993
- Validation docs: 710
- Validation event mentions: 18,904

The canonical saved model run used:

- 5,000 train sentences
- 1,200 validation sentences

### MATRES

MATRES was used for temporal relation classification.

Labels:

- BEFORE
- AFTER
- SIMULTANEOUS
- VAGUE

Saved split summary:

- Train rows: 12,740
- Test rows: 837

The dataset is imbalanced. `BEFORE` and `AFTER` dominate, while `SIMULTANEOUS` and `VAGUE` are much smaller.

### Hindi Probe

The Hindi component is a small manually curated probe. It is useful for checking zero-shot behavior, but it is not a full benchmark.

## Models

### MAVEN XLM-R Token Classifier

- Base model: `xlm-roberta-base`
- Task: token classification
- Labels: `O`, `B-EVENT`, `I-EVENT`
- Fine-tuned: yes
- Saved model: yes, in the original evidence snapshot

Canonical saved metrics:

- Precision: 0.7128
- Recall: 0.8133
- F1: 0.7598

### MATRES TF-IDF + Logistic Regression

- Model: TF-IDF n-gram features + Logistic Regression
- Fine-tuned transformer: no
- Purpose: classical baseline

Canonical modeling-report metrics:

- Accuracy: 0.5400
- Macro-F1: 0.3430

An alternate saved TF-IDF run had accuracy 0.5472 and macro-F1 0.3490. It is close enough to support the same conclusion.

### MATRES XLM-R Sequence Classifier

- Base model: `xlm-roberta-base`
- Task: sequence classification
- Labels: `BEFORE`, `AFTER`, `SIMULTANEOUS`, `VAGUE`
- Fine-tuned: yes

Canonical saved metrics:

- Accuracy: 0.5974
- Macro-F1: 0.3202
- Weighted-F1: 0.5399

Per-label behavior:

- BEFORE F1: 0.6924
- AFTER F1: 0.5884
- SIMULTANEOUS F1: 0.0000
- VAGUE F1: 0.0000

The model improved majority-label performance but failed on minority labels.

### FLAN-T5-small Prompt Baseline

- Model: `google/flan-t5-small`
- Setup: zero-shot prompting
- Sample rows: 120

Metrics:

- Accuracy: 0.2750
- Macro-F1: 0.1078

This baseline is weak but useful as a comparison point.

## Graph Consistency

MATRES temporal predictions were converted into directed graph edges. A prediction such as `A BEFORE B` becomes an edge from `A` to `B`; `A AFTER B` becomes an edge from `B` to `A`.

Saved graph consistency evidence:

- Total cycles before repair: 20
- Total cycles after repair: 0
- Reduction: 100 percent

This is graph consistency analysis, not a full knowledge graph.

## Hindi Results

Hindi event zero-shot probe:

- Examples: 20
- Precision: 0.9091
- Recall: 0.6383
- F1: 0.7500

Hindi temporal transfer:

- Not completed in the saved package.
- The saved file says the temporal model was unavailable for Hindi temporal predictions.

## Interpretation

The event extraction part is useful and defensible. The temporal-relation part is more experimental and exposes the expected difficulty of temporal reasoning, especially for ambiguous and minority classes.

The project is strongest when framed as:

> A baseline and error-analysis project for event-trigger extraction, temporal-relation classification, and graph consistency analysis on news datasets.

It is weakest if framed as:

> A complete multilingual geopolitical temporal reasoning model.

