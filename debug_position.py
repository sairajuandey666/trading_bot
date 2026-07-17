from bot.client import client

positions = client.futures_position_information(symbol="BTCUSDT")

for p in positions:
    print(p)