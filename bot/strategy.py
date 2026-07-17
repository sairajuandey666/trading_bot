def get_signal(df):
    last = df.iloc[-1]

    print("EMA50 :", last["EMA50"])
    print("EMA150:", last["EMA150"])
    print("RSI    :", last["RSI"])
    print("MACD   :", last["MACD"])

    if last["EMA50"] > last["EMA150"]:
        signal = "BUY"
    elif last["EMA50"] < last["EMA150"]:
        signal = "SELL"
    else:
        signal = "HOLD"

    print("Signal :", signal)

    return signal