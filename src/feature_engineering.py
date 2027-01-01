import numpy as np
import pandas as pd


def build_features(df):
    required = ["bytes_transferred", "login_attempts"]
    if not set(required).issubset(df.columns):
        raise ValueError("Missing required feature columns")
    try:
        values = df[required].apply(pd.to_numeric, errors="raise").astype(float)
    except (TypeError, ValueError) as exc:
        raise ValueError("Feature inputs must be numeric") from exc
    if not np.isfinite(values.to_numpy()).all() or (values < 0).any().any():
        raise ValueError("Feature inputs must be finite and nonnegative")
    attempts = values["login_attempts"]
    if not (attempts == np.floor(attempts)).all():
        raise ValueError("login_attempts must be a whole number")
    result = df.copy()
    result["bytes_per_login"] = values["bytes_transferred"] / (attempts + 1)
    return result
