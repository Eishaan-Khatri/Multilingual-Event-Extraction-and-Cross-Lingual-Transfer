from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    "README.md",
    "docs/PROJECT_REPORT.md",
    "docs/RUN_AUDIT.md",
    "docs/CLAIM_BOUNDARY.md",
    "docs/CV_POINTS.md",
    "results/tables/canonical_results.csv",
    "results/tables/run_snapshot_comparison.csv",
    "results/metrics/maven_xlmr_token_eval_metrics.csv",
    "results/metrics/matres_xlmr_eval_metrics.csv",
    "results/metrics/matres_xlmr_classification_report.csv",
    "results/metrics/matres_flan_t5_small_prompt_metrics.csv",
    "results/metrics/hindi_event_zero_shot_metrics.csv",
    "outputs/figures/maven_xlmr_event_trigger_metrics.png",
    "outputs/figures/matres_xlmr_confusion_matrix.png",
    "outputs/figures/matres_xlmr_pred_graph.png",
]


def main() -> int:
    missing = []
    for rel in REQUIRED:
        path = ROOT / rel
        if not path.exists():
            missing.append(rel)

    print(f"Repository root: {ROOT}")
    print(f"Required artifacts checked: {len(REQUIRED)}")

    if missing:
        print("Missing artifacts:")
        for rel in missing:
            print(f"  - {rel}")
        return 1

    print("All required artifacts are present.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

