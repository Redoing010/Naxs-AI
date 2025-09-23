"""Typed contracts used by the data platform modules."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, date, datetime
from pathlib import Path
from typing import Dict, Mapping, MutableMapping, Optional, Sequence
from uuid import uuid4


def _generate_snapshot_id() -> str:
    return datetime.now(UTC).strftime("%Y%m%d%H%M%S")


def _generate_ingestion_id() -> str:
    return uuid4().hex


@dataclass(frozen=True)
class PriceIngestionRequest:
    """Configuration contract describing a single price ingestion run."""

    tickers: Sequence[str]
    start_date: date
    end_date: date
    fields: Sequence[str] = ("open", "high", "low", "close", "volume")
    frequency: str = "1d"
    dataset: str = "prices"
    snapshot_id: str = field(default_factory=_generate_snapshot_id)
    ingestion_id: str = field(default_factory=_generate_ingestion_id)
    metadata: Mapping[str, object] = field(default_factory=dict)

    def normalized_metadata(self) -> MutableMapping[str, object]:
        """Return a mutable copy of metadata enriched with core identifiers."""

        merged: Dict[str, object] = dict(self.metadata)
        merged.setdefault("snapshot_id", self.snapshot_id)
        merged.setdefault("ingestion_id", self.ingestion_id)
        merged.setdefault("dataset", self.dataset)
        merged.setdefault("frequency", self.frequency)
        merged.setdefault("tickers", list(self.tickers))
        merged.setdefault("start_date", self.start_date.isoformat())
        merged.setdefault("end_date", self.end_date.isoformat())
        return merged


@dataclass(frozen=True)
class ColumnQuality:
    """Quality metrics per column."""

    column: str
    missing_ratio: float
    zero_ratio: Optional[float] = None


@dataclass(frozen=True)
class DataQualitySummary:
    """Aggregate data quality metrics for a dataset snapshot."""

    row_count: int
    missing_ratio: float
    duplicate_ratio: float
    column_quality: Sequence[ColumnQuality]
    start_timestamp: Optional[datetime] = None
    end_timestamp: Optional[datetime] = None

    def as_dict(self) -> Dict[str, object]:
        """Serialize the summary to a dictionary for reporting."""

        return {
            "row_count": self.row_count,
            "missing_ratio": self.missing_ratio,
            "duplicate_ratio": self.duplicate_ratio,
            "column_quality": [
                {
                    "column": column.column,
                    "missing_ratio": column.missing_ratio,
                    "zero_ratio": column.zero_ratio,
                }
                for column in self.column_quality
            ],
            "start_timestamp": self.start_timestamp.isoformat()
            if self.start_timestamp
            else None,
            "end_timestamp": self.end_timestamp.isoformat() if self.end_timestamp else None,
        }


@dataclass(frozen=True)
class PriceIngestionResult:
    """Result returned after an ingestion run completes."""

    request: PriceIngestionRequest
    artefact_paths: Sequence[Path]
    data_quality: DataQualitySummary

    def manifest(self) -> Dict[str, object]:
        """Generate a manifest dictionary that combines request metadata."""

        manifest = self.request.normalized_metadata()
        manifest.update(
            {
                "artefact_paths": [str(path) for path in self.artefact_paths],
                "data_quality": self.data_quality.as_dict(),
            }
        )
        return manifest
