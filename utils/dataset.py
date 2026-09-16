import json
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pandas as pd
from torch.utils.data import Dataset


@dataclass
class ScrewdrivingSample:
    """
    A single sample.

    Attributes:
        data: The time series data as a pandas DataFrame (columns: time, torque, angle).
        class_name: The class name of the sample.
        operation: The screwdriving operation type (assembly, dismantling or reassembly).
        label: The integer label corresponding to the class name.
        file_stem: The stem of the CSV file (without extension).
    """

    data: pd.DataFrame
    class_name: str
    operation: str
    label: int
    file_stem: str


class ScrewdrivingDataset(Dataset):
    """
    Dataset for a single dataset folder (e.g. data/raw/assm_a).

    Args:
        basepath: Path to the dataset folder containing class subfolders.
        transform: Optional transformation to apply to each ScrewdrivingSample (e.g. normalization).
    """

    def __init__(
        self,
        basepath: Path,
        transform: Callable[[ScrewdrivingSample], Any] | None = None,
    ):
        self.basepath = Path(basepath)
        self.transform = transform

        self.samples: list[dict[str, Any]] = self.__index_files()

        self.classes: list[str] = sorted({s["class_name"] for s in self.samples})
        self.class_to_idx: dict[str, int] = {c: i for i, c in enumerate(self.classes)}
        self.num_classes: int = len(self.classes)

    def __index_files(self) -> list[dict[str, Any]]:
        samples = []
        for class_dir in sorted(p for p in self.basepath.iterdir() if p.is_dir()):
            for csv_path in sorted(class_dir.glob("*.csv")):
                label_path = csv_path.with_name(csv_path.stem + "_label.json")
                if not label_path.exists():
                    print(f"Warning: No label file for {csv_path}, skipping.")
                    continue
                samples.append(
                    {
                        "csv_path": csv_path,
                        "label_path": label_path,
                        "class_name": class_dir.name,
                    }
                )
        return samples

    def __len__(self) -> int:
        return len(self.samples)

    def __getitem__(self, idx: int) -> ScrewdrivingSample:
        entry = self.samples[idx]
        data = pd.read_csv(entry["csv_path"])

        with open(entry["label_path"], "r", encoding="utf-8") as f:
            label_info = json.load(f)

        class_name = label_info.get("Class", entry["class_name"])
        operation = label_info.get("ScrewdrivingOperation", "")

        sample = ScrewdrivingSample(
            data=data,
            class_name=class_name,
            operation=operation,
            label=self.class_to_idx[class_name],
            file_stem=entry["csv_path"].stem,
        )

        if self.transform:
            sample = self.transform(sample)

        return sample
