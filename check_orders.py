from bot.client import client

orders = client.futures_get_open_orders(symbol="BTCUSDT")

print("Open Orders:")
print(orders)