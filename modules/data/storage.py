"""Storage helpers for persisting canonical price datasets."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import List, Sequence

import pandas as pd


def _parquet_supported() -> bool:
    try:
        import pyarrow  # type: ignore # noqa: F401

        return True
    except Exception:  # pragma: no cover - best effort detection
        try:
            import fastparquet  # type: ignore # noqa: F401

            return True
        except Exception:
            return False


@dataclass
class PartitionedParquetStorage:
    """Persist frames into partitioned snapshot directories."""

    root: Path
    dataset: str
    partition_column: str = "ticker"
    file_prefix: str = "part"

    def __post_init__(self) -> None:
        self.root = Path(self.root)

    def dataset_path(self) -> Path:
        path = self.root / self.dataset
        path.mkdir(parents=True, exist_ok=True)
        return path

    def write_batch(self, frame: pd.DataFrame, snapshot_id: str) -> Sequence[Path]:
        dataset_path = self.dataset_path()
        snapshot_path = dataset_path / f"snapshot={snapshot_id}"
        snapshot_path.mkdir(parents=True, exist_ok=True)

        artefact_paths: List[Path] = []
        use_parquet = _parquet_supported()

        if self.partition_column not in frame.columns:
            raise ValueError(f"missing partition column '{self.partition_column}'")

        for index, (_, partition_frame) in enumerate(frame.groupby(self.partition_column)):
            filename = f"{self.file_prefix}-{index:04d}"
            extension = "parquet" if use_parquet else "csv"
            file_path = snapshot_path / f"{filename}.{extension}"
            if use_parquet:
                partition_frame.to_parquet(file_path, index=False)
            else:
                partition_frame.to_csv(file_path, index=False)
            artefact_paths.append(file_path)

        return artefact_paths
