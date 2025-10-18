import os
import sys
import certifi

# Make curl/curl_cffi use a known CA bundle (helps on Windows/corp proxies)
os.environ["CURL_CA_BUNDLE"] = certifi.where()
os.environ["SSL_CERT_FILE"] = certifi.where()

import yfinance as yf
import pandas as pd

def return_historical_data(ticker: str, period: str):
    df = yf.download(
        ticker,
        period=period,
        interval="1d",
        auto_adjust=True,
        progress=False,
    )

    if df.empty:
        raise RuntimeError("No data returned.")

    if isinstance(df.columns, pd.MultiIndex) and "Ticker" in df.columns.names:
        df = df.droplevel("Ticker", axis=1)

    return df