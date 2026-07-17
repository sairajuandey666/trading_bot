import time

from bot.config import SYMBOL, TIMEFRAME, QUANTITY, LOOP_DELAY
from bot.market import get_klines
from bot.indicators import add_indicators
from bot.strategy import generate_signal
from bot.orders import place_market_order, has_open_position


def run_bot():
    print("🚀 Binance Futures Trading Bot Started...")

    while True:
        try:
            # Get market data
            df = get_klines(SYMBOL, TIMEFRAME)

            # Add indicators
            df = add_indicators(df)

            # Generate signal
            signal = generate_signal(df)

            print(f"\nSignal: {signal}")

            # Check if a position already exists
            if has_open_position(SYMBOL):
                print("⚠ Position already open. Waiting for next signal...")
            else:
                if signal == "BUY":
                    place_market_order(SYMBOL, "BUY", QUANTITY)

                elif signal == "SELL":
                    place_market_order(SYMBOL, "SELL", QUANTITY)

                else:
                    print("📊 No trade signal.")

        except Exception as e:
            print("❌ Error:", e)

        time.sleep(LOOP_DELAY)


if __name__ == "__main__":
    run_bot()