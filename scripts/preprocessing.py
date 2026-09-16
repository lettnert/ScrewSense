import argparse
import json
import shutil
from pathlib import Path


ANOMALIE_DETECTION_OUTLIERS = [
    "assm_a/OK/026.csv",
    "assm_a/OK/027.csv",
    "dism_b/DAMAGED_HEAD_LARGE/039.csv",
    "dism_b/DAMAGED_HEAD_LARGE/043.csv",
    "dism_b/DAMAGED_HEAD_LARGE/046.csv",
    "dism_b/DAMAGED_HEAD_LARGE/048.csv",
    "dism_b/DAMAGED_HEAD_LARGE/056.csv",
    "dism_b/DAMAGED_HEAD_LARGE/057.csv",
    "dism_b/INCORRECT_DRIVE/180.csv",
    "dism_b/TIGHT_SCREW/003.csv",
    "dism_b/TIGHT_SCREW/026.csv",
    "dism_b/TIGHT_SCREW/041.csv",
    "dism_b/TIGHT_SCREW/043.csv",
    "dism_c/DAMAGED_DRIVE/015.csv",
    "dism_c/DAMAGED_DRIVE/020.csv",
    "dism_c/DAMAGED_DRIVE/035.csv",
    "dism_c/DAMAGED_DRIVE/039.csv",
    "dism_c/DAMAGED_DRIVE/040.csv",
    "dism_c/DAMAGED_DRIVE/042.csv",
    "dism_c/DAMAGED_DRIVE/044.csv",
    "dism_c/DAMAGED_DRIVE/045.csv",
    "dism_c/DAMAGED_DRIVE/050.csv",
    "dism_c/DAMAGED_DRIVE/051.csv",
    "dism_c/DAMAGED_DRIVE/052.csv",
    "dism_c/DAMAGED_DRIVE/053.csv",
    "dism_c/DAMAGED_DRIVE/055.csv",
    "dism_c/DAMAGED_DRIVE/057.csv",
    "dism_c/DAMAGED_DRIVE/058.csv",
    "dism_c/DAMAGED_DRIVE/059.csv",
    "dism_c/DAMAGED_DRIVE/062.csv",
    "dism_c/DAMAGED_DRIVE/063.csv",
    "dism_c/DAMAGED_DRIVE/067.csv",
    "dism_c/DAMAGED_DRIVE/069.csv",
    "dism_c/DAMAGED_DRIVE/070.csv",
    "dism_c/DAMAGED_DRIVE/071.csv",
    "dism_c/DAMAGED_DRIVE/072.csv",
    "dism_c/DAMAGED_DRIVE/074.csv",
    "dism_c/DAMAGED_DRIVE/075.csv",
    "dism_c/DAMAGED_DRIVE/076.csv",
    "dism_c/DAMAGED_DRIVE/077.csv",
    "dism_c/DAMAGED_DRIVE/078.csv",
    "dism_c/DAMAGED_DRIVE/080.csv",
    "dism_c/DAMAGED_DRIVE/081.csv",
    "dism_c/DAMAGED_DRIVE/084.csv",
    "dism_c/DAMAGED_DRIVE/085.csv",
    "dism_c/DAMAGED_DRIVE/086.csv",
    "dism_c/DAMAGED_DRIVE/088.csv",
    "dism_c/DAMAGED_DRIVE/089.csv",
    "dism_c/DAMAGED_DRIVE/091.csv",
    "dism_c/DAMAGED_DRIVE/092.csv",
    "dism_c/DAMAGED_DRIVE/093.csv",
    "dism_c/DAMAGED_DRIVE/094.csv",
    "dism_c/DAMAGED_DRIVE/095.csv",
    "dism_c/DAMAGED_DRIVE/097.csv",
    "reasm_a/BURSTING_TUBE/004.csv",
    "reasm_a/CROSS_THREADING/007.csv",
    "reasm_a/CROSS_THREADING/010.csv",
    "reasm_a/CROSS_THREADING/017.csv",
    "reasm_a/PLASTIFICATION_THREAD/011.csv",
    "reasm_a/TIGHT_SCREW/003.csv",
    "reasm_a/TIGHT_SCREW/004.csv",
    "reasm_a/TIGHT_SCREW/005.csv",
    "reasm_a/TIGHT_SCREW/006.csv",
    "reasm_a/TIGHT_SCREW/007.csv",
    "reasm_a/TIGHT_SCREW/008.csv",
    "reasm_a/TIGHT_SCREW/011.csv",
    "reasm_a/TIGHT_SCREW/012.csv",
    "reasm_a/TIGHT_SCREW/013.csv",
    "reasm_a/TIGHT_SCREW/014.csv",
    "reasm_a/TIGHT_SCREW/015.csv",
    "reasm_a/TIGHT_SCREW/016.csv",
    "reasm_a/TIGHT_SCREW/018.csv",
    "reasm_a/TIGHT_SCREW/021.csv",
    "reasm_a/TIGHT_SCREW/023.csv",
    "reasm_a/TIGHT_SCREW/024.csv",
    "reasm_a/TIGHT_SCREW/025.csv",
    "reasm_a/TIGHT_SCREW/028.csv",
    "reasm_a/TIGHT_SCREW/030.csv",
    "reasm_a/TIGHT_SCREW/031.csv",
    "reasm_a/TIGHT_SCREW/038.csv",
    "reasm_a/TIGHT_SCREW/039.csv",
    "reasm_a/TIGHT_SCREW/041.csv",
    "reasm_a/TIGHT_SCREW/045.csv",
    "reasm_a/TIGHT_SCREW/048.csv",
]

