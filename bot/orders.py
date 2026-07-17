from bot.client import client
from bot.risk import calculate_stop_loss, calculate_take_profit
from bot.logger import log_trade
from bot.logging_config import logger


def place_market_order(symbol, side, quantity):
    try:
        logger.info(f"MARKET ORDER | {symbol} | {side} | Qty={quantity}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logger.info(f"API Response: {order}")

        print("\n========== ORDER SUMMARY ==========")
        print(f"Symbol   : {symbol}")
        print(f"Side     : {side}")
        print(f"Type     : MARKET")
        print(f"Quantity : {quantity}")
        print("===================================")

        print("\n✅ Market Order Executed")
        print(order)

        entry_price = get_entry_price(symbol)

        if entry_price is None:
            print("❌ Could not fetch entry price.")
            return

        stop_price = calculate_stop_loss(entry_price, side)
        take_profit_price = calculate_take_profit(entry_price, side)

        print(f"Entry Price : {entry_price}")
        print(f"Stop Loss   : {stop_price}")
        print(f"Take Profit : {take_profit_price}")

        log_trade(
            symbol,
            side,
            quantity,
            entry_price,
            stop_price,
            take_profit_price
        )

        place_stop_loss(symbol, side, stop_price)
        place_take_profit(symbol, side, take_profit_price)

    except Exception as e:
        logger.error(str(e))
        print("❌ Error:", e)


def place_limit_order(symbol, side, quantity, price):
    try:
        logger.info(f"LIMIT ORDER | {symbol} | {side} | Qty={quantity} | Price={price}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        logger.info(f"API Response: {order}")

        print("\n========== ORDER SUMMARY ==========")
        print(f"Symbol   : {symbol}")
        print(f"Side     : {side}")
        print(f"Type     : LIMIT")
        print(f"Quantity : {quantity}")
        print(f"Price    : {price}")
        print("===================================")

        print("\n✅ Limit Order Executed")
        print(order)

    except Exception as e:
        logger.error(str(e))
        print("❌ Error:", e)


def has_open_position(symbol):
    positions = client.futures_position_information(symbol=symbol)

    for pos in positions:
        if float(pos["positionAmt"]) != 0:
            return True

    return False


def get_entry_price(symbol):
    positions = client.futures_position_information(symbol=symbol)

    for pos in positions:
        if float(pos["positionAmt"]) != 0:
            return float(pos["entryPrice"])

    return None


def place_stop_loss(symbol, side, stop_price):
    exit_side = "SELL" if side == "BUY" else "BUY"

    client.futures_create_order(
        symbol=symbol,
        side=exit_side,
        type="STOP_MARKET",
        stopPrice=stop_price,
        closePosition=True
    )

    print(f"🔴 Stop Loss placed at {stop_price}")


def place_take_profit(symbol, side, take_profit_price):
    exit_side = "SELL" if side == "BUY" else "BUY"

    client.futures_create_order(
        symbol=symbol,
        side=exit_side,
        type="TAKE_PROFIT_MARKET",
        stopPrice=take_profit_price,
        closePosition=True
    )

    print(f"🟢 Take Profit placed at {take_profit_price}")