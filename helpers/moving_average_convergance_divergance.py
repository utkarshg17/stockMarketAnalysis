import pandas as pd

def return_macd(df: pd.DataFrame, *, price_col: str = "Close",
         fast: int = 12, slow: int = 26, signal: int = 9) -> pd.DataFrame:
    """
    Compute MACD for an OHLCV DataFrame.
    - MACD = EMA(fast) - EMA(slow)
    - Signal = EMA(signal-period) of MACD
    - Hist = MACD - Signal

    Parameters
    ----------
    df : pd.DataFrame
        Must include a closing-price column (default 'close').
    price_col : str
        Name of the price column to use.
    fast, slow, signal : int
        Periods for fast EMA, slow EMA, and signal EMA.

    Returns
    -------
    pd.DataFrame
        Columns: ['MACD', 'MACD_signal', 'MACD_hist'] aligned to df.index.
    """
    if price_col not in df.columns:
        raise ValueError(f"Column {price_col!r} not found in DataFrame")

    price = df[price_col].astype(float)

    # EMAs (Wilder-style smoothing via adjust=False; start immediately)
    ema_fast = price.ewm(span=fast, adjust=False, min_periods=1).mean()
    ema_slow = price.ewm(span=slow, adjust=False, min_periods=1).mean()

    macd_line = ema_fast - ema_slow
    signal_line = macd_line.ewm(span=signal, adjust=False, min_periods=1).mean()
    hist = macd_line - signal_line

    out = pd.DataFrame({
        "MACD": macd_line,
        "MACD_signal": signal_line,
        "MACD_hist": hist
    }, index=df.index)

    return out
