# Run Audit

Two downloaded evidence snapshots were inspected:

- `D:\Projects\all_project_outputs_download`
- `D:\Projects\all_project_outputs_download 2`

The second folder is richer and contains the best clean package plus additional MATRES modeling artifacts.

## Snapshot 1

File count: 218 files.

Important evidence:

- MAVEN XLM-R metrics:
  - Precision: 0.7255
  - Recall: 0.8056
  - F1: 0.7634
- MATRES XLM-R metrics:
  - Accuracy: 0.5735
  - Macro-F1: 0.3075
  - Weighted-F1: 0.5202
- Hindi event probe:
  - Precision: 0.9600
  - Recall: 0.5106
  - F1: 0.6667

Problems:

- Final run status says MATRES processing failed in the final packaging cell because the code expected `split` and `label`, while the processed MATRES file used `source_split` and `label_norm`.
- Final scoreboard omitted MATRES.
- Hindi temporal transfer was unavailable.

## Snapshot 2

File count: 245 files.

Additional evidence beyond snapshot 1:

- Clean final package folder.
- MATRES modeling report.
- FLAN-T5-small prompt baseline.
- MATRES graph consistency file.
- MATRES XLM-R prediction graph.
- Better saved MAVEN and Hindi event metrics.

Canonical saved evidence from snapshot 2:

- MAVEN XLM-R F1: 0.7598
- MATRES TF-IDF + LR macro-F1: 0.3430
- MATRES XLM-R macro-F1: 0.3202
- FLAN-T5-small zero-shot macro-F1: 0.1078
- Hindi event zero-shot F1: 0.7500
- Hindi temporal transfer: unavailable
- Graph repair: 20 cycles before repair, 0 after repair

Important correction:

The clean package file `clean_final_results_summary.csv` reports MATRES TF-IDF macro-F1 as 0.5472. This is mislabeled. The raw metric file shows 0.5472 is accuracy from an alternate TF-IDF run, while macro-F1 is 0.3490. The modeling report's TF-IDF macro-F1 is 0.3430.

## Interrupted Improved Colab Run

The pasted Colab output from the interrupted run shows expensive stages completed, but the runtime reset before files were downloaded.

Log-only evidence:

- MAVEN processed:
  - 20,000 train sentences
  - 3,000 validation sentences
  - 49,773 train event tokens
  - 7,123 validation event tokens
- MAVEN weighted XLM-R completed 7 epochs:
  - Precision: 0.6274
  - Recall: 0.9328
  - F1: 0.7502
- MATRES context/event-marker processing completed:
  - 13,577 rows
  - 7,294 context entries
- MATRES context TF-IDF:
  - Accuracy: 0.5197
  - Macro-F1: 0.3529
  - Weighted-F1: 0.5193
- MATRES context weighted XLM-R training log reached:
  - Accuracy: 0.6344
  - Macro-F1: 0.4287
  - Weighted-F1: 0.6421

These results are promising, especially MATRES macro-F1 0.4287, but they are not included as canonical saved artifacts because the runtime reset before the final zip was downloaded.

## Canonical Choice

For GitHub evidence, use snapshot 2 saved files as canonical. Mention the interrupted improved run only as an experimental log, unless the currently running Colab finishes and produces a downloaded package.

