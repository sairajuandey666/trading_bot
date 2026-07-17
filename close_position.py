from bot.client import client

symbol = "BTCUSDT"

positions = client.futures_position_information(symbol=symbol)

closed = False

for pos in positions:

    amount = float(pos["positionAmt"])

    if amount == 0:
        continue

    print("Current Position:", amount)

    if amount > 0:
        side = "SELL"
    else:
        side = "BUY"

    order = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="MARKET",
        quantity=abs(amount),
        reduceOnly=True
    )

    print(order)
    closed = True

if not closed:
    print("No open position.")