from bot.client import client
import pandas as pd

SYMBOL = "BTCUSDT"

def get_price():
    ticker = client.futures_symbol_ticker(symbol=SYMBOL)
    return float(ticker["price"])

def get_klines(interval="1m", limit=500):
    klines = client.futures_klines(
        symbol=SYMBOL,
        interval=interval,
        limit=limit
    )

    df = pd.DataFrame(klines, columns=[
        "open_time","open","high","low","close","volume",
        "close_time","quote_asset_volume","number_of_trades",
        "taker_buy_base","taker_buy_quote","ignore"
    ])

    df = df[["open","high","low","close","volume"]]

    df = df.astype(float)

    return df