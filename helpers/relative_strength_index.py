import pandas as pd
import numpy as np

def return_relative_strength_index(df: pd.DataFrame, period: int = 14, price_col: str = "Close") -> pd.Series:
    """
    Compute Wilder's RSI over `period` (default 14) from a DataFrame that has a `close` column.
    Returns a Series aligned to df.index with NaN for the first `period` values.
    """
    if price_col not in df.columns:
        raise ValueError(f"Column {price_col!r} not in DataFrame")

    close = df[price_col].astype(float)
    delta = close.diff()

    gain = delta.clip(lower=0.0)
    loss = -delta.clip(upper=0.0)

    # Wilder's RMA via EWM: alpha = 1/period, adjust=False
    avg_gain = gain.ewm(alpha=1/period, min_periods=period, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1/period, min_periods=period, adjust=False).mean()

    # Avoid divide-by-zero: if avg_loss==0 -> RSI = 100; if avg_gain==0 -> RSI = 0
    rs = avg_gain / avg_loss.replace(0, np.nan)
    rsi = 100 - (100 / (1 + rs))

    # Where avg_loss was 0, set RSI to 100; where avg_gain was 0 and loss>0, set to 0
    rsi = rsi.fillna(100.0)  # handles cases where avg_loss==0
    rsi[avg_gain.eq(0) & avg_loss.gt(0)] = 0.0

    rsi.name = f"RSI_{period}"
    return rsi
