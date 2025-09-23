from datetime import datetime

import pandas as pd

from modules.data.standardization import PriceDataStandardizer, REQUIRED_COLUMNS


def test_standardize_coerces_schema_and_timezone():
    frame = pd.DataFrame(
        {
            "Date": ["2024-01-01", "2024-01-02"],
            "Symbol": ["AAA", "AAA"],
            "Open": [10.0, 10.5],
            "High": [10.5, 11.0],
            "Low": [9.5, 10.0],
            "Close": [10.2, 10.8],
            "Volume": [1000, 0],
        }
    )

    standardizer = PriceDataStandardizer()
    result = standardizer.standardize(frame)

    assert list(result.columns) == list(REQUIRED_COLUMNS)
    assert result["ticker"].tolist() == ["AAA", "AAA"]
    assert result["timestamp"].iloc[0] == datetime(2024, 1, 1)
    assert result["timestamp"].iloc[1] == datetime(2024, 1, 2)
    assert (result["volume"] >= 0).all()
    assert result.equals(result.sort_values(["ticker", "timestamp"]).reset_index(drop=True))
