"""Data platform package for NAXS.

This package exposes reusable services that handle market data ingestion,
standardisation, storage, and quality assessment.  The implementation focuses on
providing deterministic, testable behaviour so that higher layers can rely on
traceable data artefacts.
"""

from .contracts import (
    ColumnQuality,
    DataQualitySummary,
    PriceIngestionRequest,
    PriceIngestionResult,
)
from .ingestion_service import PriceIngestionService
from .quality import DataQualityAnalyzer
from .standardization import PriceDataStandardizer
from .storage import PartitionedParquetStorage

__all__ = [
    "ColumnQuality",
    "DataQualityAnalyzer",
    "DataQualitySummary",
    "PartitionedParquetStorage",
    "PriceDataStandardizer",
    "PriceIngestionRequest",
    "PriceIngestionResult",
    "PriceIngestionService",
]
