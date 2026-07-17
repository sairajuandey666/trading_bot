from bot.client import client

symbol = "BTCUSDT"

positions = client.futures_position_information(symbol=symbol)

for p in positions:
    amt = float(p["positionAmt"])

    if amt != 0:
        print("Current Position:", amt)

        if amt > 0:
            side = "SELL"
        else:
            side = "BUY"

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=abs(amt),
            reduceOnly=True
        )

        print(order)