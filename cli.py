import argparse
from bot.orders import place_market_order, place_limit_order
from bot.validators import validate_order


def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True, help="Trading Symbol (e.g. BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    validate_order(
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    if args.type == "MARKET":
        place_market_order(
            args.symbol,
            args.side,
            args.quantity
        )

    else:
        place_limit_order(
            args.symbol,
            args.side,
            args.quantity,
            args.price
        )


if __name__ == "__main__":
    main()