LABEL_REASSIGNMENT = {
    "reasm_a/BURSTING_TUBE/005.csv": "CROSS_THREADING",
    "reasm_a/BURSTING_TUBE/010.csv": "CROSS_THREADING",
    "reasm_a/BURSTING_TUBE/040.csv": "CROSS_THREADING",
    "reasm_a/OK/031.csv": "CROSS_THREADING",
    "reasm_a/OK/048.csv": "CROSS_THREADING",
    "reasm_a/PLASTIFICATION_THREAD/013.csv": "CROSS_THREADING",
    "reasm_a/PLASTIFICATION_THREAD/015.csv": "CROSS_THREADING",
    "reasm_a/PLASTIFICATION_THREAD/027.csv": "CROSS_THREADING",
    "reasm_a/PLASTIFICATION_THREAD/032.csv": "CROSS_THREADING",
    "reasm_a/PLASTIFICATION_THREAD/035.csv": "CROSS_THREADING",
    "reasm_a/PLASTIFICATION_THREAD/037.csv": "CROSS_THREADING",
    "reasm_a/PLASTIFICATION_THREAD/038.csv": "CROSS_THREADING",
    "reasm_a/PLASTIFICATION_THREAD/041.csv": "CROSS_THREADING",
    "reasm_a/PLASTIFICATION_THREAD/044.csv": "CROSS_THREADING",
    "reasm_a/PLASTIFICATION_THREAD/047.csv": "CROSS_THREADING",
    "reasm_a/TIGHT_SCREW/000.csv": "CROSS_THREADING",
    "reasm_a/TIGHT_SCREW/001.csv": "CROSS_THREADING",
    "reasm_a/TIGHT_SCREW/002.csv": "OK",
    "reasm_a/TIGHT_SCREW/009.csv": "CROSS_THREADING",
    "reasm_a/TIGHT_SCREW/010.csv": "CROSS_THREADING",
    "reasm_a/TIGHT_SCREW/017.csv": "CROSS_THREADING",
    "reasm_a/TIGHT_SCREW/019.csv": "CROSS_THREADING",
    "reasm_a/TIGHT_SCREW/020.csv": "OK",
    "reasm_a/TIGHT_SCREW/022.csv": "CROSS_THREADING",
    "reasm_a/TIGHT_SCREW/026.csv": "OK",
    "reasm_a/TIGHT_SCREW/027.csv": "OK",
    "reasm_a/TIGHT_SCREW/029.csv": "CROSS_THREADING",
    "reasm_a/TIGHT_SCREW/032.csv": "OK",
    "reasm_a/TIGHT_SCREW/033.csv": "OK",
    "reasm_a/TIGHT_SCREW/034.csv": "OK",
    "reasm_a/TIGHT_SCREW/035.csv": "CROSS_THREADING",
    "reasm_a/TIGHT_SCREW/036.csv": "OK",
    "reasm_a/TIGHT_SCREW/037.csv": "OK",
    "reasm_a/TIGHT_SCREW/040.csv": "OK",
    "reasm_a/TIGHT_SCREW/042.csv": "OK",
    "reasm_a/TIGHT_SCREW/043.csv": "OK",
    "reasm_a/TIGHT_SCREW/044.csv": "OK",
    "reasm_a/TIGHT_SCREW/046.csv": "OK",
    "reasm_a/TIGHT_SCREW/047.csv": "OK",
    "reasm_a/TIGHT_SCREW/049.csv": "CROSS_THREADING",
}


