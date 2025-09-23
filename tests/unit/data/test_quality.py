from datetime import datetime

import pandas as pd

from modules.data.quality import DataQualityAnalyzer


def test_data_quality_summary_reports_missing_and_zero_ratios():
    frame = pd.DataFrame(
        {
            "timestamp": [datetime(2024, 1, 1), datetime(2024, 1, 2), datetime(2024, 1, 2)],
            "ticker": ["AAA", "AAA", "AAA"],
            "open": [10.0, None, 11.0],
            "high": [11.0, 12.0, 12.0],
            "low": [9.5, 10.5, 10.8],
            "close": [10.2, 0.0, 11.3],
            "volume": [100, 0, 200],
        }
    )

    analyzer = DataQualityAnalyzer()
    summary = analyzer.evaluate(frame)

    assert summary.row_count == 3
    assert summary.duplicate_ratio == 1 / 3
    assert summary.column_quality[0].column == "open"
    assert summary.column_quality[0].missing_ratio == 1 / 3
    assert summary.column_quality[1].column == "high"
    assert summary.column_quality[1].missing_ratio == 0
    assert summary.column_quality[-1].zero_ratio == 1 / 3
    assert summary.start_timestamp == datetime(2024, 1, 1)
    assert summary.end_timestamp == datetime(2024, 1, 2)
