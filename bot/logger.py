import csv
import os
from datetime import datetime

LOG_FILE = "logs/trade_log.csv"


def log_trade(symbol, side, quantity, entry_price, stop_loss, take_profit):

    file_exists = os.path.isfile(LOG_FILE)

    with open(LOG_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Date",
                "Symbol",
                "Side",
                "Quantity",
                "Entry Price",
                "Stop Loss",
                "Take Profit"
            ])

        writer.writerow([
            datetime.now(),
            symbol,
            side,
            quantity,
            entry_price,
            stop_loss,
            take_profit
        ])

    print("Trade Saved Successfully!")