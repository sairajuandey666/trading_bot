from bot.client import client

try:
    order = client.futures_create_order(
        symbol="BTCUSDT",
        side="BUY",
        type="MARKET",
        quantity=0.001
    )

    print("✅ Order placed successfully!")
    print(order)

except Exception as e:
    print("❌ Error:")
    print(e)