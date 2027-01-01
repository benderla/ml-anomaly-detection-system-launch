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