def preprocess(
    raw_root: Path,
    processed_root: Path,
    remove_anomaly_outliers: bool = True,
    apply_label_reassignment: bool = True,
    apply: bool = False,
):
    """
    Runs the preprocessing pipeline from raw_root into processed_root.

    Args:
        raw_root: Path to data/raw.
        processed_root: Path to data/processed. Created if it doesn't exist.
        remove_anomaly_outliers: If True, samples listed in ANOMALIE_DETECTION_OUTLIERS are skipped.
        apply_label_reassignment: If True, samples listed in LABEL_REASSIGNMENT are copied
            into their new class folder, with the label json's "Class" field updated to match.
        apply: If False (default), only prints what would happen (dry run).
            If True, actually copies files and creates data/processed.
    """
    anomaly_set = set(ANOMALIE_DETECTION_OUTLIERS)
    reassignment_map = dict(LABEL_REASSIGNMENT)

    dataset_dirs = [
        d for d in raw_root.iterdir() if d.is_dir()
    ]

    n_copied = 0
    n_skipped_anomaly = 0
    n_reassigned = 0

    for dataset_dir in sorted(dataset_dirs):
        dataset_name = dataset_dir.name
        class_dirs = [d for d in dataset_dir.iterdir() if d.is_dir()]

        for class_dir in sorted(class_dirs):
            class_name = class_dir.name

            for csv_path in sorted(class_dir.glob("*.csv")):
                label_path = csv_path.with_name(csv_path.stem + "_label.json")
                if not label_path.exists():
                    print(f"  WARNING: no label file for {csv_path}, skipping.")
                    continue

                key = f"{dataset_name}/{class_name}/{csv_path.name}"

                if remove_anomaly_outliers and key in anomaly_set:
                    n_skipped_anomaly += 1
                    print(f"  SKIP (anomaly outlier): {key}")
                    continue

                target_class = class_name
                new_class = None
                if apply_label_reassignment and key in reassignment_map:
                    new_class = reassignment_map[key]
                    target_class = new_class
                    n_reassigned += 1

                target_dir = processed_root / dataset_name / target_class
                target_csv = target_dir / csv_path.name
                target_label = target_dir / label_path.name

                tag = f"  [REASSIGN {class_name} -> {new_class}]" if new_class else ""
                print(f"  {key} -> {dataset_name}/{target_class}/{csv_path.name}{tag}")
                n_copied += 1

                if apply:
                    target_dir.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(csv_path, target_csv)

                    if new_class:
                        with open(label_path, "r", encoding="utf-8") as f:
                            label_data = json.load(f)
                        label_data["Class"] = new_class
                        with open(target_label, "w", encoding="utf-8") as f:
                            json.dump(label_data, f, indent=4)
                    else:
                        shutil.copy2(label_path, target_label)

    print()
    print(f"Copied: {n_copied}")
    print(f"Skipped (anomaly outlier): {n_skipped_anomaly} out of {len(anomaly_set)} known anomaly outliers")
    print(f"Reassigned: {n_reassigned} out of {len(reassignment_map)} known label reassignments")
    if not apply:
        print(
            "\nDry run only, nothing was written. Call again with apply=True to actually create data/processed."
        )
    else:
        print(f"\ndata/processed written to: {processed_root}")




# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
def parse_args() -> argparse.Namespace:

    project_root = Path(__file__).resolve().parent.parent
    default_raw = project_root / "data" / "raw"
    default_processed = project_root / "data" / "processed"
 
    parser = argparse.ArgumentParser(
        description="Preprocessing pipeline: copies raw data into processed, removes known outliers, and applies label reassignments."
    )
    parser.add_argument(
        "--raw-root",
        type=Path,
        default=default_raw,
        help=f"Path to the raw data (default: {default_raw})",
    )
    parser.add_argument(
        "--processed-root",
        type=Path,
        default=default_processed,
        help=f"Target path for the processed data (default: {default_processed})",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Actually write changes. Without this flag: dry run (only prints, nothing is copied).",
    )
    parser.add_argument(
        "--remove-anomaly-outliers",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Remove samples listed in ANOMALIE_DETECTION_OUTLIERS. Use --no-remove-anomaly-outliers to disable. (default: True)",
    )
    parser.add_argument(
        "--apply-label-reassignment",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Apply label reassignment listed in LABEL_REASSIGNMENT. Use --no-apply-label-reassignment to disable. (default: True)",
    )
    return parser.parse_args()
 
 
if __name__ == "__main__":
    args = parse_args()
 
    preprocess(
        raw_root=args.raw_root,
        processed_root=args.processed_root,
        remove_anomaly_outliers=args.remove_anomaly_outliers,
        apply_label_reassignment=args.apply_label_reassignment,
        apply=args.apply,
    )
