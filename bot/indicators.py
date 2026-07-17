import ta

def add_indicators(df):
    df["EMA50"] = ta.trend.ema_indicator(df["close"], window=50)
    df["EMA150"] = ta.trend.ema_indicator(df["close"], window=150)

    df["RSI"] = ta.momentum.rsi(df["close"], window=14)

    macd = ta.trend.MACD(df["close"])
    df["MACD"] = macd.macd()
    df["MACD_SIGNAL"] = macd.macd_signal()

    return df