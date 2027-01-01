import numpy as np
import pandas as pd

from src.anomaly_model import train_model
from src.feature_engineering import build_features


def test_feature_and_model_path_is_repeatable():
    raw = pd.DataFrame({
        "bytes_transferred": [10, 20, 30, 40, 50, 60],
        "login_attempts": [0, 1, 2, 3, 4, 5],
    })
    features = build_features(raw)
    assert features["bytes_per_login"].tolist() == [10, 10, 10, 10, 10, 10]
    first = train_model(features)
    second = train_model(features)
    assert np.isfinite(first.decision_function(features)).all()
    np.testing.assert_allclose(first.decision_function(features), second.decision_function(features))
    assert len(first.predict(features)) == len(raw)


def test_features_do_not_mutate_input():
    raw = pd.DataFrame({"bytes_transferred": [10], "login_attempts": [1]})
    features = build_features(raw)
    assert "bytes_per_login" not in raw
    assert features["bytes_per_login"].tolist() == [5]


def test_invalid_features_are_rejected():
    import pytest

    for row in [
        {"bytes_transferred": [10], "login_attempts": [-1]},
        {"bytes_transferred": [-1], "login_attempts": [0]},
        {"bytes_transferred": [float("nan")], "login_attempts": [0]},
        {"bytes_transferred": [10], "login_attempts": [0.5]},
        {"bytes_transferred": [10]},
    ]:
        with pytest.raises(ValueError):
            build_features(pd.DataFrame(row))
