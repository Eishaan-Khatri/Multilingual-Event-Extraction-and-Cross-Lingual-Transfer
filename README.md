# Cross-Lingual Event and Temporal-Relation Extraction from News

This repository contains a compact NLP project for event-trigger extraction and temporal-relation extraction from news text.

The project uses real benchmark data where available:

- MAVEN for event-trigger extraction.
- MATRES for temporal-relation classification.
- XLM-R as the multilingual transformer baseline.
- TF-IDF + Logistic Regression as a classical temporal-relation baseline.
- A small manually curated Hindi probe for zero-shot transfer analysis.

This is not a full multilingual temporal knowledge graph, not a released language model, and not a Geo-PolitiLM implementation.

## Tasks

1. Event trigger extraction
   - Input: news sentence.
   - Output: BIO tags for event triggers.
   - Labels: `O`, `B-EVENT`, `I-EVENT`.

2. Temporal relation classification
   - Input: event pair.
   - Output: relation between the events.
   - Labels: `BEFORE`, `AFTER`, `SIMULTANEOUS`, `VAGUE`.

3. Graph consistency analysis
   - Converts temporal predictions into directed graph edges.
   - Checks cycles and applies simple repair for inconsistent temporal graphs.

4. Hindi zero-shot probe
   - Uses English-trained models on small Hindi examples.
   - This is a probe, not a full Hindi benchmark.

## Canonical Saved Results

| Component | Dataset | Model | Metric | Score | Notes |
|---|---|---:|---:|---:|---|
| Event trigger extraction | MAVEN | XLM-R token classifier | F1 | 0.7598 | 5,000 train sentences, 1,200 validation sentences |
| Temporal relation extraction | MATRES | TF-IDF + LR | Macro-F1 | 0.3430 | classical baseline from modeling report |
| Temporal relation extraction | MATRES | XLM-R sequence classifier | Macro-F1 | 0.3202 | fine-tuned for 3 epochs; weak on minority labels |
| Temporal relation extraction | MATRES | FLAN-T5-small zero-shot | Macro-F1 | 0.1078 | 120-sample prompt baseline |
| Hindi event transfer | Manual Hindi probe | MAVEN-trained XLM-R | F1 | 0.7500 | 20 examples only |
| Hindi temporal transfer | Manual Hindi probe | unavailable | Macro-F1 | NA | not completed |

Additional log-only results from an interrupted Colab run are documented in [docs/RUN_AUDIT.md](docs/RUN_AUDIT.md). Those results are useful context, but they are not treated as canonical package evidence because the runtime reset before files were downloaded.

For the full start-to-finish audit, result interpretation, chart inventory, and GitHub-readiness notes, see [docs/COMPLETE_PROJECT_ANALYSIS.md](docs/COMPLETE_PROJECT_ANALYSIS.md).

## Main Finding

MAVEN event-trigger extraction is the strongest part of the project. MATRES temporal-relation extraction is harder. The XLM-R temporal model improves accuracy but still collapses toward majority labels and fails on `SIMULTANEOUS` and `VAGUE`.

This is the main research-relevant observation:

> Event trigger extraction transfers reasonably with XLM-R, but temporal relation extraction remains sensitive to label imbalance, event-pair context, and ambiguous relations.

## Repository Structure

```text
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
  README.md

data/
  README.md
```

Raw MAVEN/MATRES data, cloned external repositories, model checkpoints, and Colab zips are intentionally not included in this GitHub-ready package.

## Safe CV Bullet

Fine-tuned XLM-R for event-trigger extraction on MAVEN and evaluated MATRES temporal-relation baselines with TF-IDF, XLM-R, prediction-level error analysis, graph-consistency checks, and a small Hindi zero-shot event-transfer probe.

## Unsafe Claims

Do not claim:

- full multilingual temporal knowledge graph,
- Geo-PolitiLM model,
- production geopolitical reasoning system,
- state-of-the-art temporal reasoning,
- solved Hindi temporal-relation extraction,
- full Hindi benchmark.
