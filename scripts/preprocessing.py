import argparse
import json
import shutil
from collections import Counter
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


def build_plan(
    raw_root: Path,
    remove_anomaly_outliers: bool = True,
    apply_label_reassignment: bool = True,
) -> tuple[list[tuple[Path, Path, str | None]], list[str]]:
    """
    Decides what happens to each raw sample, without touching any files.

    File numbers are only unique within a class folder, so a reassigned sample keeps its
    old class in the name (TIGHT_SCREW/002.csv becomes OK/TIGHT_SCREW_002.csv).

    Args:
        raw_root: Path to data/raw.
        remove_anomaly_outliers: If True, samples listed in ANOMALIE_DETECTION_OUTLIERS are left out.
        apply_label_reassignment: If True, samples listed in LABEL_REASSIGNMENT move to their new class.

    Returns:
        The plan with (raw csv, target csv relative to data/processed, new class or None)
        per kept sample, and the keys of the removed samples.
    """
    outliers = set(ANOMALIE_DETECTION_OUTLIERS)
    found = set()
    plan = []
    removed = []
    for csv_path in sorted(raw_root.glob("*/*/*.csv")):
        dataset, class_name = csv_path.parts[-3:-1]
        key = f"{dataset}/{class_name}/{csv_path.name}"
        found.add(key)

        if not csv_path.with_name(f"{csv_path.stem}_label.json").exists():
            raise FileNotFoundError(f"No label file for {csv_path}")
        if remove_anomaly_outliers and key in outliers:
            removed.append(key)
            continue

        new_class = LABEL_REASSIGNMENT.get(key) if apply_label_reassignment else None
        if new_class:
            target = Path(dataset, new_class, f"{class_name}_{csv_path.name}")
        else:
            target = Path(dataset, class_name, csv_path.name)
        plan.append((csv_path, target, new_class))

    # A listed sample that is missing means the raw data is not the expected one.
    missing = (outliers | set(LABEL_REASSIGNMENT)) - found
    if missing:
        raise ValueError(f"Listed samples not found in {raw_root}: {sorted(missing)}")

    targets = [target for _, target, _ in plan]
    duplicates = [target for target, n in Counter(targets).items() if n > 1]
    if duplicates:
        raise ValueError(f"Samples would overwrite each other: {duplicates}")

    return plan, removed


def copy_sample(csv_path: Path, target_csv: Path, new_class: str | None) -> None:
    label_path = csv_path.with_name(f"{csv_path.stem}_label.json")
    target_label = target_csv.with_name(f"{target_csv.stem}_label.json")

    target_csv.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(csv_path, target_csv)
    if new_class:
        label = json.loads(label_path.read_text(encoding="utf-8"))
        label["Class"] = new_class
        target_label.write_text(json.dumps(label, indent=4), encoding="utf-8")
    else:
        shutil.copy2(label_path, target_label)


def print_summary(
    plan: list[tuple[Path, Path, str | None]], removed: list[str], raw_root: Path
) -> None:
    for key in removed:
        print(f"  SKIP (anomaly outlier): {key}")

    reassigned = [(csv_path, target) for csv_path, target, new_class in plan if new_class]
    for csv_path, target in reassigned:
        print(f"  REASSIGN: {csv_path.relative_to(raw_root).as_posix()} -> {target.as_posix()}")

    print()
    counts = Counter(target.parts[:2] for _, target, _ in plan)
    for dataset in sorted({dataset for dataset, _ in counts}):
        classes = {c: n for (d, c), n in sorted(counts.items()) if d == dataset}
        print(f"{dataset}: {sum(classes.values())} samples {classes}")
    print(
        f"Total: {len(plan)} samples, {len(removed)} outliers removed, "
        f"{len(reassigned)} labels reassigned"
    )


def preprocess(
    raw_root: Path,
    processed_root: Path,
    remove_anomaly_outliers: bool = True,
    apply_label_reassignment: bool = True,
    apply: bool = False,
) -> None:
    """
    Runs the preprocessing pipeline from raw_root into processed_root.

    Args:
        raw_root: Path to data/raw.
        processed_root: Path to data/processed. Must be empty or not exist yet, so that no
            samples of an earlier run stay behind.
        remove_anomaly_outliers: If True, samples listed in ANOMALIE_DETECTION_OUTLIERS are skipped.
        apply_label_reassignment: If True, samples listed in LABEL_REASSIGNMENT are copied
            into their new class folder, with the label json's "Class" field updated to match.
        apply: If False (default), only checks the data and prints the result (dry run).
    """
    plan, removed = build_plan(raw_root, remove_anomaly_outliers, apply_label_reassignment)
    print_summary(plan, removed, raw_root)

    target_not_empty = processed_root.exists() and any(processed_root.iterdir())

    if not apply:
        print("\nDry run, nothing was written. Use --apply to create the data.")
        if target_not_empty:
            print(f"WARNING: {processed_root} is not empty, delete it before using --apply.")
        return

    if target_not_empty:
        raise FileExistsError(f"{processed_root} is not empty, delete it first.")

    for csv_path, target, new_class in plan:
        copy_sample(csv_path, processed_root / target, new_class)
    print(f"\nWritten to {processed_root}")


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
        help=f"Target path for the processed data, must be empty or not exist yet (default: {default_processed})",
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
