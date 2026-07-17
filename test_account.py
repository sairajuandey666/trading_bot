from bot.client import client

try:
    positions = client.futures_position_information(symbol="BTCUSDT")

    active_positions = [
        p for p in positions
        if abs(float(p.get("positionAmt", 0))) > 0
    ]

    print("Total Positions:", len(active_positions))

    if len(active_positions) == 0:
        print("No Open Positions")

    for p in active_positions:
        print("=" * 50)
        print("Symbol           :", p.get("symbol", "N/A"))
        print("Position Amount  :", p.get("positionAmt", "N/A"))
        print("Entry Price      :", p.get("entryPrice", "N/A"))
        print("Position Side    :", p.get("positionSide", "N/A"))
        print("Mark Price       :", p.get("markPrice", "N/A"))
        print("Unrealized PnL   :", p.get("unRealizedProfit", "N/A"))
        print("Liquidation Price:", p.get("liquidationPrice", "N/A"))
        print("Margin Asset     :", p.get("marginAsset", "N/A"))
        print("Isolated Wallet  :", p.get("isolatedWallet", "N/A"))
        print("Initial Margin   :", p.get("initialMargin", "N/A"))
        print("Maint. Margin    :", p.get("maintMargin", "N/A"))
        print("Update Time      :", p.get("updateTime", "N/A"))

except Exception as e:
    print("ERROR:", e)